import streamlit as st
import pandas as pd
import plotly.express as px
from app.services.cpmk_service import CPMKService
from app.services.acm_service import ACMService

def main():
    st.set_page_config(page_title="Dashboard", page_icon="🏠", layout="wide")
    
    st.title("🏠 Dashboard OBE CPMK Builder")
    
    # Initialize services
    cpmk_service = CPMKService()
    acm_service = ACMService()
    
    # Load data
    cpmk_list = cpmk_service.get_all_cpmk()
    program_data = st.session_state.get('program_data', {})
    cpl_list = program_data.get('cpl', {}).get('cpl_list', [])
    
    # Statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total CPMK", len(cpmk_list))
    
    with col2:
        st.metric("Total CPL", len(cpl_list))
    
    with col3:
        # Calculate ACM coverage
        if cpmk_list:
            coverage_data = acm_service.calculate_coverage(cpmk_list)
            st.metric("ACM Coverage", f"{coverage_data['overall_coverage']}%")
        else:
            st.metric("ACM Coverage", "0%")
    
    with col4:
        # Bloom distribution
        if cpmk_list:
            bloom_levels = [cpmk.get('bloom_code', 'C3') for cpmk in cpmk_list]
            dominant_bloom = max(set(bloom_levels), key=bloom_levels.count) if bloom_levels else "C3"
            st.metric("Dominant Bloom", dominant_bloom)
        else:
            st.metric("Dominant Bloom", "-")
    
    st.divider()
    
    # Recent CPMK
    st.subheader("📋 CPMK Terbaru")
    
    if cpmk_list:
        recent_cpmk = cpmk_list[-5:]  # Last 5 CPMK
        for cpmk in reversed(recent_cpmk):
            with st.expander(f"{cpmk.get('id', '')} - {cpmk.get('course_kode', '')}"):
                st.write(f"**CPMK:** {cpmk.get('cpmk_text', '')}")
                st.write(f"**Level Bloom:** {cpmk.get('bloom_level', '')}")
                st.write(f"**CPL Relevan:** {', '.join(cpmk.get('cpl_relevan', []))}")
    else:
        st.info("Belum ada CPMK. Mulai dengan membuat CPMK di tab **🎯 CPMK Generator**")
    
    # Bloom Distribution Chart
    if cpmk_list:
        st.subheader("🎓 Distribusi Level Bloom")
        
        bloom_dist = {}
        for cpmk in cpmk_list:
            level = cpmk.get('bloom_code', 'C3')
            bloom_dist[level] = bloom_dist.get(level, 0) + 1
        
        if bloom_dist:
            df = pd.DataFrame({
                'Level': list(bloom_dist.keys()),
                'Count': list(bloom_dist.values())
            })
            
            fig = px.pie(df, values='Count', names='Level', title='Distribusi Level Bloom')
            st.plotly_chart(fig, use_container_width=True)
    
    # Quick Actions
    st.subheader("🚀 Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🎯 Buat CPMK Baru", use_container_width=True):
            st.switch_page("pages/CPMK_Generator.py")
    
    with col2:
        if st.button("🧠 Bloom Mapper", use_container_width=True):
            st.switch_page("pages/Bloom_Mapper.py")
    
    with col3:
        if st.button("📊 ACM Analysis", use_container_width=True):
            st.switch_page("pages/ACM_Analysis.py")

if __name__ == "__main__":
    main()