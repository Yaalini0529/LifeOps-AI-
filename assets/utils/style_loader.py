import streamlit as st
from pathlib import Path
import time


def load_css():
    css_path = Path(__file__).parent.parent / "style.css"

    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def safe_rerun():
    """Attempt to rerun the Streamlit app in a way that's compatible
    across Streamlit versions.

    - Prefer `st.experimental_rerun()` when available.
    - Fallback to toggling a query param to trigger a rerun.
    - If neither approach works, call `st.stop()` to gracefully end execution.
    """
    try:
        # Preferred API when available
        st.experimental_rerun()
        return
    except Exception:
        pass

    try:
        params = st.experimental_get_query_params()
        params["_refresh"] = int(time.time())
        st.experimental_set_query_params(**params)
        return
    except Exception:
        pass

    # Last resort
    try:
        st.stop()
    except Exception:
        return