import streamlit as st
import time


def safe_rerun():
    """Attempt to rerun the Streamlit app in a way that's compatible
    across Streamlit versions.
    
    - Prefer `st.rerun()` (Streamlit 1.27+)
    - Fallback to `st.experimental_rerun()` (older versions)
    - Last resort: toggle query params or call st.stop()
    """
    try:
        # Latest Streamlit API (1.27+)
        st.rerun()
        return
    except AttributeError:
        pass

    try:
        # Older Streamlit API
        st.experimental_rerun()
        return
    except (AttributeError, Exception):
        pass

    try:
        # Fallback: use query params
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
