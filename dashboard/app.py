"""Optional local Streamlit viewer for the self-contained dashboard."""
import streamlit as st
import streamlit.components.v1 as components
from restore_dashboard import dashboard_bytes

st.set_page_config(page_title="Loan Lottery", layout="wide")
components.html(dashboard_bytes().decode("utf-8"), height=1400, scrolling=True)
