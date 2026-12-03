import streamlit as st
import time
import pandas as pd
import random

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(page_title="MindBalance AI", page_icon="🧠", layout="wide")

# --- ESTILOS CSS (MODO OSCURO PREMIUM) ---
st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #0E1117 0%, #1A1C24 100%); color: #FAFAFA; }
    h1, h2, h3 { color: #4CAF50; font-family: 'Arial', sans-serif; }
    .stButton>button {
        background-color: #4CAF50; color: white; border-radius: 20px; padding: 10px 25px;
        font-size: 16px; font-weight: bold; border: none; box-shadow: 0px 4px 15px rgba(76, 175, 80, 0.4);
        transition: 0.3s; width: 100%;
    }
    .stButton>button:hover { background-color: #45a049; transform: scale(1.02); }
    .metric-card {
        background-color: #1E2129; padding: 20px; border-radius: 15px; text-align: center;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.3); margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- MENÚ LATERAL (Navegación) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2953/2953308.png", width=80)
    st.title("MindBalance AI")
    st.write("---")
    menu = st.radio(
        "Navega por la app:",
        ["📊 Análisis Predictivo", "🧘‍♂️ Juego de Respiración", "💬 Comunidad Anónima", "💡 Recomendaciones"]
    )
    st.write("---")
    st.info("💡 *Esta app es un prototipo educativo de ciberpsicología.*")

# ==========================================
# PÁGINA 1: ANÁLISIS (Tu código original mejorado)
# ==========================================
if menu == "📊 Análisis Predictivo":
    st.markdown("<h1 style='text-align: center;'>📊 Análisis de Bienestar Digital</h1>", unsafe_allow_html=True)
    
    col_input, col_res = st.columns([1, 2])
    
    with col_input:
        st.subheader("📋 Tu Perfil")
        edad = st.number_input("Edad:", min_value=12, max_value=99, value=20)
        ocupacion = st.selectbox("Ocupación:", ["Estudiante de Colegio", "Estudiante Universitario", "Trabajador"])
        horas_uso = st.slider("Horas de pantalla al día:", 0, 16, 8)
        app_favorita = st.selectbox("App de mayor consumo:", ["TikTok", "Instagram", "Videojuegos", "YouTube", "WhatsApp"])
        analizar = st.button("🚀 Iniciar Análisis")

    with col_res:
        if analizar:
            riesgo = "Bajo"
            color_riesgo = "#4CAF50"
            if horas_uso >= 8: riesgo = "ALTO"; color_riesgo = "#F44336"
            elif horas_uso >= 5: riesgo = "MEDIO"; color_riesgo = "#FF9800"

            st.markdown(f"""
            <div class="metric-card">
                <h3 style='color: #A0A0A0; margin:0;'>Nivel de Riesgo Detectado</h3>
                <h1 style='color: {color_riesgo}; font-size: 50px; margin:0;'>{riesgo}</h1>
                <p style='color: #A0A0A0;'>Basado en el Modelo I-PACE</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.write("### 📈 Curva de Ansiedad Digital")
            chart_data = pd.DataFrame({'Horas': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'Ansiedad': [1, 1, 2, 2, 3, 4, 6, 8, 9, 10]})
            st.line_chart(chart_data.set_index('Horas'), color="#FF4B4B")
        else:
            st.info("👈 Completa tu perfil a la izquierda y presiona 'Iniciar Análisis'.")

# ==========================================
# PÁGINA 2: JUEGO DE RESPIRACIÓN (Didáctico)
# ==========================================
elif menu == "🧘‍♂️ Juego de Respiración":
    st.markdown("<h1 style='text-align: center;'>🧘‍♂️ Burbuja de Calma</h1>", unsafe_allow_html=True)
    st.write("Este minijuego te ayuda a reducir la ansiedad por desconexión. Sigue el ritmo de la burbuja.")
    
    if st.button("▶️ Iniciar Juego de Respiración"):
        placeholder = st.empty()
        for ciclo in range(3): # 3 ciclos
            # Inhala
            for i in range(4, 0, -1):
                placeholder.markdown(f"<h1 style='text-align: center; color: #4CAF50; font-size: 100px;'>🟢</h1><h3 style='text-align: center;'>Inhala... {i}</h3>", unsafe_allow_html=True)
                time.sleep(1)
            # Sostén
            for i in range(4, 0, -1):
                placeholder.markdown(f"<h1 style='text-align: center; color: #FF9800; font-size: 100px;'>🟡</h1><h3 style='text-align: center;'>Sostén... {i}</h3>", unsafe_allow_html=True)
                time.sleep(1)
            # Exhala
            for i in range(4, 0, -1):
                placeholder.markdown(f"<h1 style='text-align: center; color: #2196F3; font-size: 100px;'>🔵</h1><h3 style='text-align: center;'>Exhala... {i}</h3>", unsafe_allow_html=True)
                time.sleep(1)
        placeholder.empty()
        st.success("✅ ¡Juego completado! Tu frecuencia cardíaca se ha regulado.")
        st.balloons()

# ==========================================
# PÁGINA 3: COMUNIDAD ANÓNIMA (Social)
# ==========================================
elif menu == "💬 Comunidad Anónima":
    st.markdown("<h1 style='text-align: center;'>💬 Muro de Experiencias</h1>", unsafe_allow_html=True)
    st.write("Comparte cómo te sientes o lee experiencias de otros. Todo es 100% anónimo.")
    
    # Inicializar memoria de la app
    if 'experiencias' not in st.session_state:
        st.session_state.experiencias = [
            "Hoy dejé el celular en otra habitación por 2 horas y me sentí libre. ¡Recomendado!",
            "Me cuesta mucho no revisar TikTok antes de dormir. ¿Algún consejo?",
            "Descubrí que salir a caminar sin música me ayuda a desconectarme."
        ]

    # Formulario para escribir
    with st.form("nueva_experiencia"):
        nueva = st.text_area("Escribe tu experiencia (anónima):")
        enviado = st.form_submit_button("Publicar en el muro")
        if enviado and nueva:
            st.session_state.experiencias.insert(0, nueva)
            st.success("¡Gracias por compartir!")

    # Mostrar experiencias
    st.write("### Últimas experiencias:")
    for exp in st.session_state.experiencias:
        with st.chat_message("user"):
            st.write(exp)

# ==========================================
# PÁGINA 4: RECOMENDACIONES (Dinámico)
# ==========================================
elif menu == "💡 Recomendaciones":
    st.markdown("<h1 style='text-align: center;'>💡 Consejos para tu Bienestar Digital</h1>", unsafe_allow_html=True)
    
    emocion = st.selectbox("¿Cómo te sientes hoy usando el celular?", ["Ansioso/a", "Cansado/a", "Tranquilo/a", "Estresado/a"])
    
    if st.button("Dame un consejo"):
        if emocion == "Ansioso/a":
            st.info("🧘‍♀️ **Consejo:** Haz la regla 3-3-3. Mira 3 cosas a tu alrededor, escucha 3 sonidos y mueve 3 partes de tu cuerpo. Te ayudará a volver al presente.")
            st.markdown("> *Recuerda: La ansiedad por desconexión es normal, tu cerebro está pidiendo dopamina. No te castigues.*")
        elif emocion == "Cansado/a":
            st.info("😴 **Consejo:** Activa el 'Modo Nocturno' y el filtro de luz azul en tu celular 2 horas antes de dormir.")
            st.markdown("> *El insomnio digital es real. Tu cerebro necesita oscuridad para producir melatonina.*")
        elif emocion == "Estresado/a":
            st.info("💨 **Consejo:** Descarga una app de meditación o simplemente cierra los ojos y respira profundo 5 veces.")
            st.markdown("> *El estrés te hace hacer 'doomscrolling' (scrollear noticias malas). Intenta hacer una pausa.*")
        else:
            st.info("🌿 **Consejo:** ¡Sigue así! Aprovecha este momento de calma para leer un libro o salir a caminar sin el celular.")
            st.markdown("> *Aprovecha tu bienestar para reforzar hábitos saludables.*")
