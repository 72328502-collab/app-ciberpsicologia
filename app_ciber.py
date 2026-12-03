import streamlit as st
import time
import pandas as pd
import datetime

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
        ["📊 Análisis Predictivo", "🧘‍♂️ Juego de Respiración", "🐣 Mascota Virtual", "💬 Comunidad Anónima", "💡 Recomendaciones"]
    )
    st.write("---")
    st.info("💡 *Esta app es un prototipo educativo de ciberpsicología.*")

# ==========================================
# PÁGINA 1: ANÁLISIS (Predictivo)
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
# PÁGINA 2: JUEGO DE RESPIRACIÓN
# ==========================================
elif menu == "🧘‍♂️ Juego de Respiración":
    st.markdown("<h1 style='text-align: center;'>🧘‍♂️ Burbuja de Calma</h1>", unsafe_allow_html=True)
    st.write("Este minijuego te ayuda a reducir la ansiedad por desconexión. Sigue el ritmo de la burbuja.")
    
    if st.button("▶️ Iniciar Juego de Respiración"):
        placeholder = st.empty()
        for ciclo in range(3):
            for i in range(4, 0, -1):
                placeholder.markdown(f"<h1 style='text-align: center; color: #4CAF50; font-size: 100px;'>🟢</h1><h3 style='text-align: center;'>Inhala... {i}</h3>", unsafe_allow_html=True)
                time.sleep(1)
            for i in range(4, 0, -1):
                placeholder.markdown(f"<h1 style='text-align: center; color: #FF9800; font-size: 100px;'>🟡</h1><h3 style='text-align: center;'>Sostén... {i}</h3>", unsafe_allow_html=True)
                time.sleep(1)
            for i in range(4, 0, -1):
                placeholder.markdown(f"<h1 style='text-align: center; color: #2196F3; font-size: 100px;'>🔵</h1><h3 style='text-align: center;'>Exhala... {i}</h3>", unsafe_allow_html=True)
                time.sleep(1)
        placeholder.empty()
        st.success("✅ ¡Juego completado! Tu frecuencia cardíaca se ha regulado.")
        st.balloons()

