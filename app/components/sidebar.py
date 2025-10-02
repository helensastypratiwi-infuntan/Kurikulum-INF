"""
Sidebar navigation component
"""

import streamlit as st

def render_sidebar():
    """Render the application sidebar"""
    
    with st.sidebar:
        # App header
        st.title("🎓 OBE CPMK Builder")
        st.caption("Version 1.0.0")
        
        st.divider()
        
        # Navigation
        st.subheader("Navigasi")
        
        page_options = [
            "Dashboard",
            "CPMK Generator", 
            "Bloom Mapper",
            "ACM Analysis",
            "Export",
            "Settings"
        ]
        
        selected_page = st.radio(
            "Pilih Modul:",
            page_options,
            label_visibility="collapsed"
        )
        
        st.divider()
        
        # Quick stats
        st.subheader("Quick Stats")
        
        # Try to load data for stats
        try:
            from app.services.cpmk_service import CPMKService
            cpmk_service = CPMKService()
            cpmk_list = cpmk_service.get_all_cpmk()
            cpmk_count = len(cpmk_list)
        except:
            cpmk_count = 0
        
        try:
            import json
            with open('data/program/cpl_data.json', 'r') as f:
                cpl_data = json.load(f)
                cpl_count = len(cpl_data.get('cpl_list', []))
        except:
            cpl_count = 0
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("CPMK", cpmk_count)
        with col2:
            st.metric("CPL", cpl_count)
        
        st.divider()
        
        # User info
        st.caption("© 2025 OBE CPMK Builder")
        st.caption("Tim Kurikulum Informatika Untan")
    
    return selected_page.replace("🏠 ", "").replace("🎯 ", "").replace("🧠 ", "").replace("📊 ", "").replace("📤 ", "").replace("⚙️ ", "")