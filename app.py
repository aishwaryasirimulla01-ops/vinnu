import streamlit as st
import requests
import io
from pathlib import Path
from ibm_watson import TextToSpeechV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

# -----------------------------
# CONFIGURATION
# -----------------------------
HUGGINGFACE_API_URL = "https://api-inference.huggingface.co/models/ibm-granite/granite-3.2-2b-instruct"
HUGGINGFACE_API_TOKEN = "YOUR_HUGGINGFACE_API_KEY"  # Replace with your HF token
IBM_API_KEY = "YOUR_IBM_API_KEY"                    # Replace with your IBM API key
IBM_TTS_URL = "https://api.us-south.text-to-speech.watson.cloud.ibm.com"  # Modify region if needed

# -----------------------------
# SETUP IBM TTS CLIENT
# -----------------------------
authenticator = IAMAuthenticator(IBM_API_KEY)
tts = TextToSpeechV1(authenticator=authenticator)
tts.set_service_url(IBM_TTS_URL)

# -----------------------------
# STREAMLIT PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="EchoVerse - AI Audiobook Creator",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 EchoVerse: AI Audiobook Creator")
st.markdown("""
Transform your text into expressive, natural-sounding audio with **tone-adaptive rewriting** and **AI narration**.  
*Powered by IBM Watsonx Granite and Watson Text-to-Speech.*
""")

st.di
