from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Explorador interactivo de arquitectura I/O | GP08",
    page_icon="🌡️",
    layout="wide",
)

BASE = Path(__file__).parent

def cargar_aplicacion():
    html = (BASE / "index.html").read_text(encoding="utf-8")
    css = (BASE / "styles.css").read_text(encoding="utf-8")
    data_js = (BASE / "data.js").read_text(encoding="utf-8")
    app_js = (BASE / "app.js").read_text(encoding="utf-8")

    html = html.replace(
        '<link rel="stylesheet" href="styles.css">',
        f"<style>{css}</style>"
    )
    html = html.replace(
        '<script src="data.js"></script><script src="app.js"></script>',
        f"<script>{data_js}</script><script>{app_js}</script>"
    )
    return html

st.markdown(
    """
    <style>
      .block-container {padding: 0 !important; max-width: 100% !important;}
      header[data-testid="stHeader"] {display:none;}
      footer {display:none;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = cargar_aplicacion()
components.html(html, height=2600, scrolling=True)
