import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.config import GROQ_API_KEY, GROQ_MODEL

def get_chatgroq_model():
    api_key = GROQ_API_KEY or os.getenv("GROQ_API_KEY", "")
    if not api_key:
        raise RuntimeError("Groq API key not set in config/config.py")
    try:
        from groq import Groq
        from langchain_groq import ChatGroq
        return ChatGroq(api_key=api_key, model_name=GROQ_MODEL)
    except Exception as e:
        raise RuntimeError(f"Failed to load model: {str(e)}")
