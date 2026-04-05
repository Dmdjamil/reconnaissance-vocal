import streamlit as st
import speech_recognition as sr
import av
from streamlit_webrtc import webrtc_streamer, WebRtcMode

st.title("🎤 Application de Reconnaissance Vocale (Cloud)")

recognizer = sr.Recognizer()

# Choix API
api = st.selectbox(
    "Choisissez l'API",
    ["Google"]
)

# Choix langue
lang = st.selectbox(
    "Langue",
    ["fr-FR", "en-US", "ar-SA"]
)

audio_frames = []

def audio_callback(frame):
    audio_frames.append(frame)
    return frame

webrtc_streamer(
    key="speech",
    mode=WebRtcMode.SENDRECV,
    audio_frame_callback=audio_callback,
    media_stream_constraints={"audio": True, "video": False},
)

if st.button("📝 Transcrire"):
    if len(audio_frames) == 0:
        st.warning("Aucun audio détecté")
    else:
        try:
            audio_data = b"".join([f.to_ndarray().tobytes() for f in audio_frames])
            audio = sr.AudioData(audio_data, 16000, 2)

            text = recognizer.recognize_google(audio, language=lang)

            st.success(f"📝 Texte : {text}")

            # Sauvegarde
            with open("transcription.txt", "a", encoding="utf-8") as f:
                f.write(text + "\n")

        except Exception as e:
            st.error(f"Erreur : {str(e)}")