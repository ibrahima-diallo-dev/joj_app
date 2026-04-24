import streamlit as st
import webbrowser

st.set_page_config(page_title="JOJ Immersive Fan", layout="centered")

st.title("🎮 JOJ Immersive Fan")
st.write("Expérience spectateur immersive 🇸🇳")

menu = st.sidebar.selectbox("Menu", ["Accueil", "Assistant", "Navigation", "VR"])

# ACCUEIL
if menu == "Accueil":
    st.header("Bienvenue")
    st.write("Explore les JOJ avec une expérience immersive")

# ASSISTANT IA
elif menu == "Assistant":
    st.header("🤖 Assistant intelligent")
    
    user_input = st.text_input("Pose ta question")

    if user_input:
        if "aller" in user_input:
            st.success("👉 Prends le TER puis un taxi 🚆🚕")
        elif "match" in user_input:
            st.info("⚽ Un match commence dans 1h à Diamniadio")
        elif "perdu" in user_input:
            st.warning("📍 Active la navigation pour être guidé")
        else:
            st.write("Je suis là pour t'aider pendant les JOJ 👍")

# NAVIGATION
elif menu == "Navigation":
    st.header("🗺️ Navigation")

    destination = st.selectbox("Choisir destination", ["Stade Diamniadio", "Village Olympique"])

    if destination:
        st.success("🚆 TER - 25 min")
        st.info("🚌 BRT - 35 min")
        st.warning("🚕 Taxi - 20 min")

# VR
elif menu == "VR":
    st.header("🎮 Expérience immersive")

    if st.button("Ouvrir la VR"):
        webbrowser.open("vr.html")

    st.write("Explore le stade en immersion 360°")