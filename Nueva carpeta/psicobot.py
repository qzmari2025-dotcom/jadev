import streamlit as st
from google import genai
import os

# Coloca aquí tu API Key directamente (o usa variables de entorno si prefieres)
API_KEY = "AIzaSyDxIf57Wpk2jHe2zpXLtm_1mxLKtPY698A"  # <--- Pega tu API Key aquí
client = genai.Client(api_key=API_KEY)

# Guardar historial en la sesión
if "historial" not in st.session_state:
    st.session_state.historial = ["Eres un asistente de apoyo emocional."]

st.title("💛 Asistente de Apoyo Emocional")
mensaje = st.text_input("Escribe tu mensaje:")

if st.button("Enviar"):
    st.session_state.historial.append(f"Usuario: {mensaje}")
    prompt = "\n".join(st.session_state.historial)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    respuesta = response.text
    st.session_state.historial.append(f"Asistente: {respuesta}")
    st.write(f"**Asistente:** {respuesta}")