# ==========================================
# PÁGINA 3: MASCOTA VIRTUAL Y RECOMPENSAS
# ==========================================
elif menu == "🐣 Mascota Virtual":
    st.markdown("<h1 style='text-align: center;'>🐣 Tu Mascota de Descanso Digital</h1>", unsafe_allow_html=True)
    st.write("Deja el celular, cumple tu reto y gana recompensas para tu mascota.")
    
    if 'estado_mascota' not in st.session_state: st.session_state.estado_mascota = 'idle'
    if 'xp' not in st.session_state: st.session_state.xp = 0
    if 'monedas' not in st.session_state: st.session_state.monedas = 0
    if 'medallas' not in st.session_state: st.session_state.medallas = []
    if 'evolucion' not in st.session_state: st.session_state.evolucion = "🥚 Huevo"
    if 'tiempo_inicio' not in st.session_state: st.session_state.tiempo_inicio = None
    if 'duracion_objetivo' not in st.session_state: st.session_state.duracion_objetivo = 0

    def actualizar_evolucion():
        if st.session_state.xp >= 100: st.session_state.evolucion = "🦅 Adulto"
        elif st.session_state.xp >= 50: st.session_state.evolucion = "🐥 Joven"
        elif st.session_state.xp >= 20: st.session_state.evolucion = "🐣 Bebé"
        else: st.session_state.evolucion = "🥚 Huevo"

    col_mascota, col_acciones = st.columns([1, 1])
    
    with col_mascota:
        st.write("### Tu Mascota")
        if st.session_state.estado_mascota == 'idle':
            st.markdown("<h1 style='text-align: center; font-size: 150px;'>🐣</h1>", unsafe_allow_html=True)
            st.info("Tu mascota quiere jugar. ¡Inicia un reto de descanso!")
        elif st.session_state.estado_mascota == 'sleeping':
            st.markdown("<h1 style='text-align: center; font-size: 150px;'>😴</h1>", unsafe_allow_html=True)
            st.warning("Shhh... Tu mascota está durmiendo. ¡No toques el celular!")
        elif st.session_state.estado_mascota == 'happy':
            st.markdown("<h1 style='text-align: center; font-size: 150px;'>😄</h1>", unsafe_allow_html=True)
            st.success("¡Tu mascota está feliz! Has completado tu reto.")
        elif st.session_state.estado_mascota == 'tired':
            st.markdown("<h1 style='text-align: center; font-size: 150px;'>😫</h1>", unsafe_allow_html=True)
            st.error("Mascota cansada. Tomaste el celular antes de tiempo.")

    with col_acciones:
        st.write("### Panel de Control")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Etapa", st.session_state.evolucion)
        c2.metric("XP", f"{st.session_state.xp}/100")
        c3.metric("Monedas 🪙", st.session_state.monedas)
        
        if st.session_state.medallas:
            st.write(f"**Tus Medallas:** {' '.join(st.session_state.medallas)}")
        
        st.write("---")
        
        if st.session_state.estado_mascota in ['idle', 'happy', 'tired']:
            st.write("**Configurar Reto de Descanso:**")
            minutos_descanso = st.slider("¿Cuántos minutos vas a dejar el celular?", 1, 60, 15)
            
            if st.button("🌙 Aceptar el Reto y Bloquear"):
                st.session_state.estado_mascota = 'sleeping'
                st.session_state.tiempo_inicio = datetime.datetime.now()
                st.session_state.duracion_objetivo = minutos_descanso
                st.rerun()

        if st.session_state.estado_mascota == 'sleeping':
            tiempo_actual = datetime.datetime.now()
            tiempo_transcurrido = (tiempo_actual - st.session_state.tiempo_inicio).total_seconds() / 60
            tiempo_restante = st.session_state.duracion_objetivo - tiempo_transcurrido
            
            if tiempo_restante > 0:
                st.info(f"⏳ **Reto en curso.** Te faltan **{int(tiempo_restante)} minutos** para ganar tu recompensa.")
                st.write("Cierra la app y vuelve cuando termine el tiempo para reclamar tu premio.")
                
                # Botón para actualizar el tiempo manualmente
                if st.button("🔄 Actualizar tiempo"):
                    st.rerun()
                
                if st.button("❌ Me distraje y tomé el celular"):
                    st.session_state.estado_mascota = 'tired'
                    st.session_state.tiempo_inicio = None
                    st.rerun()
            else:
                st.success("🎉 ¡El tiempo ha terminado! Reclama tu recompensa.")
                if st.button("🎁 Reclamar Recompensa"):
                    st.session_state.estado_mascota = 'happy'
                    st.session_state.xp += 20
                    st.session_state.monedas += 10
                    
                    if len(st.session_state.medallas) == 0 and st.session_state.duracion_objetivo >= 15:
                        st.session_state.medallas.append("🥉 Primer Descanso")
                    elif len(st.session_state.medallas) == 1 and st.session_state.duracion_objetivo >= 30:
                        st.session_state.medallas.append("🥈 Maestro del Tiempo")
                        
                    actualizar_evolucion()
                    st.balloons()
                    st.rerun()
        
        if st.session_state.estado_mascota == 'tired':
            if st.button("Intentar de nuevo"):
                st.session_state.estado_mascota = 'idle'
                st.rerun()

# ==========================================
# PÁGINA 4: COMUNIDAD ANÓNIMA
# ==========================================
elif menu == "💬 Comunidad Anónima":
    st.markdown("<h1 style='text-align: center;'>💬 Muro de Experiencias</h1>", unsafe_allow_html=True)
    st.write("Comparte cómo te sientes o lee experiencias de otros. Todo es 100% anónimo.")
    
    if 'experiencias' not in st.session_state:
        st.session_state.experiencias = [
            "Hoy dejé el celular en otra habitación por 2 horas y me sentí libre. ¡Recomendado!",
            "Me cuesta mucho no revisar TikTok antes de dormir. ¿Algún consejo?",
            "Descubrí que salir a caminar sin música me ayuda a desconectarme."
        ]

    with st.form("nueva_experiencia"):
        nueva = st.text_area("Escribe tu experiencia (anónima):")
        enviado = st.form_submit_button("Publicar en el muro")
        if enviado and nueva:
            st.session_state.experiencias.insert(0, nueva)
            st.success("¡Gracias por compartir!")

    st.write("### Últimas experiencias:")
    for exp in st.session_state.experiencias:
        with st.chat_message("user"):
            st.write(exp)

