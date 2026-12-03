import streamlit as st
import time
import pandas as pd

st.set_page_config(page_title="MindBalance AI", page_icon="🧠", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    h1, h2, h3 { color: #4CAF50; }
    .stButton>button { background-color: #4CAF50; color: white; border-radius: 12px; padding: 10px 24px; font-size: 16px; border: none; }
    </style>
    """, unsafe_allow_html=True)

st.title("🧠 MindBalance AI")
st.markdown("*Sistema de Detección Predictiva e Intervención Ciberpsicológica*")
st.write("---")

with st.sidebar:
    st.header("📋 Perfil del Usuario")
    edad = st.number_input("Edad:", min_value=12, max_value=99, value=18)
    ocupacion = st.selectbox("Ocupación:", ["Estudiante de Colegio (Adolescente)", "Estudiante Universitario", "Trabajador"])
    horas_uso = st.slider("Horas de pantalla al día:", 0, 16, 6)
    app_favorita = st.selectbox("App de mayor consumo:", ["TikTok", "Instagram", "Videojuegos", "YouTube", "WhatsApp"])
    st.write("---")
    analizar = st.button("🚀 Iniciar Análisis Predictivo")

if analizar:
    st.subheader("📊 Resultados del Análisis Predictivo")
    riesgo = "Bajo"
    if horas_uso >= 8: riesgo = "ALTO"
    elif horas_uso >= 5: riesgo = "MEDIO"

    col1, col2, col3 = st.columns(3)
    with col1: st.metric(label="Nivel de Riesgo", value=riesgo)
    with col2: st.metric(label="Horas diarias", value=f"{horas_uso} hrs")
    with col3: st.metric(label="App principal", value=app_favorita)

    st.write("### 📈 Predicción de Curva de Ansiedad (Modelo I-PACE)")
    chart_data = pd.DataFrame({'Horas': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'Ansiedad': [1, 1, 2, 2, 3, 4, 6, 8, 9, 10]})
    st.line_chart(chart_data.set_index('Horas'), color="#FF4B4B")

    st.write("---")
    if riesgo == "ALTO":
        st.error(f"⚠️ **ALERTA:** Uso compulsivo detectado en {app_favorita} ({ocupacion}).")
        st.markdown("### 🧘‍♂️ Intervención: Pausa Activa")
        if st.button("▶️ Iniciar Respiración (30s)"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            for i in range(30, 0, -1):
                progress_bar.progress((30 - i + 1) / 30)
                if i > 20: status_text.markdown(f"### 🫁 **Inhala**... ({i}s)")
                elif i > 10: status_text.markdown(f"### ⏸️ **Sostén**... ({i}s)")
                else: status_text.markdown(f"### 💨 **Exhala**... ({i}s)")
                time.sleep(1)
            status_text.markdown("### ✅ ¡Ansiedad reducida!")
            st.balloons()
    elif riesgo == "MEDIO":
        st.warning("🔔 **ATENCIÓN:** Uso por encima del promedio. Aplica la regla 20-20-20.")
    else:
        st.success("✅ **SALUDABLE:** ¡Buen uso digital!")
