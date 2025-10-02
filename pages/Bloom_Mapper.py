import streamlit as st
import json
import plotly.graph_objects as go
from modules.bloom_progression import BloomProgressionPlanner

def load_data():
    """Load data yang diperlukan untuk Bloom Mapper"""
    try:
        with open('data/cpmk_data.json', 'r', encoding='utf-8') as f:
            cpmk_data = json.load(f)
        with open('data/courses_data.json', 'r', encoding='utf-8') as f:
            courses_data = json.load(f)
        return cpmk_data, courses_data
    except:
        return {"cpmk_list": []}, {"mata_kuliah_list": []}

def main():
    st.set_page_config(page_title="Bloom Mapper", page_icon="🧠", layout="wide")
    
    cpmk_data, courses_data = load_data()
    
    st.title("🧠 Intelligent Bloom Mapper")
    st.markdown("Generate **pemetaan otomatis** progresi Bloom untuk 16 pertemuan")
    
    if not cpmk_data['cpmk_list']:
        st.warning("""
        ⚠️ **Belum ada data CPMK!**
        
        Silakan buat CPMK terlebih dahulu di tab **🎯 CPMK Generator** sebelum menggunakan fitur ini.
        """)
        return
    
    # Pilih Mata Kuliah
    st.header("1. Pilih Mata Kuliah")
    
    # Get unique courses from CPMK data
    courses_from_cpmk = list(set([c['course_kode'] for c in cpmk_data['cpmk_list']]))
    course_options = []
    
    for course_code in courses_from_cpmk:
        course_info = next((c for c in courses_data['mata_kuliah_list'] if c['kode'] == course_code), None)
        if course_info:
            display_name = f"{course_code} - {course_info['nama']} (Semester {course_info['semester']})"
            course_options.append((course_code, display_name, course_info))
    
    if not course_options:
        st.error("Tidak ada mata kuliah dengan CPMK yang tersedia")
        return
    
    selected_course_display = st.selectbox(
        "Pilih Mata Kuliah*",
        [opt[1] for opt in course_options],
        help="Pilih mata kuliah yang akan dibuat pemetaan Bloom-nya"
    )
    
    # Get selected course data
    selected_course = None
    for course_code, display, course_info in course_options:
        if display == selected_course_display:
            selected_course = course_info
            break
    
    if not selected_course:
        st.error("Mata kuliah tidak ditemukan")
        return
    
    # Display course info
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Kode", selected_course['kode'])
        st.metric("SKS", selected_course['sks'])
    with col2:
        st.metric("Semester", selected_course['semester'])
        st.metric("Tipe", selected_course['tipe'])
    with col3:
        st.metric("Dosen", ", ".join(selected_course['dosen_pengampu']))
    
    # Get CPMK for selected course
    course_cpmk = [c for c in cpmk_data['cpmk_list'] if c['course_kode'] == selected_course['kode']]
    
    st.subheader("CPMK Mata Kuliah Ini:")
    for cpmk in course_cpmk:
        st.write(f"• {cpmk['cpmk_text']} (*{cpmk['bloom_level']}*)")
    
    # Input topik pembelajaran
    st.header("2. Rencana Topik Pembelajaran")
    
    st.info("💡 Masukkan topik untuk 16 pertemuan. Sistem akan memberikan rekomendasi level Bloom yang optimal.")
    
    topics = []
    cols = st.columns(4)
    
    for i in range(16):
        with cols[i % 4]:
            topic = st.text_input(
                f"Pertemuan {i+1}",
                value=f"Topik {i+1}",
                key=f"topic_{i}",
                help=f"Masukkan topik untuk pertemuan {i+1}"
            )
            topics.append(topic)
    
    # Generate recommendations
    st.header("3. Generate Rekomendasi Bloom")
    
    if st.button("🎯 Generate Bloom Mapping", type="primary", use_container_width=True):
        with st.spinner("Menganalisis dan menghasilkan pemetaan Bloom yang optimal..."):
            # Determine course type based on semester
            if selected_course['semester'] <= 2:
                course_type = "introductory"
            elif selected_course['semester'] <= 4:
                course_type = "intermediate"
            elif selected_course['semester'] <= 6:
                course_type = "advanced"
            else:
                course_type = "capstone"
            
            # Get dominant bloom level from CPMK
            bloom_levels = [c['bloom_code'] for c in course_cpmk]
            dominant_bloom = max(set(bloom_levels), key=bloom_levels.count)
            
            # Generate progression
            planner = BloomProgressionPlanner()
            progression = planner.generate_progression(
                dominant_bloom,
                course_cpmk[0].get('acm_ka', ['AL']),
                selected_course['semester']
            )
            
            # Display results
            display_bloom_results(progression, topics, selected_course)

