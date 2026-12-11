import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="GP08 | Control térmico",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).parent
with (ROOT / "dispositivos.json").open(encoding="utf-8") as f:
    devices = json.load(f)

COLORS = {
    "DI": "#2563eb", "DO": "#ea580c", "AI": "#0891b2",
    "AO": "#7c3aed", "HSC": "#15803d", "DO + AO": "#7c3aed",
    "POWER": "#64748b", "PLC": "#0f766e", "PROTECT": "#b91c1c",
}
SIGNALS = {
    "DI": "Entrada digital", "DO": "Salida digital",
    "AI": "Entrada analógica", "AO": "Salida analógica",
    "HSC": "Contador rápido", "DO + AO": "Mando digital + referencia analógica",
    "POWER": "Alimentación", "PLC": "Controlador", "PROTECT": "Protección",
}

st.markdown("""
<style>
.block-container {padding-top: 1.2rem; padding-bottom: 2.5rem;}
.hero {
  padding: 1.5rem 1.7rem; border-radius: 17px; color: white;
  background: linear-gradient(115deg,#10283f,#155e75); margin-bottom: 1rem;
}
.hero h1 {margin:0 0 .35rem; font-size:2rem;}
.hero p {margin:.2rem 0; opacity:.93;}
.metric {
  background:#f1f5f9; padding:13px; border-radius:12px;
  text-align:center; color:#0f2942; border:1px solid #e2e8f0;
}
.metric strong {display:block; font-size:1.65rem;}
.tag {
  display:inline-block; color:white; padding:5px 11px;
  border-radius:20px; font-size:.82rem; font-weight:700;
}
.detail-card {
  border:1px solid #dbe4ee; border-radius:14px;
  padding:1rem 1.1rem; background:#fbfdff;
}
.small-muted {color:#64748b; font-size:.88rem;}
div[data-testid="stExpander"] {border-radius:10px;}
</style>
<div class="hero">
  <h1>⚙️ Explorador interactivo de arquitectura I/O</h1>
  <p>PROYECTO INTEGRADOR GP08 · Mecatrónica Industrial · IV semestre</p>
  <p>Sistema de control térmico de un tanque industrial de agua · PLC Siemens S7-1200</p>
</div>
""", unsafe_allow_html=True)

sensor_count = sum(d["categoria"] == "Sensor" for d in devices)
actuator_count = sum(d["categoria"] == "Actuador" for d in devices)
c1, c2, c3, c4 = st.columns(4)
for col, value, label in [
    (c1, len(devices), "Componentes documentados"),
    (c2, sensor_count, "Sensores"),
    (c3, actuator_count, "Actuadores"),
    (c4, 5, "Tipos principales de I/O"),
]:
    col.markdown(f'<div class="metric"><strong>{value}</strong>{label}</div>', unsafe_allow_html=True)

tab_process, tab_specs, tab_io, tab_safety = st.tabs([
    "🏭 Proceso y arquitectura", "🔎 Fichas técnicas interactivas",
    "📋 Tabla I/O", "🛡️ Seguridad y referencias"
])

