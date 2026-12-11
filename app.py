import streamlit as st
import pandas as pd

# ============================================================
# GP08 - SISTEMA DE CONTROL TERMICO DE UN TANQUE INDUSTRIAL
# Panel de simulacion educativa con Streamlit
# ============================================================

st.set_page_config(
    page_title="GP08 | Sistema de control térmico",
    page_icon="🌡️",
    layout="wide",
)

st.markdown("""
<style>
.stApp { background-color: #edf2f7; }
.block-container { padding-top: 1.2rem; padding-bottom: 4.5rem; max-width: 1400px; }
h1, h2, h3 { color: #173b68; }
.panel {
    background: #ffffff;
    border: 1px solid #e4eaf1;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 18px;
    box-shadow: 0 2px 8px rgba(25, 55, 90, 0.05);
}
.actuator {
    background: #f1f5f9;
    border-radius: 11px;
    padding: 17px 18px;
    min-height: 140px;
}
.actuator-name { color: #27384d; font-size: 1.05rem; font-weight: 750; margin-bottom: 13px; }
.badge-on {
    display: inline-block; background: #16865e; color: white;
    border-radius: 7px; padding: 8px 15px; font-size: .86rem; font-weight: 700;
}
.badge-off {
    display: inline-block; background: #68778a; color: white;
    border-radius: 7px; padding: 8px 15px; font-size: .86rem; font-weight: 700;
}
.state-on { color: #15945f; font-weight: 800; margin-top: 10px; }
.state-off { color: #c43d43; font-weight: 800; margin-top: 10px; }
.footer-status {
    position: fixed; bottom: 0; left: 0; width: 100%;
    background: #dceaff; color: #294766; text-align: center;
    padding: 11px 8px; font-weight: 750; z-index: 999;
    border-top: 1px solid #c8d9ef;
}
.small-note { color: #8b7655; font-size: .82rem; }
</style>
""", unsafe_allow_html=True)

st.title("Sistema de control térmico")
st.caption("GP08 | Medición y regulación de temperatura en un tanque industrial de agua")