# ==========================================
# PÁGINA 5: RECOMENDACIONES (Empático)
# ==========================================
elif menu == "💡 Recomendaciones":
    st.markdown("<h1 style='text-align: center;'>💡 Espacio de Escucha y Apoyo</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #A0A0A0;'>Un lugar seguro para reflexionar sobre tu relación con la tecnología.</p>", unsafe_allow_html=True)
    st.write("---")
    
    emocion = st.selectbox("¿Cómo te sientes hoy respecto a tu uso del celular?", ["Selecciona una opción...", "Me siento ansioso/a o inquieto/a", "Estoy agotado/a o cansado/a", "Me siento tranquilo/a y en control", "Me siento estresado/a por las redes"])
    
    if st.button("Quiero recibir apoyo"):
        if emocion == "Selecciona una opción...":
            st.warning("Por favor, selecciona cómo te sientes para poder ayudarte mejor.")
        elif emocion == "Me siento ansioso/a o inquieto/a":
            st.markdown("""
            <div style="background-color: #1E2129; padding: 20px; border-radius: 10px; border-left: 5px solid #FF9800;">
                <h4 style="color: #FF9800;">Te escuchamos...</h4>
                <p>Es completamente normal sentir ansiedad cuando no estás revisando el celular. Tu cerebro se ha acostumbrado a una dosis rápida de dopamina y ahora le está pidiendo más. <strong>No te castigues por sentirte así.</strong></p>
                <p><strong>Un pequeño paso:</strong> Haz la regla 3-3-3. Mira 3 cosas a tu alrededor, escucha 3 sonidos y mueve 3 partes de tu cuerpo.</p>
                <p><em>"La ansiedad por desconexión es una señal de que necesitas un respiro, no un castigo."</em></p>
            </div>
            """, unsafe_allow_html=True)
        elif emocion == "Estoy agotado/a o cansado/a":
            st.markdown("""
            <div style="background-color: #1E2129; padding: 20px; border-radius: 10px; border-left: 5px solid #2196F3;">
                <h4 style="color: #2196F3;">Descansa, lo mereces...</h4>
                <p>El cansancio digital es real. Las pantallas emiten luz azul que altera tu sueño. <strong>No eres débil por estar agotado, tu cuerpo te está pidiendo pausa.</strong></p>
                <p><strong>Un pequeño paso:</strong> Activa el filtro de luz cálida en tu celular y deja el celular fuera de tu habitación esta noche.</p>
                <p><em>"Tu valor no se mide por tu productividad ni por tus notificaciones."</em></p>
            </div>
            """, unsafe_allow_html=True)
        elif emocion == "Me siento estresado/a por las redes":
            st.markdown("""
            <div style="background-color: #1E2129; padding: 20px; border-radius: 10px; border-left: 5px solid #F44336;">
                <h4 style="color: #F44336;">Respira, el mundo puede esperar...</h4>
                <p>El scroll infinito está diseñado para atraparte, <strong>no es tu culpa caer en él.</strong></p>
                <p><strong>Un pequeño paso:</strong> Inhala contando hasta 4 y exhala contando hasta 6. Silencia las notificaciones de las apps que más te generan estrés.</p>
                <p><em>"No tienes que estar disponible para todos, todo el tiempo. Tu paz mental es prioridad."</em></p>
            </div>
            """, unsafe_allow_html=True)
        elif emocion == "Me siento tranquilo/a y en control":
            st.markdown("""
            <div style="background-color: #1E2129; padding: 20px; border-radius: 10px; border-left: 5px solid #4CAF50;">
                <h4 style="color: #4CAF50;">¡Nos alegra mucho leer esto!</h4>
                <p>Has logrado un equilibrio saludable. Reconocerlo es el primer paso para mantenerlo. <strong>Estás haciendo un gran trabajo cuidando de ti.</strong></p>
                <p><strong>Un pequeño paso:</strong> Aprovecha esta energía para hacer algo que te desconecte: leer un libro físico o caminar sin celular.</p>
                <p><em>"El bienestar digital no significa eliminar la tecnología, sino usarla de forma consciente."</em></p>
            </div>
            """, unsafe_allow_html=True)