def display_bloom_results(progression, topics, course):
    """Display Bloom progression results"""
    
    st.header("📊 Hasil Pemetaan Bloom")
    
    # Visual Timeline
    st.subheader("📅 Timeline Progresi Bloom")
    plot_bloom_timeline(progression)
    
    # Detailed Weekly Plan
    st.subheader("🧩 Rencana Pembelajaran per Pertemuan")
    
    for i, (week, topic) in enumerate(zip(progression, topics)):
        with st.expander(f"Pertemuan {i+1}: {topic} | Level: {week['bloom_level']}", expanded=i<3):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write("**🎯 Fokus Pembelajaran**")
                st.info(week['focus'])
                
                st.write("**📝 Kata Kerja Rekomendasi**")
                for verb in week['recommended_verbs']:
                    st.write(f"• {verb}")
            
            with col2:
                st.write("**🛠️ Aktivitas Pembelajaran**")
                for activity in week['learning_activities']:
                    st.write(f"• {activity}")
                
                # Example learning outcome based on topic and bloom level
                st.write("**💡 Contoh Outcome**")
                example_outcome = generate_example_outcome(topic, week['bloom_level'])
                st.caption(example_outcome)
            
            with col3:
                st.write("**📋 Metode Assessment**")
                for assessment in week['assessment_methods']:
                    st.write(f"• {assessment}")
                
                st.write("**⏱️ Estimasi Waktu**")
                if week['bloom_level'] in ['C1', 'C2']:
                    st.caption("Theory: 60% | Practice: 40%")
                elif week['bloom_level'] in ['C3', 'C4']:
                    st.caption("Theory: 40% | Practice: 60%")
                else:
                    st.caption("Theory: 20% | Practice: 80%")
    
    # Assessment Summary
    st.header("📈 Ringkasan Assessment")
    
    assessment_summary = {}
    for week in progression:
        for assessment in week['assessment_methods']:
            assessment_summary[assessment] = assessment_summary.get(assessment, 0) + 1
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Distribusi Assessment:**")
        for assessment, count in assessment_summary.items():
            st.write(f"• {assessment}: {count} pertemuan")
    
    with col2:
        st.write("**Rekomendasi Bobot Nilai:**")
        st.write("• Formative Assessment: 40%")
        st.write("• Summative Assessment: 40%")
        st.write("• Project/Capstone: 20%")
    
    # Export Options
    st.header("📤 Export Results")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💾 Simpan ke Session", use_container_width=True):
            st.session_state.bloom_progression = progression
            st.success("Pemetaan disimpan di session!")
    
    with col2:
        # Simple text export
        export_text = generate_text_export(progression, topics, course)
        st.download_button(
            label="📄 Export ke Text",
            data=export_text,
            file_name=f"bloom_mapping_{course['kode']}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col3:
        st.button("🖨️ Generate RPS Lengkap", use_container_width=True, disabled=True)

def plot_bloom_timeline(progression):
    """Plot Bloom progression timeline"""
    
    meetings = [f"{i+1}" for i in range(len(progression))]
    bloom_levels = [week['bloom_level'] for week in progression]
    
    # Color mapping for Bloom levels
    bloom_colors = {
        'C1': '#FF6B6B', 'C2': '#4ECDC4', 'C3': '#45B7D1', 
        'C4': '#96CEB4', 'C5': '#FFEAA7', 'C6': '#DDA0DD',
        'Review': '#FFA07A', 'Project': '#20B2AA', 'Evaluation': '#778899',
        'Synthesis': '#9370DB', 'Research': '#FFD700', 'Innovation': '#32CD32',
        'Dissemination': '#FF69B4', 'Final': '#8B4513'
    }
    
    fig = go.Figure()
    
    for i, (meeting, level) in enumerate(zip(meetings, bloom_levels)):
        fig.add_trace(go.Scatter(
            x=[meeting], y=[1],
            mode='markers+text',
            marker=dict(
                size=25, 
                color=bloom_colors.get(level, 'gray'),
                line=dict(width=2, color='white')
            ),
            text=level,
            textposition="middle center",
            textfont=dict(color='white', size=10, weight='bold'),
            name=f"Pertemuan {meeting}",
            hovertemplate=f"<b>Pertemuan {meeting}</b><br>Level: {level}<br>Fokus: {progression[i]['focus']}<extra></extra>"
        ))
    
    fig.update_layout(
        title="Progresi Taksonomi Bloom dalam Semester",
        xaxis_title="Pertemuan",
        yaxis=dict(showticklabels=False, showgrid=False),
        showlegend=False,
        height=400,
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    st.plotly_chart(fig, use_container_width=True)

def generate_example_outcome(topic, bloom_level):
    """Generate example learning outcome based on topic and bloom level"""
    
    examples = {
        'C1': f"Mengidentifikasi komponen-komponen utama dalam {topic}",
        'C2': f"Menjelaskan konsep dasar dan prinsip-prinsip {topic}",
        'C3': f"Menerapkan teknik {topic} dalam menyelesaikan masalah sederhana",
        'C4': f"Menganalisis hubungan antara berbagai aspek dalam {topic}",
        'C5': f"Menilai efektivitas pendekatan yang berbeda dalam {topic}",
        'C6': f"Merancang solusi inovatif menggunakan prinsip {topic}"
    }
    
    return examples.get(bloom_level, f"Mahasiswa mampu memahami {topic}")

def generate_text_export(progression, topics, course):
    """Generate text export of Bloom mapping"""
    
    export_text = f"""BLOOM MAPPING - {course['kode']} {course['nama']}
Semester: {course['semester']} | SKS: {course['sks']}
Generated on: {st.session_state.get('generation_time', 'Unknown')}

RENCANA PEMBELAJARAN PER PERTEMUAN:
"""
    
    for i, (week, topic) in enumerate(zip(progression, topics)):
        export_text += f"""
PERTEMUAN {i+1}
---------------
Topik: {topic}
Level Bloom: {week['bloom_level']}
Fokus: {week['focus']}

Kata Kerja: {', '.join(week['recommended_verbs'])}
Aktivitas: {', '.join(week['learning_activities'])}
Assessment: {', '.join(week['assessment_methods'])}

"""
    
    return export_text

if __name__ == "__main__":
    main()