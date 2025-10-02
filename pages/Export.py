import streamlit as st
import json
import pandas as pd
from datetime import datetime
from app.services.cpmk_service import CPMKService

def main():
    st.set_page_config(page_title="Export", page_icon="📤", layout="wide")
    
    st.title("📤 Export Data")
    
    # Initialize service
    cpmk_service = CPMKService()
    
    # Load data
    cpmk_list = cpmk_service.get_all_cpmk()
    
    if not cpmk_list:
        st.warning("""
        ⚠️ **Belum ada data untuk di-export!**
        
        Silakan buat CPMK terlebih dahulu di tab **🎯 CPMK Generator**.
        """)
        return
    
    # Export Options
    st.header("🚀 Pilihan Export")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📊 Data Mentah")
        st.write("Export data dalam format mentah untuk analisis lanjutan")
        
        if st.button("📄 JSON Format", use_container_width=True):
            export_json_data(cpmk_list)
        
        if st.button("📊 CSV Format", use_container_width=True):
            export_csv_data(cpmk_list)
    
    with col2:
        st.subheader("📋 Dokumen Kurikulum")
        st.write("Generate dokumen kurikulum siap pakai")
        
        if st.button("📝 RPS Template", use_container_width=True):
            export_rps_template(cpmk_list)
        
        if st.button("🎯 CPMK Matrix", use_container_width=True):
            export_cpmk_matrix(cpmk_list)
    
    with col3:
        st.subheader("📈 Laporan Analisis")
        st.write("Laporan analisis dan rekomendasi")
        
        if st.button("🔍 ACM Analysis Report", use_container_width=True):
            export_acm_report(cpmk_list)
    
    # Data Preview
    st.header("👁️ Preview Data")
    
    if cpmk_list:
        cpmk_df = pd.DataFrame(cpmk_list)
        display_columns = ['id', 'course_kode', 'cpmk_text', 'bloom_level', 'cpl_relevan', 'acm_ka']
        available_columns = [col for col in display_columns if col in cpmk_df.columns]
        st.dataframe(cpmk_df[available_columns], use_container_width=True)
    else:
        st.info("Belum ada data CPMK")

def export_json_data(cpmk_list):
    """Export all data as JSON"""
    
    export_data = {
        "export_info": {
            "timestamp": datetime.now().isoformat(),
            "version": "1.0",
            "type": "full_export"
        },
        "cpmk_data": cpmk_list
    }
    
    json_str = json.dumps(export_data, indent=2, ensure_ascii=False)
    
    st.download_button(
        label="⬇️ Download JSON Export",
        data=json_str,
        file_name=f"obe_curriculum_export_{datetime.now().strftime('%Y%m%d')}.json",
        mime="application/json",
        use_container_width=True
    )

