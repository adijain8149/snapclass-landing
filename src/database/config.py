import streamlit as st
import os

from supabase import create_client, Client

class SupabaseMock:
    is_mock = True
    def table(self, *args, **kwargs):
        st.error("🚨 **Database Connection Error**: The Supabase client is not initialized.")
        st.info("💡 **Fix**: Make sure you have added `SUPABASE_URL` and `SUPABASE_KEY` to the **Secrets** section in your Streamlit Cloud dashboard.")
        st.stop()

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
        return None

    try:
        return create_client(url, key)
    except Exception as e:
        return None

supabase = init_supabase()
if supabase is None:
    supabase = SupabaseMock()