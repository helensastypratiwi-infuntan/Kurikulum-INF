import streamlit as st
import plotly.express as px
import pandas as pd
import json
import os
from app.services.cpmk_service import CPMKService
from app.services.acm_service import ACMService

def main():
    st.set_page_config(page_title="ACM Analysis", page_icon="📊", layout="wide")
    
    st.title("📊 ACM CS2023 Analysis")
    
    # Initialize services
    cpmk_service = CPMKService()
    acm_service = ACMService()
    
    # Load data
    cpmk_list = cpmk_service.get_all_cpmk()
    
    if not cpmk_list:
        st.warning("""
        ⚠️ **Belum ada data CPMK!**
        
        Silakan buat CPMK terlebih dahulu di tab **🎯 CPMK Generator** sebelum menggunakan fitur analisis ini.
        """)
        return
    
    # Overall Program Analysis
    st.header("🔍 Analisis Program Studi")
    
    coverage_data = acm_service.calculate_coverage(cpmk_list)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Overall Coverage", 
            f"{coverage_data['overall_coverage']}%",
            delta=f"{coverage_data['overall_coverage'] - 70:.1f}% vs target 70%"
        )
    
    with col2:
        covered_areas = len([c for c in coverage_data['ka_coverage'].values() if c > 0])
        total_areas = len(coverage_data['ka_coverage'])
        st.metric("Covered Areas", f"{covered_areas}/{total_areas}")
    
    with col3:
        strong_coverage = len([c for c in coverage_data['ka_coverage'].values() if c >= 70])
        st.metric("Strong Coverage", f"{strong_coverage} areas")
    
    with col4:
        missing_areas = len(coverage_data['missing_areas'])
        st.metric("Missing Areas", missing_areas, delta_color="inverse")
    
    # Knowledge Area Coverage Visualization
    st.header("📈 Knowledge Area Coverage")
    
    # Create coverage dataframe for visualization
    coverage_df = pd.DataFrame([
        {"Knowledge Area": ka, "Coverage": coverage, "Status": "Strong" if coverage >= 70 else "Weak"}
        for ka, coverage in coverage_data['ka_coverage'].items()
    ])
    
    fig = px.bar(
        coverage_df,
        x='Knowledge Area',
        y='Coverage',
        color='Status',
        color_discrete_map={'Strong': '#2E8B57', 'Weak': '#FF6B6B'},
        title="Coverage ACM CS2023 Knowledge Areas",
        text='Coverage'
    )
    
    fig.update_layout(
        yaxis_range=[0, 100],
        showlegend=True
    )
    
    fig.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Target 70%")
    
    st.plotly_chart(fig, width='stretch')
    
    # Detailed Coverage Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✅ Area dengan Coverage Kuat (≥70%)")
        strong_areas = {ka: cov for ka, cov in coverage_data['ka_coverage'].items() if cov >= 70}
        
        if strong_areas:
            for ka, coverage in strong_areas.items():
                st.write(f"**{ka}**: {coverage}%")
                st.progress(coverage/100)
        else:
            st.info("Belum ada area dengan coverage kuat")
    
    with col2:
        st.subheader("⚠️ Area yang Perlu Ditingkatkan (<70%)")
        weak_areas = {ka: cov for ka, cov in coverage_data['ka_coverage'].items() if cov < 70 and cov > 0}
        
        if weak_areas:
            for ka, coverage in weak_areas.items():
                st.write(f"**{ka}**: {coverage}%")
                st.progress(coverage/100)
        else:
            st.info("Semua area sudah memiliki coverage yang memadai")
    
    # Missing Areas
    if coverage_data['missing_areas']:
        st.subheader("❌ Area yang Belum Tercover")
        st.warning("Knowledge Area berikut belum tercakup dalam kurikulum:")
        
        for ka in coverage_data['missing_areas']:
            st.write(f"• **{ka}**: {acm_service.knowledge_areas.get(ka, 'Unknown')}")
    
    # Course-wise Analysis - BAGIAN YANG DIPERBAIKI
    st.header("🎯 Analisis per Mata Kuliah")
    
    # Load courses data dengan handling yang lebih robust
    courses_data = load_courses_data()
    
    # Get course list dengan handling berbagai format data
    course_list = get_course_list(courses_data)
    
    if not course_list:
        st.warning("""
        ⚠️ **Tidak ada data mata kuliah yang dapat dianalisis!**
        
        Sistem akan menggunakan data dari CPMK yang ada.
        """)
        # Generate course list dari CPMK data
        course_list = generate_courses_from_cpmk(cpmk_list)
    
    # Create course analysis dataframe
    course_analysis = []
    
    for course in course_list:
        course_cpmk = [c for c in cpmk_list if c['course_kode'] == course['kode']]
        
        if course_cpmk:
            course_coverage = acm_service.calculate_coverage(course_cpmk)
            
            course_analysis.append({
                'Kode': course['kode'],
                'Mata Kuliah': course['nama'],
                'Semester': course.get('semester', 1),
                'SKS': course.get('sks', 3),
                'Jumlah CPMK': len(course_cpmk),
                'Coverage': course_coverage['overall_coverage'],
                'Covered Areas': len(course_coverage['covered_areas']),
                'ACM Areas': ', '.join(list(set([ka for c in course_cpmk for ka in c.get('acm_ka', [])])))
            })
    
    if course_analysis:
        course_df = pd.DataFrame(course_analysis)
        
        # Display course analysis table
        st.dataframe(
            course_df.sort_values('Semester'),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Tidak ada data CPMK yang terkait dengan mata kuliah yang terdaftar.")
    
    # Bloom Distribution Analysis
    st.header("🎓 Distribusi Level Bloom")
    
    bloom_dist = {}
    for cpmk in cpmk_list:
        level = cpmk.get('bloom_code', 'C3')
        bloom_dist[level] = bloom_dist.get(level, 0) + 1
    
    if bloom_dist:
        col1, col2 = st.columns(2)
        
        with col1:
            # Bloom distribution pie chart
            bloom_df = pd.DataFrame([
                {'Level': level, 'Count': count}
                for level, count in bloom_dist.items()
            ])
            
            fig2 = px.pie(
                bloom_df,
                values='Count',
                names='Level',
                title='Distribusi Level Taksonomi Bloom'
            )
            
            st.plotly_chart(fig2, use_container_width=True)
    
    # Recommendations
    st.header("💡 Rekomendasi Perbaikan")
    
    recommendations = acm_service.get_recommendations(coverage_data)
    
    if recommendations:
        st.success("**Rekomendasi untuk meningkatkan alignment dengan ACM CS2023:**")
        
        for i, rec in enumerate(recommendations, 1):
            st.write(f"{i}. {rec}")
    else:
        st.info("✅ Kurikulum sudah memiliki alignment yang baik dengan ACM CS2023!")
    
    # Export Analysis Report
    st.header("📤 Export Analysis Report")
    
    if st.button("📄 Generate ACM Analysis Report", width='stretch'):
        report = generate_acm_report(coverage_data, course_analysis)
        
        st.download_button(
            label="⬇️ Download ACM Analysis Report",
            data=report,
            file_name="acm_cs2023_analysis_report.md",
            mime="text/markdown",
            use_container_width=True
        )

def load_courses_data():
    """Load courses data dengan multiple fallback options"""
    courses_data = None
    
    # Option 1: Coba dari session state
    courses_data = st.session_state.get('courses_data')
    if courses_data:
        st.success("✅ Data mata kuliah dimuat dari session state")
        return courses_data
    
    # Option 2: Coba load dari file
    possible_paths = [
        'data/courses/courses_data.json',
        './data/courses/courses_data.json',
        'courses_data.json',
        '../data/courses/courses_data.json'
    ]
    
    for path in possible_paths:
        try:
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    courses_data = json.load(f)
                st.success(f"✅ Data mata kuliah dimuat dari: {path}")
                return courses_data
        except Exception as e:
            continue
    
    # Option 3: Return None jika tidak ditemukan
    st.error("❌ Tidak dapat memuat data mata kuliah dari file")
    return None

def get_course_list(courses_data):
    """Extract course list dari berbagai format data"""
    if courses_data is None:
        return []
    
    # Cek berbagai kemungkinan format data
    if isinstance(courses_data, dict):
        if 'mata_kuliah_list' in courses_data:
            return courses_data['mata_kuliah_list']
        elif 'courses' in courses_data:
            return courses_data['courses']
        elif 'mata_kuliah' in courses_data:
            return courses_data['mata_kuliah']
        # Jika courses_data本身就是 list of courses
        elif all(isinstance(item, dict) and 'kode' in item for item in courses_data.values()):
            return list(courses_data.values())
    
    # Jika courses_data adalah list langsung
    elif isinstance(courses_data, list):
        if all(isinstance(item, dict) and 'kode' in item for item in courses_data):
            return courses_data
    
    return []

def generate_courses_from_cpmk(cpmk_list):
    """Generate course list dari data CPMK yang ada"""
    unique_courses = {}
    for cpmk in cpmk_list:
        course_code = cpmk.get('course_kode')
        if course_code and course_code not in unique_courses:
            unique_courses[course_code] = {
                'kode': course_code,
                'nama': f"Mata Kuliah {course_code}",
                'sks': 3,
                'semester': 1,
                'tipe': 'Teori',
                'deskripsi': 'Auto-generated from CPMK data'
            }
    
    return list(unique_courses.values())

def generate_acm_report(coverage_data, course_analysis):
    """Generate ACM analysis report in markdown format"""
    
    report = f"""# ACM CS2023 CURRICULUM ANALYSIS REPORT

## Executive Summary
- **Overall Coverage**: {coverage_data['overall_coverage']}%
- **Covered Knowledge Areas**: {len(coverage_data['covered_areas'])}/{len(coverage_data['ka_coverage'])}
- **Missing Areas**: {len(coverage_data['missing_areas'])}

## Knowledge Area Coverage Details

### Strong Coverage (≥70%)
"""
    
    strong_areas = {ka: cov for ka, cov in coverage_data['ka_coverage'].items() if cov >= 70}
    for ka, coverage in strong_areas.items():
        report += f"- **{ka}**: {coverage}%\\n"
    
    report += "\\n### Areas Needing Improvement (<70%)\\n"
    weak_areas = {ka: cov for ka, cov in coverage_data['ka_coverage'].items() if cov < 70 and cov > 0}
    for ka, coverage in weak_areas.items():
        report += f"- **{ka}**: {coverage}%\\n"
    
    if coverage_data['missing_areas']:
        report += "\\n### Missing Knowledge Areas\\n"
        for ka in coverage_data['missing_areas']:
            report += f"- {ka}\\n"
    
    report += "\\n## Course-wise Analysis\\n"
    report += "| Course | Semester | SKS | Coverage | Covered Areas |\\n"
    report += "|--------|----------|-----|----------|---------------|\\n"
    
    for course in course_analysis:
        report += f"| {course['Kode']} | {course['Semester']} | {course['SKS']} | {course['Coverage']}% | {course['Covered Areas']} |\\n"
    
    report += "\\n## Recommendations\\n"
    recommendations = []
    for ka, coverage in coverage_data['ka_coverage'].items():
        if coverage < 70:
            recommendations.append(f"Increase coverage for {ka} (current: {coverage}%)")
    
    for i, rec in enumerate(recommendations, 1):
        report += f"{i}. {rec}\\n"
    
    report += f"\\n---\\n*Generated on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}*\\n"
    
    return report

if __name__ == "__main__":
    main()