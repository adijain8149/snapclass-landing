import streamlit as st
import os

from supabase import create_client, Client

class SupabaseMock:
    is_mock = True
    def table(self, *args, **kwargs):
        st.error("🚨 **Database Connection Error**: The Supabase client is not initialized.")
        st.info("💡 **Fix**: Make sure you have added `SUPABASE_URL` and `SUPABASE_KEY` to the **Secrets** section in your Streamlit Cloud dashboard.")
        st.stop()

DEFAULT_SUPABASE_URL = "https://fiwiszpvqfdybffhrxin.supabase.co"
DEFAULT_SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZpd2lzenB2cWZkeWJmZmhyeGluIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzY2NTE3NDEsImV4cCI6MjA5MjIyNzc0MX0.MqOz9bQR_jvuyAElAlbKLLii_OEau0X8IR5ZESp0SEM"

def init_supabase():
    url = None
    key = None

    # Check environment variables
    env_url = os.environ.get("SUPABASE_URL")
    env_key = os.environ.get("SUPABASE_KEY")
    if env_url and str(env_url).strip(' \t\n\r"\'') and env_key and str(env_key).strip(' \t\n\r"\''):
        url = str(env_url).strip(' \t\n\r"\'')
        key = str(env_key).strip(' \t\n\r"\'')

    # Check Streamlit secrets
    if not url or not key:
        try:
            sec_url = st.secrets.get("SUPABASE_URL") if hasattr(st, "secrets") else None
            sec_key = st.secrets.get("SUPABASE_KEY") if hasattr(st, "secrets") else None
            if sec_url and str(sec_url).strip(' \t\n\r"\'') and sec_key and str(sec_key).strip(' \t\n\r"\''):
                url = str(sec_url).strip(' \t\n\r"\'')
                key = str(sec_key).strip(' \t\n\r"\'')
        except Exception:
            pass

    # Hardcoded default fallback
    if not url or not key:
        url = DEFAULT_SUPABASE_URL
        key = DEFAULT_SUPABASE_KEY

    try:
        client = create_client(url, key)
        if client:
            return client
    except Exception:
        pass

    return create_client(DEFAULT_SUPABASE_URL, DEFAULT_SUPABASE_KEY)

supabase = init_supabase()