def export_csv_data(cpmk_list):
    """Export CPMK data as CSV"""
    
    # Flatten CPMK data for CSV
    flattened_data = []
    for cpmk in cpmk_list:
        flattened = {
            'ID': cpmk.get('id', ''),
            'Kode_MK': cpmk.get('course_kode', ''),
            'Nama_MK': cpmk.get('course_nama', ''),
            'CPMK_Text': cpmk.get('cpmk_text', ''),
            'Bloom_Level': cpmk.get('bloom_level', ''),
            'Bloom_Code': cpmk.get('bloom_code', ''),
            'Kata_Kerja': cpmk.get('verb', ''),
            'Objek': cpmk.get('object', ''),
            'Kriteria': cpmk.get('criteria', ''),
            'CPL_Relevan': ', '.join(cpmk.get('cpl_relevan', [])),
            'ACM_KA': ', '.join(cpmk.get('acm_ka', [])),
            'Semester': cpmk.get('semester', ''),
            'SKS': cpmk.get('sks', ''),
            'Created_At': cpmk.get('created_at', ''),
            'Status': cpmk.get('status', 'draft')
        }
        flattened_data.append(flattened)
    
    df = pd.DataFrame(flattened_data)
    csv_data = df.to_csv(index=False)
    
    st.download_button(
        label="⬇️ Download CSV Export",
        data=csv_data,
        file_name=f"cpmk_data_export_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )

def export_rps_template(cpmk_list):
    """Export RPS template based on CPMK data"""
    
    # Group CPMK by course
    courses_with_cpmk = {}
    for cpmk in cpmk_list:
        course_code = cpmk.get('course_kode')
        if course_code not in courses_with_cpmk:
            courses_with_cpmk[course_code] = []
        courses_with_cpmk[course_code].append(cpmk)
    
    # Let user select course
    course_options = list(courses_with_cpmk.keys())
    if not course_options:
        st.error("Tidak ada mata kuliah dengan CPMK")
        return
        
    selected_course = st.selectbox("Pilih Mata Kuliah untuk RPS", course_options)
    
    if selected_course:
        course_cpmk = courses_with_cpmk[selected_course]
        
        # Load course details
        try:
            with open('data/courses/courses_data.json', 'r', encoding='utf-8') as f:
                courses_data = json.load(f)
                course_info = next((c for c in courses_data['mata_kuliah_list'] if c['kode'] == selected_course), None)
        except:
            course_info = None
        
        rps_content = generate_rps_content(course_info, course_cpmk, selected_course)
        
        st.download_button(
            label=f"⬇️ Download RPS {selected_course}",
            data=rps_content,
            file_name=f"RPS_{selected_course}_{datetime.now().strftime('%Y%m%d')}.md",
            mime="text/markdown",
            use_container_width=True
        )

def generate_rps_content(course_info, course_cpmk, course_code):
    """Generate RPS content in markdown format"""
    
    if course_info:
        course_name = course_info.get('nama', course_code)
        semester = course_info.get('semester', '')
        sks = course_info.get('sks', '')
        course_type = course_info.get('tipe', '')
        lecturers = ', '.join(course_info.get('dosen_pengampu', []))
    else:
        course_name = course_code
        semester = ""
        sks = ""
        course_type = ""
        lecturers = ""
    
    # Build RPS content dengan newline yang benar
    rps_lines = []
    
    rps_lines.append("# RENCANA PEMBELAJARAN SEMESTER (RPS)")
    rps_lines.append("")
    rps_lines.append("## IDENTITAS MATA KULIAH")
    rps_lines.append("")
    rps_lines.append("**Program Studi:** Teknik Informatika")
    rps_lines.append(f"**Nama Mata Kuliah:** {course_name}")
    rps_lines.append(f"**Kode Mata Kuliah:** {course_code}")
    rps_lines.append(f"**Semester:** {semester}")
    rps_lines.append(f"**SKS:** {sks}")
    rps_lines.append(f"**Jenis Mata Kuliah:** {course_type}")
    rps_lines.append(f"**Dosen Pengampu:** {lecturers}")
    rps_lines.append("")
    rps_lines.append("## CAPAIAN PEMBELAJARAN MATA KULIAH (CPMK)")
    rps_lines.append("")
    
    for i, cpmk in enumerate(course_cpmk, 1):
        rps_lines.append(f"{i}. {cpmk.get('cpmk_text', '')} (*{cpmk.get('bloom_level', '')}*)")
    
    rps_lines.append("")
    rps_lines.append("## PUSTAKA")
    rps_lines.append("")
    rps_lines.append("### Pustaka Utama")
    rps_lines.append("1. [Silakan tambahkan referensi utama]")
    rps_lines.append("")
    rps_lines.append("### Pustaka Pendukung")
    rps_lines.append("1. [Silakan tambahkan referensi pendukung]")
    rps_lines.append("")
    rps_lines.append("## METODE PEMBELAJARAN")
    rps_lines.append("")
    rps_lines.append("- Ceramah interaktif")
    rps_lines.append("- Diskusi kelompok")
    rps_lines.append("- Studi kasus")
    rps_lines.append("- Project-based learning")
    rps_lines.append("- E-learning")
    rps_lines.append("")
    rps_lines.append("## ASSESSMENT DAN EVALUASI")
    rps_lines.append("")
    rps_lines.append("### Bobot Penilaian")
    rps_lines.append("- Tugas dan Quiz: 30%")
    rps_lines.append("- Project: 30%")
    rps_lines.append("- Ujian Tengah Semester: 20%")
    rps_lines.append("- Ujian Akhir Semester: 20%")
    rps_lines.append("")
    rps_lines.append("### Kriteria Penilaian")
    rps_lines.append("- Ketepatan dan kebenaran konsep")
    rps_lines.append("- Kemampuan analisis dan pemecahan masalah")
    rps_lines.append("- Kreativitas dan inovasi")
    rps_lines.append("- Kerjasama dan partisipasi")
    rps_lines.append("")
    rps_lines.append("## RENCANA PEMBELAJARAN")
    rps_lines.append("")
    rps_lines.append("*Detail rencana pembelajaran akan diisi berdasarkan pemetaan Bloom dari sistem*")
    rps_lines.append("")
    rps_lines.append("---")
    rps_lines.append("*Dokumen ini digenerate secara otomatis oleh OBE CPMK Builder*")
    rps_lines.append(f"*Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
    
    return "\n".join(rps_lines)

def export_cpmk_matrix(cpmk_list):
    """Export CPMK-CPL alignment matrix"""
    
    # Load CPL data
    try:
        with open('data/program/cpl_data.json', 'r', encoding='utf-8') as f:
            cpl_data = json.load(f)
            cpl_list = cpl_data.get('cpl_list', [])
    except:
        st.error("Tidak dapat memuat data CPL")
        return
    
    # Create alignment matrix
    cpl_codes = [cpl['kode'] for cpl in cpl_list]
    courses = list(set([cpmk.get('course_kode') for cpmk in cpmk_list]))
    
    matrix_data = []
    for course in courses:
        course_cpmk = [c for c in cpmk_list if c.get('course_kode') == course]
        for cpmk in course_cpmk:
            for cpl in cpmk.get('cpl_relevan', []):
                matrix_data.append({
                    'Mata_Kuliah': course,
                    'CPMK': cpmk.get('id', ''),
                    'CPL': cpl,
                    'Bloom_Level': cpmk.get('bloom_code', '')
                })
    
    if matrix_data:
        matrix_df = pd.DataFrame(matrix_data)
        
        # Export as CSV
        csv_data = matrix_df.to_csv(index=False)
        
        st.download_button(
            label="⬇️ Download CPMK-CPL Matrix",
            data=csv_data,
            file_name=f"cpmk_cpl_matrix_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )

def export_acm_report(cpmk_list):
    """Export ACM analysis report"""
    
    from app.services.acm_service import ACMService
    
    acm_service = ACMService()
    coverage_data = acm_service.calculate_coverage(cpmk_list)
    
    # Build report dengan newline yang benar
    report_lines = []
    
    report_lines.append("# ACM CS2023 ALIGNMENT REPORT")
    report_lines.append("")
    report_lines.append("## Summary")
    report_lines.append(f"- Overall Coverage: {coverage_data['overall_coverage']}%")
    report_lines.append(f"- Analysis Date: {datetime.now().strftime('%Y-%m-%d')}")
    report_lines.append("")
    report_lines.append("## Knowledge Area Coverage")
    report_lines.append("")
    
    for ka, coverage in coverage_data['ka_coverage'].items():
        status = "✅ STRONG" if coverage >= 70 else "⚠️ NEEDS IMPROVEMENT" if coverage > 0 else "❌ MISSING"
        report_lines.append(f"- **{ka}**: {coverage}% {status}")
    
    report_lines.append("")
    report_lines.append("## Recommendations")
    report_lines.append("")
    
    recommendations = acm_service.get_recommendations(coverage_data)
    for i, rec in enumerate(recommendations, 1):
        report_lines.append(f"{i}. {rec}")
    
    report_lines.append("")
    report_lines.append("---")
    report_lines.append("*Generated by OBE CPMK Builder*")
    
    # Join dengan newline yang benar
    report = "\n".join(report_lines)
    
    st.download_button(
        label="⬇️ Download ACM Report",
        data=report,
        file_name=f"acm_alignment_report_{datetime.now().strftime('%Y%m%d')}.md",
        mime="text/markdown",
        use_container_width=True
    )

if __name__ == "__main__":
    main()