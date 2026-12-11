import streamlit as st
import pandas as pd

# ============================================================
# GP08 - SISTEMA DE CONTROL TERMICO
# Interfaz de simulacion educativa
# ============================================================

st.set_page_config(
    page_title="Sistema de control térmico - GP08",
    page_icon="🌡️",
    layout="wide",
)

# Estilo visual limpio, similar a la interfaz anterior
st.markdown("""
<style>
    .stApp { background-color: #eef3f8; }
    .block-container { max-width: 1500px; padding-top: 1.2rem; padding-bottom: 4.5rem; }
    h1, h2, h3 { color: #173b68 !important; }
    div[data-testid="stMetric"] {
        background: #f4f7fb; border: 1px solid #e1e8f0;
        padding: 12px 15px; border-radius: 10px;
    }
    .actuator-card {
        background: #f1f5f9; border: 1px solid #e5ebf2;
        border-radius: 10px; padding: 16px 18px; min-height: 130px;
    }
    .actuator-title { color: #27384d; font-size: 1.05rem; font-weight: 750; margin-bottom: 12px; }
    .badge-on { display:inline-block; background:#16875f; color:#fff; padding:8px 15px; border-radius:7px; font-weight:700; font-size:.88rem; }
    .badge-off { display:inline-block; background:#68778a; color:#fff; padding:8px 15px; border-radius:7px; font-weight:700; font-size:.88rem; }
    .state-on { color:#15945f; font-weight:800; margin-top:10px; }
    .state-off { color:#c43d43; font-weight:800; margin-top:10px; }
    .note { color:#967b52; font-size:.82rem; }
    .status-footer {
        position:fixed; bottom:0; left:0; width:100%; z-index:999;
        background:#dceaff; color:#294766; text-align:center;
        padding:10px 6px; font-weight:750; border-top:1px solid #c9d9ed;
    }
</style>
""", unsafe_allow_html=True)

st.title("Sistema de control térmico")
st.caption("GP08 | Medición y regulación de temperatura en un tanque industrial de agua")

# Valores iniciales para simulación
initial_values = {
    "temp_gp08": 25.0,
    "nivel_gp08": 38,
    "presion_gp08": 5.2,
    "caudal_gp08": 30.0,
    "auto_gp08": True,
}
for key, value in initial_values.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ------------------------------------------------------------
# 3. SIMULACION DEL PROCESO
# ------------------------------------------------------------
with st.container(border=True):
    st.subheader("3. Simulación del proceso")
    c1, c2 = st.columns(2)
    with c1:
        temperatura = st.slider(
            "Temperatura del tanque (°C)", 0.0, 100.0,
            key="temp_gp08", step=0.5
        )
        nivel = st.slider(
            "Nivel del tanque (%)", 0, 100,
            key="nivel_gp08", step=1
        )
    with c2:
        presion = st.slider(
            "Presión (bar)", 0.0, 10.0,
            key="presion_gp08", step=0.1
        )
        caudal = st.slider(
            "Caudal (L/min)", 0.0, 100.0,
            key="caudal_gp08", step=0.5
        )

# ------------------------------------------------------------
# LOGICA DE CONTROL AUTOMATICO (SIMULADA)
# ------------------------------------------------------------
modo_auto = st.session_state.auto_gp08

# Bomba funciona si hay agua y caudal solicitado.
bomba_on = nivel > 10 and caudal > 0

# Electroválvula abre cuando el nivel está por debajo del 35%.
valvula_on = nivel < 35

# Calentador solo trabaja con nivel seguro y circulación.
# Histéresis demostrativa: ON por debajo de 68 °C, OFF desde 70 °C.
if "resistencia_gp08" not in st.session_state:
    st.session_state.resistencia_gp08 = False

if nivel < 20 or caudal <= 0:
    st.session_state.resistencia_gp08 = False
elif temperatura < 68:
    st.session_state.resistencia_gp08 = True
elif temperatura >= 70:
    st.session_state.resistencia_gp08 = False

resistencia_on = st.session_state.resistencia_gp08

# ------------------------------------------------------------
# 4. CONTROL DE ACTUADORES
# ------------------------------------------------------------
with st.container(border=True):
    st.subheader("4. Control de actuadores")

    st.toggle("Modo automático", key="auto_gp08", help="La simulación calcula los estados de los actuadores según temperatura, nivel y caudal.")

    cols = st.columns(3)
    actuators = [
        ("Resistencia eléctrica", resistencia_on),
        ("Bomba de circulación", bomba_on),
        ("Electroválvula", valvula_on),
    ]

    for col, (name, active) in zip(cols, actuators):
        with col:
            with st.container(border=True):
                st.markdown(f"**{name}**")
                badge_class = "badge-on" if active else "badge-off"
                status_class = "state-on" if active else "state-off"
                status = "ENCENDIDA" if active else "APAGADA"
                mode = "AUTOMÁTICA" if st.session_state.auto_gp08 else "SIMULACIÓN"
                st.markdown(
                    f'<span class="{badge_class}">{mode}: {"ON" if active else "OFF"}</span>',
                    unsafe_allow_html=True
                )
                st.markdown(f'<div class="{status_class}">{status}</div>', unsafe_allow_html=True)

    if nivel < 20:
        st.warning("Seguridad: nivel insuficiente. La resistencia permanece apagada.")
    elif caudal <= 0:
        st.warning("Seguridad: no se detecta circulación. La resistencia permanece apagada.")
    elif temperatura >= 70:
        st.success("La temperatura alcanzó la consigna de 70 °C. Calentamiento desactivado.")

    st.markdown('<div class="note">Simulación educativa: no controla un PLC ni maquinaria real.</div>', unsafe_allow_html=True)

# ------------------------------------------------------------
# 5. TABLA DE DIRECCIONAMIENTO I/O
# ------------------------------------------------------------
with st.container(border=True):
    st.subheader("5. Tabla de direccionamiento I/O")
    datos_io = [
        ["S01 – PT100 con transmisor", "Entrada analógica", "%IW64", "Medición de temperatura"],
        ["S02 – Sensor ultrasónico", "Entrada analógica", "%IW66", "Medición del nivel"],
        ["S03 – Caudalímetro", "Entrada rápida / pulsos", "HSC (por configurar)", "Supervisión del caudal"],
        ["S04 – Flotador mínimo", "Entrada digital", "%I0.4", "Seguridad por nivel mínimo"],
        ["Y01 – Resistencia eléctrica", "Salida digital", "%Q0.0", "Mando del calentador mediante contactor o SSR"],
        ["Y02 – Bomba de circulación", "Salida digital", "%Q0.1", "Mando de marcha del variador"],
        ["Y02 – Referencia del variador", "Salida analógica", "%QW64", "Referencia de velocidad, si corresponde"],
        ["Y03 – Electroválvula", "Salida digital", "%Q0.2", "Control de ingreso de agua"],
    ]
    tabla = pd.DataFrame(datos_io, columns=["Dispositivo", "Tipo", "Dirección", "Función"])
    st.dataframe(tabla, use_container_width=True, hide_index=True)

    st.caption("Nota: las direcciones son referenciales y deben verificarse según la CPU, los módulos instalados y la configuración en TIA Portal.")

# Barra inferior de estado con temperatura y nivel actual
st.markdown(
    f'<div class="status-footer">PLC SIMULADO | Temperatura: {temperatura:.1f} °C | Nivel: {nivel} %</div>',
    unsafe_allow_html=True
)
