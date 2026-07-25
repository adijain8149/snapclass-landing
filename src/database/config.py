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
    try:
        url = None
        key = None

        if hasattr(st, "secrets") and "SUPABASE_URL" in st.secrets:
            url = st.secrets["SUPABASE_URL"]
            key = st.secrets["SUPABASE_KEY"]
        elif "SUPABASE_URL" in os.environ and "SUPABASE_KEY" in os.environ:
            url = os.environ["SUPABASE_URL"]
            key = os.environ["SUPABASE_KEY"]

        if not url or not key:
            return None

        return create_client(url, key)
    except Exception as e:
        return None

supabase = init_supabase()
if supabase is None:
    supabase = SupabaseMock()