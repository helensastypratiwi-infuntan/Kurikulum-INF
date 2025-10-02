import streamlit as st
import sys
import os

# Import utilities
from app.utils.data_loader import load_master_data, load_program_data
from app.utils.constants import APP_CONFIG
from app.components.sidebar import render_sidebar
from app.components.headers import render_page_header

def setup_page_config():
    """Setup Streamlit page configuration"""
    st.set_page_config(
        page_title=APP_CONFIG["APP_NAME"],
        page_icon=APP_CONFIG["APP_ICON"],
        layout=APP_CONFIG["LAYOUT"],
        initial_sidebar_state=APP_CONFIG["SIDEBAR_STATE"]
    )

def setup_custom_css():
    """Load custom CSS styles"""
    st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .custom-card {
        background: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'initialized' not in st.session_state:
        st.session_state.initialized = True
        st.session_state.cpmk_data = []
        st.session_state.current_course = None
        st.session_state.user_preferences = {}
        
    # Load data into session state if not already loaded
    if 'master_data' not in st.session_state:
        st.session_state.master_data = load_master_data()
    
    if 'program_data' not in st.session_state:
        st.session_state.program_data = load_program_data()

def main():
    """Main application entry point"""
    
    # Setup application
    setup_page_config()
    setup_custom_css()
    initialize_session_state()
    
    # Render sidebar navigation
    current_page = render_sidebar()
    
    # Render page header
    render_page_header(current_page)
    
    # Load and display the selected page
    try:
        if current_page == "Dashboard":
            from pages import Dashboard as page
        elif current_page == "CPMK Generator":
            from pages import CPMK_Generator as page
        elif current_page == "Bloom Mapper":
            from pages import Bloom_Mapper as page
        elif current_page == "ACM Analysis":
            from pages import ACM_Analysis as page
        elif current_page == "Export":
            from pages import Export as page
        elif current_page == "Settings":
            from pages import Settings as page
        else:
            from pages import Dashboard as page
        
        page.main()
        
    except Exception as e:
        st.error(f"Error loading page: {str(e)}")
        st.info("Please make sure all page files exist in the pages directory.")

if __name__ == "__main__":
    main()