import os
import time
import streamlit as st
from dotenv import load_dotenv

def get_google_api_key():
    load_dotenv()
    return os.getenv("GOOGLE_API_KEY")

def load_css():
    css_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "styles.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def generate_content_with_retry(client, contents, config, model="gemini-flash-lite-latest", retries=3):
    models = [model, "gemini-1.5-flash-latest", "gemini-2.5-flash", "gemini-1.5-pro-latest"]
    last_error = None
    
    for attempt_model in models:
        for attempt in range(retries):
            try:
                return client.models.generate_content(
                    model=attempt_model,
                    contents=contents,
                    config=config
                )
            except Exception as e:
                last_error = e
                # If 503 (Unavailable) or 429 (Quota Exceeded), sleep and retry
                if "503" in str(e) or "429" in str(e):
                    time.sleep(2 * (attempt + 1))  # Simple backoff
                    continue
                else:
                    break
    raise last_error