with tab_process:
    st.subheader("Sistema de control térmico")
    st.markdown("""
    <div style="border:1px solid #dbe4ee;border-radius:14px;padding:12px;background:#f8fafc">
    <svg viewBox="0 0 1000 430" width="100%" role="img" aria-label="Diagrama conceptual del tanque y PLC">
    <defs><marker id="a" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L6,3 z" fill="#64748b"/></marker></defs>
    <rect x="365" y="85" width="260" height="245" rx="28" fill="#dbeafe" stroke="#1d4ed8" stroke-width="5"/>
    <path d="M370 220 Q430 205 495 220 T620 220 L620 320 L370 320 Z" fill="#38bdf8" opacity=".75"/>
    <text x="495" y="155" text-anchor="middle" font-size="22" font-weight="bold" fill="#123">TANQUE INDUSTRIAL</text>
    <text x="495" y="180" text-anchor="middle" font-size="15" fill="#123">Agua · control térmico</text>
    <rect x="460" y="265" width="70" height="12" rx="5" fill="#ea580c"/>
    <text x="495" y="355" text-anchor="middle" font-size="14" fill="#334155">Calentador Y01</text>
    <rect x="35" y="80" width="230" height="60" rx="10" fill="#cffafe" stroke="#0891b2"/>
    <text x="150" y="105" text-anchor="middle" font-size="16" font-weight="bold" fill="#164e63">S01 · PT100</text>
    <text x="150" y="125" text-anchor="middle" font-size="12" fill="#164e63">Temperatura · AI</text>
    <rect x="35" y="165" width="230" height="60" rx="10" fill="#cffafe" stroke="#0891b2"/>
    <text x="150" y="190" text-anchor="middle" font-size="16" font-weight="bold" fill="#164e63">S02 · Ultrasónico</text>
    <text x="150" y="210" text-anchor="middle" font-size="12" fill="#164e63">Nivel · AI</text>
    <rect x="35" y="250" width="230" height="60" rx="10" fill="#dcfce7" stroke="#15803d"/>
    <text x="150" y="275" text-anchor="middle" font-size="16" font-weight="bold" fill="#14532d">S03 · Caudalímetro</text>
    <text x="150" y="295" text-anchor="middle" font-size="12" fill="#14532d">Caudal · HSC</text>
    <rect x="735" y="80" width="230" height="60" rx="10" fill="#dbeafe" stroke="#2563eb"/>
    <text x="850" y="105" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e3a8a">S04 · Flotador</text>
    <text x="850" y="125" text-anchor="middle" font-size="12" fill="#1e3a8a">Nivel mínimo · DI</text>
    <rect x="735" y="180" width="230" height="65" rx="10" fill="#fef3c7" stroke="#d97706"/>
    <text x="850" y="207" text-anchor="middle" font-size="18" font-weight="bold" fill="#78350f">PLC S7-1200</text>
    <text x="850" y="228" text-anchor="middle" font-size="12" fill="#78350f">Procesamiento y control</text>
    <rect x="735" y="285" width="230" height="60" rx="10" fill="#ffedd5" stroke="#ea580c"/>
    <text x="850" y="310" text-anchor="middle" font-size="16" font-weight="bold" fill="#9a3412">Y01 · Y02 · Y03</text>
    <text x="850" y="330" text-anchor="middle" font-size="12" fill="#9a3412">Calor · bomba · válvula</text>
    <path d="M265 110 L340 110 L340 160 L365 160 M265 195 L330 195 L330 245 L365 245 M265 280 L330 280 L330 285 L365 285" stroke="#0891b2" stroke-width="3" fill="none" marker-end="url(#a)"/>
    <path d="M625 170 L690 170 L690 212 L735 212 M625 280 L690 280 L690 315 L735 315 M735 110 L690 110 L690 160 L625 160" stroke="#64748b" stroke-width="3" fill="none" marker-end="url(#a)"/>
    <text x="500" y="35" text-anchor="middle" font-size="15" fill="#475569">Sensores → módulos I/O → PLC → interfaces y actuadores</text>
    </svg></div>
    """, unsafe_allow_html=True)
    st.warning("Diagrama conceptual educativo. No representa el cableado de potencia ni una conexión real al PLC.")
    st.subheader("Secuencia de funcionamiento")
    sequence = [
        "El operador establece la consigna de temperatura (referencia: 70 °C).",
        "La electroválvula permite el ingreso de agua al tanque.",
        "El PT100 con transmisor mide la temperatura.",
        "El ultrasónico supervisa el nivel del agua.",
        "El flotador confirma el nivel mínimo seguro.",
        "El caudalímetro genera pulsos para el conteo rápido.",
        "El PLC valida nivel y circulación antes de habilitar el calentador.",
        "El PLC gobierna el contactor o SSR del calentador.",
        "La bomba circula el agua; el variador puede recibir referencia analógica.",
        "Al alcanzar la consigna, el PLC desactiva el calentamiento.",
    ]
    for i, step in enumerate(sequence, 1):
        st.write(f"**{i}.** {step}")

