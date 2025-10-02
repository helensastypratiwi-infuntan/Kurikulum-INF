"""
Page header components
"""

import streamlit as st

def render_page_header(page_name: str):
    """Render page header based on page name"""
    
    headers = {
        "Dashboard": {"icon": "🏠", "title": "Dashboard OBE", "description": "Overview sistem dan statistik"},
        "CPMK Generator": {"icon": "🎯", "title": "CPMK Generator", "description": "Buat Capaian Pembelajaran Mata Kuliah berbasis OBE"},
        "Bloom Mapper": {"icon": "🧠", "title": "Bloom Mapper", "description": "Pemetaan taksonomi Bloom untuk 16 pertemuan"},
        "ACM Analysis": {"icon": "📊", "title": "ACM Analysis", "description": "Analisis alignment dengan ACM CS2023"},
        "Export": {"icon": "📤", "title": "Export Data", "description": "Export data dalam berbagai format"},
        "Settings": {"icon": "⚙️", "title": "Settings", "description": "Pengaturan aplikasi dan data"}
    }
    
    page_info = headers.get(page_name, {"icon": "🎓", "title": page_name, "description": ""})
    
    st.header(f"{page_info['icon']} {page_info['title']}")
    if page_info['description']:
        st.caption(page_info['description'])
    
    st.divider()