# Valores iniciales de la simulación
defaults = {
    "temperatura": 25.0,
    "nivel": 38,
    "presion": 2.0,
    "caudal": 10.0,
    "modo_auto": True,
    "forzar_resistencia": False,
    "forzar_bomba": False,
    "forzar_valvula": False,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# 1. Parámetros y simulación del proceso
st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown("### 3. Simulación del proceso")
st.caption("Mueva los controles para observar cómo cambian las condiciones del tanque.")

col_left, col_right = st.columns(2)
with col_left:
    st.session_state.temperatura = st.slider(
        "Temperatura del tanque (°C)", min_value=0.0, max_value=100.0,
        value=float(st.session_state.temperatura), step=0.5
    )
    st.session_state.nivel = st.slider(
        "Nivel del tanque (%)", min_value=0, max_value=100,
        value=int(st.session_state.nivel), step=1
    )
with col_right:
    st.session_state.presion = st.slider(
        "Presión (bar)", min_value=0.0, max_value=10.0,
        value=float(st.session_state.presion), step=0.1
    )
    st.session_state.caudal = st.slider(
        "Caudal (L/min)", min_value=0.0, max_value=100.0,
        value=float(st.session_state.caudal), step=0.5
    )
st.markdown("</div>", unsafe_allow_html=True)

# Lógica educativa de actuadores
temperatura = float(st.session_state.temperatura)
nivel = int(st.session_state.nivel)
presion = float(st.session_state.presion)
caudal = float(st.session_state.caudal)

if st.session_state.modo_auto:
    bomba_on = nivel > 10 and caudal > 0
    valvula_on = nivel < 35
    resistencia_on = nivel >= 20 and caudal > 0 and temperatura < 68
else:
    bomba_on = st.session_state.forzar_bomba
    valvula_on = st.session_state.forzar_valvula
    resistencia_on = st.session_state.forzar_resistencia and nivel >= 20 and caudal > 0

# 2. Control de actuadores
st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown("### 4. Control de actuadores")

modo_col, info_col = st.columns([1, 2])
with modo_col:
    st.session_state.modo_auto = st.toggle("Modo automático", value=st.session_state.modo_auto)
with info_col:
    st.caption("En modo automático, los estados se determinan a partir de los valores simulados. En modo manual se pueden solicitar estados desde los controles.")

if not st.session_state.modo_auto:
    m1, m2, m3 = st.columns(3)
    with m1:
        st.session_state.forzar_resistencia = st.toggle("Orden resistencia", value=st.session_state.forzar_resistencia)
    with m2:
        st.session_state.forzar_bomba = st.toggle("Orden bomba", value=st.session_state.forzar_bomba)
    with m3:
        st.session_state.forzar_valvula = st.toggle("Orden electroválvula", value=st.session_state.forzar_valvula)
    # Recalcular con órdenes manuales y mantener interbloqueo de seguridad
    bomba_on = st.session_state.forzar_bomba
    valvula_on = st.session_state.forzar_valvula
    resistencia_on = st.session_state.forzar_resistencia and nivel >= 20 and caudal > 0

actuators = [
    ("Resistencia eléctrica", resistencia_on),
    ("Bomba de circulación", bomba_on),
    ("Electroválvula", valvula_on),
]
cols = st.columns(3)
for col, (name, is_on) in zip(cols, actuators):
    with col:
        st.markdown('<div class="actuator">', unsafe_allow_html=True)
        st.markdown(f'<div class="actuator-name">{name}</div>', unsafe_allow_html=True)
        state_badge = "badge-on" if is_on else "badge-off"
        state_text = "ENCENDIDA" if is_on else "APAGADA"
        state_class = "state-on" if is_on else "state-off"
        mode_text = "AUTOMÁTICA" if st.session_state.modo_auto else "MANUAL"
        st.markdown(f'<span class="{state_badge}">{mode_text}: {"ON" if is_on else "OFF"}</span>', unsafe_allow_html=True)
        st.markdown(f'<div class="{state_class}">{state_text}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

if nivel < 20:
    st.warning("SEGURIDAD: nivel insuficiente. La resistencia permanece desactivada.")
elif caudal <= 0:
    st.warning("SEGURIDAD: no se detecta circulación. La resistencia permanece desactivada.")
elif temperatura >= 70:
    st.success("Consigna alcanzada: el calentamiento se encuentra desactivado.")

st.markdown('<p class="small-note">Simulación educativa: no controla un PLC ni maquinaria real.</p>', unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# 3. Tabla de direccionamiento I/O
st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown("### 5. Tabla de direccionamiento I/O")
io_data = [
    ["S01 – PT100 con transmisor", "Entrada analógica", "%IW64", "Medición de temperatura"],
    ["S02 – Sensor ultrasónico", "Entrada analógica", "%IW66", "Medición del nivel"],
    ["S03 – Caudalímetro", "Entrada rápida / pulsos", "HSC (por configurar)", "Supervisión del caudal"],
    ["S04 – Flotador mínimo", "Entrada digital", "%I0.4", "Seguridad por nivel mínimo"],
    ["Y01 – Resistencia", "Salida digital", "%Q0.0", "Mando del calentador mediante contactor/SSR"],
    ["Y02 – Bomba", "Salida digital", "%Q0.1", "Mando de marcha del variador"],
    ["Y02 – Referencia variador", "Salida analógica", "%QW64", "Referencia de velocidad, si corresponde"],
    ["Y03 – Electroválvula", "Salida digital", "%Q0.2", "Control de ingreso de agua"],
]
df = pd.DataFrame(io_data, columns=["Dispositivo", "Tipo", "Dirección", "Función"])
st.dataframe(df, use_container_width=True, hide_index=True)
st.caption("Direcciones ilustrativas. Deben confirmarse según la CPU, los módulos instalados y la configuración real en TIA Portal.")
st.markdown("</div>", unsafe_allow_html=True)

# Estado inferior, como en la referencia visual
st.markdown(
    f'<div class="footer-status">PLC SIMULADO | Temperatura: {temperatura:.1f} °C | Nivel: {nivel} %</div>',
    unsafe_allow_html=True
)