with tab_specs:
    st.subheader("Selecciona un componente para consultar su ficha técnica")
    st.caption("Elige un TAG o filtra por categoría. La ficha se actualizará automáticamente en el panel derecho.")
    left, right = st.columns([0.88, 1.45], gap="large")

    with left:
        search = st.text_input("Buscar componente", placeholder="Ej. PT100, S01, bomba, PLC...")
        categories = ["Todos"] + sorted(set(d["categoria"] for d in devices))
        category = st.selectbox("Filtrar por categoría", categories)
        signal_options = ["Todos"] + sorted(set(d["senal"] for d in devices))
        signal = st.selectbox("Filtrar por señal", signal_options)
        filtered = [
            d for d in devices
            if (category == "Todos" or d["categoria"] == category)
            and (signal == "Todos" or d["senal"] == signal)
            and search.lower() in (d["tag"] + " " + d["nombre"] + " " + d["variable"]).lower()
        ]
        if filtered:
            labels = [f'{d["tag"]} · {d["nombre"]}' for d in filtered]
            selected_label = st.selectbox("Componente seleccionado", labels, key="component_choice")
            selected = filtered[labels.index(selected_label)]
            st.markdown("---")
            image_url = selected.get("imagen_url")
            image_path = ROOT / selected.get("imagen", "")
            if image_url:
                st.image(image_url, use_container_width=True)
                st.caption(selected.get("fuente_imagen", "Fotografía comercial de referencia."))
            elif image_path.exists():
                st.image(str(image_path), use_container_width=True)
                st.caption("Imagen local del componente.")
            else:
                st.info("No se encontró una imagen para este componente.")
            st.caption("Fotografía de producto referencial. Puede corresponder a una variante comercial distinta; verifica el modelo exacto y la hoja de datos antes de instalarlo.")
            st.markdown(
                f'<span class="tag" style="background:{COLORS.get(selected["senal"], "#475569")}">'
                f'{selected["senal"]} · {SIGNALS.get(selected["senal"], selected["categoria"])}</span>',
                unsafe_allow_html=True
            )
        else:
            selected = None
            st.warning("No se encontraron componentes. Prueba con otro término o filtro.")

    with right:
        if selected:
            st.markdown(f"## {selected['tag']} — {selected['nombre']}")
            st.write(selected["funcion"])
            # Ficha técnica desplegable
            with st.expander("📄 Ficha técnica general", expanded=True):
                a, b = st.columns(2)
                with a:
                    st.markdown(f"**Categoría:** {selected['categoria']}")
                    st.markdown(f"**Variable medida/controlada:** {selected['variable']}")
                    st.markdown(f"**Principio de funcionamiento:** {selected['principio']}")
                    st.markdown(f"**Tipo de salida:** {selected['salida']}")
                with b:
                    st.markdown(f"**Alimentación:** {selected['alimentacion']}")
                    st.markdown(f"**Rango / dato técnico:** {selected['rango']}")
                    st.markdown(f"**Señal I/O:** {selected['senal']} — {SIGNALS.get(selected['senal'], selected['categoria'])}")
                    st.markdown(f"**Dirección / canal:** {selected['direccion']}")
            with st.expander("🔌 Interfaz y conexión", expanded=True):
                st.markdown(f"**Interfaz requerida:** {selected['interfaz']}")
                st.markdown(f"**Conexión y precauciones:** {selected['conexion']}")
            with st.expander("⚠️ Observaciones y datos por confirmar", expanded=False):
                st.write(selected["observaciones"])
                st.info("Los datos marcados como referenciales deben confirmarse con la ficha del fabricante y la configuración real del PLC.")
            with st.expander("🏭 Función dentro del proyecto", expanded=False):
                st.write(selected["funcion"])
                st.write("Forma parte del sistema de medición, control, protección o actuación del tanque industrial de agua.")
        else:
            st.info("Selecciona un componente en el panel izquierdo para visualizar aquí toda su ficha técnica.")

with tab_io:
    st.subheader("Tabla general de asignación I/O")
    rows = [{
        "TAG": d["tag"], "Componente": d["nombre"], "Categoría": d["categoria"],
        "Señal": d["senal"], "Dirección / canal": d["direccion"], "Interfaz": d["interfaz"]
    } for d in devices]
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Descargar tabla I/O CSV",
        df.to_csv(index=False).encode("utf-8-sig"),
        "tabla_IO_GP08.csv", "text/csv"
    )
    st.caption("Las direcciones son ejemplos académicos. Deben validarse con la CPU, módulos y configuración real en TIA Portal. La dirección HSC se asigna al configurar la función de conteo rápido.")

with tab_safety:
    st.subheader("Seguridad del proceso")
    safety_items = [
        ("Calentamiento sin agua", "Interbloqueo por nivel mínimo y protección térmica independiente."),
        ("Sobretemperatura", "Termostato limitador independiente y corte de potencia."),
        ("Choque eléctrico", "Puesta a tierra y protecciones dimensionadas por personal competente."),
        ("Falta de circulación", "Deshabilitar calentador si no se confirma caudal/circulación."),
        ("Quemaduras", "Aislamiento térmico y señalización."),
        ("Sobrepresión", "Tanque y accesorios adecuados a las condiciones de diseño."),
    ]
    for title, body in safety_items:
        with st.expander(title):
            st.write(body)
    st.subheader("Referencias técnicas")
    st.markdown("""
    - [Siemens SITRANS Probe LU240](https://www.siemens.com/es-es/products/sitrans/probe-lu240/)
    - [Manual Siemens S7-1200](https://docs.tia.siemens.cloud/r/simatic_s7_1200_manual_collection_enus_20)
    - [ifm SM6000](https://www.ifm.com/)
    - Consultar la hoja de datos del fabricante para la referencia definitiva de cada componente.
    """)
    st.info("Aplicación educativa. No se comunica con un PLC físico ni acciona maquinaria. Los modelos y direcciones marcados como referenciales deben verificarse.")

st.divider()
st.caption("GP08 · Explorador interactivo de arquitectura I/O · Aplicación educativa desarrollada con Streamlit")
