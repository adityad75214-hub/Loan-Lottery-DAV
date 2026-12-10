"""Optional local Streamlit viewer for the self-contained dashboard."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Loan Lottery", layout="wide")
page = Path(__file__).with_name("interactive_dashboard.html")
components.html(page.read_text(encoding="utf-8"), height=1400, scrolling=True)
