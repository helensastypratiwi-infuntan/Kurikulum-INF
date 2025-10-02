# app.py
import streamlit as st
import pandas as pd
import json

# Konfigurasi halaman
st.set_page_config(
    page_title="OBE CPMK Builder",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Data master sederhana untuk mulai
BLOOM_VERBS = {
    "C1 (Remembering)": ["menyebutkan", "mendefinisikan", "mengidentifikasi", "mendaftar", "menunjukkan"],
    "C2 (Understanding)": ["menjelaskan", "menginterpretasikan", "membedakan", "meringkas", "memberi contoh"],
    "C3 (Applying)": ["menerapkan", "menggunakan", "mendemonstrasikan", "mengoperasikan", "menghitung"],
    "C4 (Analyzing)": ["menganalisis", "membandingkan", "mengkategorikan", "mengorganisir", "menguji"],
    "C5 (Evaluating)": ["mengevaluasi", "menilai", "mengkritik", "mempertahankan", "menjustifikasi"],
    "C6 (Creating)": ["merancang", "menciptakan", "mengembangkan", "merumuskan", "merencanakan"]
}

ACM_KNOWLEDGE_AREAS = {
    "AL": "Algorithms and Complexity",
    "AR": "Architecture and Organization", 
    "HC": "Human-Computer Interaction",
    "OS": "Operating Systems",
    "PL": "Programming Languages",
    "SE": "Software Engineering",
    "CN": "Computer Networks",
    "DS": "Discrete Structures"
}

def main():
    st.title("🎓 OBE CPMK Builder dengan ACM CS2023")
    st.markdown("Sistem pintar untuk menyusun CPMK berbasis OBE dan ACM CS2023")
    
    # Sidebar navigation
    st.sidebar.title("Navigasi")
    menu = st.sidebar.radio(
        "Pilih Modul:",
        ["Dashboard", "CPMK Generator", "Bloom Mapper", "ACM Analysis", "Export"]
    )
    
    if menu == "Dashboard":
        show_dashboard()
    elif menu == "CPMK Generator":
        show_cpmk_generator()
    elif menu == "Bloom Mapper":
        show_bloom_mapper()
    elif menu == "ACM Analysis":
        show_acm_analysis()
    elif menu == "Export":
        show_export()

def show_dashboard():
    st.header("🏠 Dashboard OBE")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Mata Kuliah Terdaftar", "5")
        st.metric("CPMK Tersusun", "23")
    
    with col2:
        st.metric("Rata-rata Alignment Score", "85%")
        st.metric("ACM Coverage", "78%")
    
    with col3:
        st.metric("Bloom Distribution", "C3-C4")
        st.metric("Assessment Variety", "High")
    
    st.info("Selamat datang! Pilih modul di sidebar untuk mulai menyusun CPMK.")

def show_cpmk_generator():
    st.header("🎯 CPMK Generator")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        course_name = st.text_input("Nama Mata Kuliah")
        course_code = st.text_input("Kode Mata Kuliah")
        semester = st.number_input("Semester", 1, 8, 3)
        sks = st.number_input("SKS", 1, 6, 3)
    
    with col2:
        st.subheader("Level Taksonomi Bloom")
        bloom_level = st.selectbox("Pilih Level:", list(BLOOM_VERBS.keys()))
        
        st.write("**Kata Kerja:**")
        for verb in BLOOM_VERBS[bloom_level]:
            st.write(f"• {verb}")
    
    # CPMK Formulation
    st.subheader("Formulasi CPMK")
    
    col1, col2, col3 = st.columns([3, 2, 2])
    
    with col1:
        condition = st.selectbox(
            "Kondisi",
            [
                "Setelah mengikuti perkuliahan",
                "Pada akhir semester", 
                "Melalui pembelajaran ini",
                "Setelah menyelesaikan praktikum"
            ]
        )
    
    with col2:
        selected_verb = st.selectbox("Pilih Kata Kerja", BLOOM_VERBS[bloom_level])
    
    with col3:
        object_field = st.text_input("Objek/Konten", placeholder="konsep dasar pemrograman")
    
    # Live Preview
    if condition and selected_verb and object_field:
        cpmk_draft = f"{condition}, mahasiswa mampu {selected_verb} {object_field}"
        st.success(f"**Draft CPMK:** {cpmk_draft}")
        
        if st.button("💾 Simpan CPMK"):
            # Simpan ke session state
            if 'cpmk_list' not in st.session_state:
                st.session_state.cpmk_list = []
            
            st.session_state.cpmk_list.append({
                "course": course_name,
                "cpmk": cpmk_draft,
                "bloom_level": bloom_level,
                "verb": selected_verb
            })
            st.rerun()
    
    # Display saved CPMK
    if 'cpmk_list' in st.session_state and st.session_state.cpmk_list:
        st.subheader("CPMK Tersimpan")
        for i, item in enumerate(st.session_state.cpmk_list):
            st.write(f"{i+1}. **{item['course']}**: {item['cpmk']}")

def show_bloom_mapper():
    st.header("🧠 Intelligent Bloom Mapper")
    
    # Input parameters
    col1, col2 = st.columns(2)
    
    with col1:
        course_name = st.text_input("Nama Mata Kuliah", key="bloom_course")
        semester = st.number_input("Semester", 1, 8, 3, key="bloom_semester")
        cpl_target = st.selectbox("Target Level CPL", 
                                ["C1-C2", "C2-C3", "C3-C4", "C4-C5", "C5-C6"])
    
    with col2:
        course_type = st.selectbox("Tipe Mata Kuliah",
                                 ["Introductory", "Intermediate", "Advanced", "Capstone"])
        acm_ka = st.multiselect("ACM Knowledge Area",
                               list(ACM_KNOWLEDGE_AREAS.keys()),
                               default=["AL", "PL"])
    
    # Input topics for 16 meetings
    st.subheader("📚 Rencana Topik Pembelajaran (16 Pertemuan)")
    
    topics = []
    for i in range(16):
        topic = st.text_input(f"Pertemuan {i+1}", 
                            value=f"Topik {i+1}",
                            key=f"topic_{i}")
        topics.append(topic)
    
    # Generate recommendations
    if st.button("🎯 Generate Bloom Mapping"):
        generate_bloom_recommendations(course_name, semester, cpl_target, course_type, acm_ka, topics)

def generate_bloom_recommendations(course_name, semester, cpl_target, course_type, acm_ka, topics):
    """Generate intelligent bloom recommendations"""
    
    st.subheader("📅 Rekomendasi Pemetaan Bloom")
    
    # Simple progression logic
    progression_templates = {
        "Introductory": ["C1", "C1", "C2", "C2", "C3", "C3", "C3", "C4", "C4", "C4", "C4", "C5", "C5", "C6", "C6", "Review"],
        "Intermediate": ["C2", "C2", "C3", "C3", "C4", "C4", "C4", "C4", "C5", "C5", "C5", "C6", "C6", "C6", "Project", "Evaluation"],
        "Advanced": ["C3", "C4", "C4", "C5", "C5", "C5", "C6", "C6", "C6", "C6", "C6", "C6", "Synthesis", "Research", "Innovation", "Dissemination"],
        "Capstone": ["C4", "C5", "C5", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "Final"]
    }
    
    bloom_levels = progression_templates.get(course_type, progression_templates["Intermediate"])
    
    # Display recommendations
    for i, (topic, bloom_level) in enumerate(zip(topics, bloom_levels)):
        with st.expander(f"Pertemuan {i+1}: {topic} | Level: {bloom_level}"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write("**Kata Kerja Rekomendasi:**")
                verbs = BLOOM_VERBS.get(f"{bloom_level[0:2]} ({get_bloom_name(bloom_level)})", [])
                for verb in verbs[:3]:
                    st.write(f"• {verb}")
            
            with col2:
                st.write("**Aktivitas Pembelajaran:**")
                activities = get_learning_activities(bloom_level, acm_ka)
                for activity in activities[:2]:
                    st.write(f"• {activity}")
            
            with col3:
                st.write("**Assessment:**")
                assessment = get_assessment_methods(bloom_level, acm_ka)
                st.write(f"• {assessment[0] if assessment else 'Tugas'}")

def get_bloom_name(bloom_code):
    """Get Bloom level name from code"""
    bloom_names = {"C1": "Remembering", "C2": "Understanding", "C3": "Applying", 
                   "C4": "Analyzing", "C5": "Evaluating", "C6": "Creating"}
    return bloom_names.get(bloom_code, "Unknown")

def get_learning_activities(bloom_level, acm_ka):
    """Get recommended learning activities"""
    activities_map = {
        "C1": ["Ceramah", "Diskusi", "Membaca"],
        "C2": ["Studi Kasus", "Diskusi Kelompok", "Presentasi"],
        "C3": ["Praktikum", "Simulasi", "Demo"],
        "C4": ["Analisis Kasus", "Eksperimen", "Problem Solving"],
        "C5": ["Peer Review", "Debat", "Evaluasi"],
        "C6": ["Project Based", "Research", "Prototyping"]
    }
    return activities_map.get(bloom_level, ["Diskusi", "Tugas"])

def get_assessment_methods(bloom_level, acm_ka):
    """Get recommended assessment methods"""
    assessment_map = {
        "C1": ["Quiz", "Tes Objektif"],
        "C2": ["Esai Singkat", "Presentasi"],
        "C3": ["Tugas Coding", "Laporan Praktikum"],
        "C4": ["Analisis Kasus", "Laporan Research"],
        "C5": ["Critical Review", "Evaluasi Project"],
        "C6": ["Capstone Project", "Prototype", "Research Paper"]
    }
    return assessment_map.get(bloom_level, ["Tugas", "Partisipasi"])

def show_acm_analysis():
    st.header("📊 ACM CS2023 Analysis")
    
    st.info("Fitur ACM Analysis akan memberikan analisis mendalam terhadap alignment dengan ACM CS2023")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Knowledge Area Coverage")
        for ka, name in ACM_KNOWLEDGE_AREAS.items():
            coverage = st.slider(f"{ka}: {name}", 0, 100, 75)
            st.progress(coverage/100)
    
    with col2:
        st.subheader("Competency Analysis")
        competencies = ["Technical Knowledge", "Problem Solving", "Software Development", 
                       "Communication", "Teamwork", "Ethical Understanding"]
        
        for competency in competencies:
            level = st.selectbox(competency, ["Basic", "Intermediate", "Advanced"])
            st.write(f"Level: {level}")

def show_export():
    st.header("📤 Export Documents")
    
    if 'cpmk_list' not in st.session_state or not st.session_state.cpmk_list:
        st.warning("Belum ada data CPMK untuk di-export. Silakan buat CPMK terlebih dahulu.")
        return
    
    st.subheader("Data CPMK Tersedia untuk Export:")
    
    for i, item in enumerate(st.session_state.cpmk_list):
        st.write(f"{i+1}. {item['cpmk']}")
    
    # Export options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📄 Export ke JSON"):
            export_json()
    
    with col2:
        if st.button("📊 Export ke CSV"):
            export_csv()
    
    with col3:
        if st.button("📝 Generate RPS Draft"):
            generate_rps_draft()

def export_json():
    """Export data to JSON"""
    import json
    data = st.session_state.cpmk_list
    st.download_button(
        label="Download JSON",
        data=json.dumps(data, indent=2),
        file_name="cpmk_data.json",
        mime="application/json"
    )

def export_csv():
    """Export data to CSV"""
    import pandas as pd
    data = st.session_state.cpmk_list
    df = pd.DataFrame(data)
    csv = df.to_csv(index=False)
    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="cpmk_data.csv",
        mime="text/csv"
    )

def generate_rps_draft():
    """Generate simple RPS draft"""
    rps_content = "# RENCANA PEMBELAJARAN SEMESTER\n\n"
    rps_content += "## CPMK:\n"
    
    for i, item in enumerate(st.session_state.cpmk_list):
        rps_content += f"{i+1}. {item['cpmk']}\n"
    
    st.download_button(
        label="Download RPS Draft",
        data=rps_content,
        file_name="rps_draft.md",
        mime="text/markdown"
    )

if __name__ == "__main__":
    main()