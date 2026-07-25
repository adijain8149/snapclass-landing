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
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_KEY")

    if not url or not key:
        try:
            if "SUPABASE_URL" in st.secrets:
                url = st.secrets.get("SUPABASE_URL")
                key = st.secrets.get("SUPABASE_KEY")
        except Exception:
            pass

    if not url or not key:
        url = DEFAULT_SUPABASE_URL
        key = DEFAULT_SUPABASE_KEY

    if url:
        url = str(url).strip(' \t\n\r"\'')
    if key:
        key = str(key).strip(' \t\n\r"\'')

    try:
        return create_client(url, key)
    except Exception as e:
        return None

supabase = init_supabase()
if supabase is None:
    supabase = SupabaseMock()