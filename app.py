import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="GP08 | Sistema de control térmico", page_icon="🏭", layout="wide")
ROOT = Path(__file__).resolve().parent

def find_asset(relative_path):
    """Busca archivos tanto junto a app.py como dentro de assets/."""
    candidate = ROOT / relative_path
    if candidate.is_file():
        return candidate
    candidate = ROOT / "assets" / Path(relative_path).name
    if candidate.is_file():
        return candidate
    return None

data_file = ROOT / "dispositivos.json"
with data_file.open(encoding="utf-8") as f:
    devices = json.load(f)
by_tag = {d["tag"]: d for d in devices}
if "selected_tag" not in st.session_state:
    st.session_state.selected_tag = "S01"

SIGNALS = {"DI":"Entrada digital", "DO":"Salida digital", "AI":"Entrada analógica", "AO":"Salida analógica", "HSC":"Contador rápido", "DO + AO":"Mando digital + referencia analógica", "POWER":"Alimentación", "PLC":"Controlador", "PROTECT":"Protección"}
COLORS = {"DI":"#2563eb", "DO":"#ea580c", "AI":"#0891b2", "AO":"#7c3aed", "HSC":"#15803d", "DO + AO":"#7c3aed", "POWER":"#64748b", "PLC":"#0f766e", "PROTECT":"#b91c1c"}

st.markdown("""
<style>
.block-container{padding-top:1.1rem;padding-bottom:2.5rem;max-width:1500px}
.hero-title{font-size:2.15rem;font-weight:800;margin:0;color:#f8fafc}
.hero-sub{color:#dbeafe;font-size:1rem;margin:.3rem 0 0}
.section-label{font-weight:800;letter-spacing:.04em;color:#dbeafe;text-transform:uppercase;font-size:.8rem}
div.stButton>button{width:100%;min-height:3.1rem;border-radius:11px;border:1px solid #64748b;font-weight:650}
div.stButton>button:hover{border-color:#38bdf8;color:#0284c7}
[data-testid="stMetric"]{background:#f1f5f9;padding:12px;border-radius:12px;color:#0f172a}
div[data-testid="stExpander"]{border-radius:10px}
/* Métricas con contraste alto: evita tarjetas blancas y texto casi invisible */
div[data-testid="stMetric"]{background:#172b3d !important;border:1px solid #35536d;border-radius:12px;padding:14px 16px !important}
div[data-testid="stMetricLabel"],div[data-testid="stMetricLabel"] p{color:#cbd5e1 !important;font-weight:700 !important}
div[data-testid="stMetricValue"],div[data-testid="stMetricValue"] div{color:#ffffff !important;font-weight:800 !important}
div[data-testid="stMetricDelta"]{color:#bae6fd !important}
.component-hint{background:linear-gradient(120deg,#102b40,#173b50);border:1px solid #315b73;border-radius:12px;padding:14px 16px;color:#e2e8f0;margin:.5rem 0 1rem}
.photo-note{font-size:.78rem;color:#94a3b8}

</style>
""", unsafe_allow_html=True)

# Main screen: industrial photograph with educational component markers.
bg = find_asset("industrial_room.png")
hotspots = find_asset("industrial_room_hotspots.jpg")
hero_image = hotspots if hotspots else bg
if hero_image:
    st.image(str(hero_image), use_container_width=True)
else:
    st.warning("No se encontró la imagen del entorno. Comprueba que la carpeta assets esté incluida en GitHub.")
st.markdown('<div class="hero-title">Sistema de control térmico</div><div class="hero-sub">Tanque industrial de agua · medición, circulación y regulación automática · PLC Siemens S7-1200</div>', unsafe_allow_html=True)
st.caption("Entorno industrial ilustrativo. Los marcadores S01–Y03 y PLC indican zonas aproximadas; no son una ubicación de montaje ni un plano de instalación.")

sensors=[d for d in devices if d["categoria"]=="Sensor"]
actuators=[d for d in devices if d["categoria"]=="Actuador"]
control=[d for d in devices if d["categoria"] not in ("Sensor","Actuador")]

st.markdown("### Explora la instalación por componentes")
st.markdown('<div class="component-hint"><b>Cómo usar:</b> identifica los marcadores sobre la fotografía y selecciona el TAG correspondiente en los botones. La fotografía del equipo y su información técnica aparecerán en el panel inferior.</div>', unsafe_allow_html=True)

def component_group(title, items, columns=4):
    st.markdown(f"**{title}**")
    cols=st.columns(columns)
    for i,d in enumerate(items):
        with cols[i%columns]:
            active = st.session_state.selected_tag == d["tag"]
            label = ("✓ " if active else "") + d["tag"] + " · " + d["nombre"].split(" ")[0]
            if st.button(label, key=f"pick_{d['tag']}", type="primary" if active else "secondary"):
                st.session_state.selected_tag=d["tag"]
                st.rerun()

component_group("Sensores", sensors, 4)
component_group("Actuadores", actuators, 3)
component_group("Control, alimentación e interfaces", control, 4)

