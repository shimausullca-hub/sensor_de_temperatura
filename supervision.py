import streamlit as st
import random

def mostrar_supervision():
    """Panel educativo. Los valores mostrados son simulados, no lecturas reales del PLC."""
    st.subheader("Supervisión del tanque industrial")

    if "temperatura_simulada" not in st.session_state:
        st.session_state.temperatura_simulada = 25.0
    if "nivel_simulado" not in st.session_state:
        st.session_state.nivel_simulado = 38

    if st.button("Actualizar valores de simulación", key="actualizar_supervision"):
        st.session_state.temperatura_simulada = round(
            max(15, min(85, st.session_state.temperatura_simulada + random.uniform(-2, 3))), 1
        )
        st.session_state.nivel_simulado = max(
            0, min(100, st.session_state.nivel_simulado + random.randint(-3, 5))
        )

    temperatura = st.session_state.temperatura_simulada
    nivel = st.session_state.nivel_simulado

    col_temp, col_nivel = st.columns(2)
    with col_temp:
        st.metric("Temperatura actual", f"{temperatura:.1f} °C", "Consigna: 70 °C")
        st.progress(min(1.0, max(0.0, temperatura / 100)))
    with col_nivel:
        st.metric("Nivel del tanque", f"{nivel} %")
        st.progress(nivel / 100)

    if nivel < 20:
        st.warning("Nivel bajo: el calentador debe permanecer desactivado.")
    elif temperatura >= 70:
        st.success("Temperatura de consigna alcanzada.")
    else:
        st.info("Temperatura por debajo de la consigna.")

    st.caption("Simulación educativa: no existe conexión física con el PLC ni con los sensores.")