selected=by_tag[st.session_state.selected_tag]
st.divider()
st.markdown(f"## {selected['tag']} — {selected['nombre']}")
photo_col, info_col=st.columns([0.9,1.35],gap="large")
with photo_col:
    local_photo = find_asset(selected.get("imagen", ""))
    if selected.get("foto_url"):
        try:
            st.image(selected["foto_url"], use_container_width=True)
            st.caption("Fotografía de producto referencial. El modelo comercial puede variar respecto al equipo definitivo.")
        except Exception:
            if local_photo:
                st.image(str(local_photo), use_container_width=True)
                st.caption("No se pudo cargar la fotografía externa; se muestra la imagen local.")
            else:
                st.info("No se pudo cargar la fotografía externa y no se encontró la imagen local. Verifica que hayas subido la carpeta assets.")
    elif local_photo:
        st.image(str(local_photo), use_container_width=True)
        st.caption("Imagen referencial del componente; confirma el modelo definitivo con su ficha del fabricante.")
    else:
        st.info("No se encontró la imagen local del componente. Sube la carpeta assets completa desde el ZIP.")
    st.markdown(f"**Señal:** `{selected['senal']}` · {SIGNALS.get(selected['senal'],selected['categoria'])}")
with info_col:
    st.write(selected["funcion"])
    x,y=st.columns(2)
    x.metric("Categoría",selected["categoria"])
    y.metric("Identificador",selected["tag"])
    with st.expander("📋 Información técnica resumida",expanded=True):
        st.markdown(f"**Variable:** {selected['variable']}  \n**Principio:** {selected['principio']}  \n**Salida:** {selected['salida']}  \n**Alimentación:** {selected['alimentacion']}  \n**Rango / dato técnico:** {selected['rango']}")
    with st.expander("🔌 Conexión con el sistema"):
        st.markdown(f"**Dirección/canal:** {selected['direccion']}  \n**Interfaz:** {selected['interfaz']}  \n**Conexión y precauciones:** {selected['conexion']}")
    with st.expander("⚠️ Observaciones por confirmar"):
        st.write(selected["observaciones"])

st.divider()
tab_arch,tab_io,tab_seq,tab_safe=st.tabs(["🏭 Arquitectura del proceso","📋 Tabla I/O","🔄 Secuencia de operación","🛡️ Seguridad y referencias"])
with tab_arch:
    st.subheader("Arquitectura conceptual")
    if bg:
        st.image(str(bg), use_container_width=True, caption="Entorno industrial ilustrativo. La arquitectura funcional se describe a continuación.")
    else:
        st.warning("Falta assets/industrial_room.png. Sube la carpeta assets completa para mostrar el entorno industrial.")
    st.info("Sensores → módulos de entrada → PLC S7-1200 → interfaces de potencia → calentador, bomba y electroválvula. Este esquema es educativo y no equivale a un plano de cableado.")
    st.markdown("#### Selección rápida desde la arquitectura")
    quick_cols=st.columns(4)
    quick_tags=["S01","S02","S03","S04","Y01","Y02","Y03","PLC01"]
    for i,tag in enumerate(quick_tags):
        item=by_tag[tag]
        with quick_cols[i%4]:
            if st.button(f"{tag} · {item['nombre'].split(' ')[0]}",key=f"arch_{tag}",use_container_width=True):
                st.session_state.selected_tag=tag
                st.rerun()
with tab_io:
    rows=[{"TAG":d["tag"],"Componente":d["nombre"],"Categoría":d["categoria"],"Señal":d["senal"],"Dirección/canal":d["direccion"],"Interfaz":d["interfaz"]} for d in devices]
    df=pd.DataFrame(rows)
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.download_button("⬇️ Descargar tabla I/O CSV",df.to_csv(index=False).encode("utf-8-sig"),"tabla_IO_GP08.csv","text/csv")
    st.caption("Direcciones ilustrativas: validar en TIA Portal según CPU, módulos y configuración real. El HSC se asigna en la configuración de hardware.")
with tab_seq:
    sequence=["El operador establece una consigna de referencia de 70 °C.","La electroválvula permite el ingreso de agua.","El PT100 mide la temperatura y el transmisor entrega 4–20 mA.","El sensor ultrasónico supervisa el nivel.","El flotador confirma el nivel mínimo de seguridad.","El caudalímetro genera pulsos para la entrada rápida HSC.","El PLC valida nivel y circulación antes de habilitar el calentador.","El PLC acciona el contactor o SSR del calentador.","La bomba recircula el agua; el variador regula la velocidad si corresponde.","Al alcanzar la consigna, el PLC desactiva el calentamiento."]
    for i,s in enumerate(sequence,1): st.write(f"**{i}.** {s}")
with tab_safe:
    safety=[("Calentamiento sin agua","Interbloqueo por nivel mínimo y termostato independiente."),("Sobretemperatura","Limitador térmico independiente y corte de potencia."),("Falta de circulación","Deshabilitar el calentador si no se confirma caudal."),("Choque eléctrico","Puesta a tierra y protecciones dimensionadas por personal competente."),("Quemaduras","Aislamiento térmico y señalización."),("Sobrepresión","Tanque y accesorios adecuados a las condiciones de diseño.")]
    for title,body in safety:
        with st.expander(title): st.write(body)
    st.markdown("**Referencias:** [Siemens S7-1200](https://www.siemens.com/), [Siemens SITRANS LU240](https://www.siemens.com/), [ifm SM6000](https://www.ifm.com/).")
    st.warning("Aplicación educativa. No se conecta a un PLC físico ni acciona maquinaria. Las fotografías son referenciales y los datos deben contrastarse con las hojas técnicas del modelo seleccionado.")

st.divider()
st.caption("GP08 · Mecatrónica Industrial · Explorador interactivo de componentes I/O")
