import streamlit as st
import json
from datetime import datetime

def load_data():
    """Load required data"""
    master_data = st.session_state.get('master_data', {})
    program_data = st.session_state.get('program_data', {})
    courses_data = st.session_state.get('courses_data', {})
    
    # Load courses data if not in session state
    if not courses_data:
        try:
            with open('data/courses/courses_data.json', 'r', encoding='utf-8') as f:
                courses_data = json.load(f)
                st.session_state.courses_data = courses_data
        except:
            courses_data = {"mata_kuliah_list": []}
    
    return master_data, program_data, courses_data

def main():
    st.set_page_config(page_title="CPMK Generator", page_icon="🎯", layout="wide")
    
    st.title("🎯 CPMK Generator")
    
    # Initialize service
    try:
        from app.services.cpmk_service import CPMKService
        cpmk_service = CPMKService()
    except Exception as e:
        st.error(f"Error initializing CPMK service: {e}")
        return
    
    # Load data
    master_data, program_data, courses_data = load_data()
    
    # Tab interface
    tab1, tab2 = st.tabs(["Buat CPMK Baru", "Lihat CPMK Tersimpan"])
    
    with tab1:
        show_cpmk_creator(cpmk_service, master_data, program_data, courses_data)
    
    with tab2:
        show_saved_cpmk(cpmk_service)

def show_cpmk_creator(cpmk_service, master_data, program_data, courses_data):
    """Show CPMK creation form"""
    
    st.header("🧩 Formulasi CPMK Baru")
    
    # Course Selection - PERBAIKI LINE INI (seharusnya line 50 yang error)
    st.subheader("1. Pilih Mata Kuliah")
    selected_course = course_selection_form(courses_data)
    
    if not selected_course:
        st.warning("Tidak ada mata kuliah yang tersedia. Pastikan file courses_data.json ada.")
        return
    
    # Display course info
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write(f"**Kode:** {selected_course['kode']}")
        st.write(f"**SKS:** {selected_course['sks']}")
    with col2:
        st.write(f"**Semester:** {selected_course['semester']}")
        st.write(f"**Tipe:** {selected_course['tipe']}")
    with col3:
        st.write(f"**Dosen:** {', '.join(selected_course['dosen_pengampu'])}")
    
    # CPL Selection
    st.subheader("2. Pilih CPL Relevan")
    
    cpl_list = program_data.get('cpl', {}).get('cpl_list', [])
    if not cpl_list:
        st.warning("Tidak ada data CPL. Pastikan file cpl_data.json ada.")
        return
    
    cpl_options = [f"{cpl['kode']}: {cpl['deskripsi']}" for cpl in cpl_list]
    selected_cpls = st.multiselect(
        "Pilih CPL yang akan dicapai:",
        cpl_options,
        help="Pilih CPL yang relevan dengan mata kuliah ini"
    )
    
    # Extract CPL codes
    selected_cpl_codes = [cpl.split(':')[0] for cpl in selected_cpls]
    
    # CPMK Formulation
    st.subheader("3. Formulasi CPMK")
    
    st.info("Format CPMK yang baik: [KONDISI] + [KATA KERJA OPERASIONAL] + [OBJEK] + [KRITERIA] (opsional)")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Condition selection
        condition = st.selectbox(
            "Kondisi*",
            [
                "Setelah mengikuti perkuliahan",
                "Pada akhir semester", 
                "Melalui pembelajaran mata kuliah ini",
                "Setelah menyelesaikan praktikum",
                "Setelah mempelajari topik ini"
            ]
        )
        
        # Object input
        object_field = st.text_input(
            "Objek/Konten*",
            placeholder="konsep struktur data array dan linked list",
            help="Apa yang akan dikuasai mahasiswa?"
        )
        
        # Criteria (optional)
        criteria = st.text_input(
            "Kriteria (Opsional)",
            placeholder="dengan kompleksitas waktu O(n log n)",
            help="Standar atau kriteria pencapaian"
        )
    
    with col2:
        # Bloom level selection
        bloom_level, selected_verb = bloom_level_selection_form(master_data)
        
        # ACM Knowledge Area
        acm_ka = st.multiselect(
            "ACM Knowledge Area",
            list(master_data.get('acm', {}).keys()),
            default=["AL", "DS"]
        )
    
    # Live Preview
    if object_field and selected_verb:
        cpmk_draft = f"{condition}, mahasiswa mampu {selected_verb} {object_field}"
        if criteria:
            cpmk_draft += f" {criteria}"
        
        st.subheader("👁️ Preview CPMK")
        st.success(cpmk_draft)
        
        # Complexity indicator
        if bloom_level:
            bloom_code = bloom_level.split(" ")[0]
            complexity_score = {"C1": 1, "C2": 2, "C3": 3, "C4": 4, "C5": 5, "C6": 6}.get(bloom_code, 3)
            st.progress(complexity_score/6)
            st.caption(f"Level Kompleksitas: {bloom_code} ({complexity_score}/6)")
    
    # Save CPMK
    st.subheader("4. Simpan CPMK")
    
    if st.button("💾 Simpan CPMK", type="primary", width='stretch'):
        if not object_field or not selected_verb:
            st.error("❌ Harap lengkapi semua field yang wajib diisi (*)")
        elif not selected_cpl_codes:
            st.error("❌ Harap pilih minimal satu CPL")
        else:
            # Create CPMK object
            new_cpmk = {
                "course_kode": selected_course['kode'],
                "course_nama": selected_course['nama'],
                "cpmk_text": cpmk_draft,
                "bloom_level": bloom_level,
                "bloom_code": bloom_code,
                "verb": selected_verb,
                "object": object_field,
                "criteria": criteria,
                "cpl_relevan": selected_cpl_codes,
                "acm_ka": acm_ka,
                "semester": selected_course['semester'],
                "sks": selected_course['sks']
            }
            
            # Save CPMK
            if cpmk_service.create_cpmk(new_cpmk):
                st.success("✅ CPMK berhasil disimpan!")
                st.rerun()
            else:
                st.error("❌ Gagal menyimpan CPMK")

def show_saved_cpmk(cpmk_service):
    """Show saved CPMK"""
    
    st.header("📋 CPMK Tersimpan")
    
    cpmk_list = cpmk_service.get_all_cpmk()
    
    if not cpmk_list:
        st.info("Belum ada CPMK yang disimpan.")
        return
    
    # Filter options
    col1, col2 = st.columns(2)
    
    with col1:
        courses = list(set([cpmk.get('course_kode', '') for cpmk in cpmk_list]))
        selected_course = st.selectbox("Filter by Mata Kuliah", ["Semua"] + courses)
    
    with col2:
        bloom_levels = list(set([cpmk.get('bloom_level', '') for cpmk in cpmk_list]))
        selected_bloom = st.selectbox("Filter by Level Bloom", ["Semua"] + bloom_levels)
    
    # Filter CPMK
    filtered_cpmk = cpmk_list
    if selected_course != "Semua":
        filtered_cpmk = [c for c in filtered_cpmk if c.get('course_kode') == selected_course]
    if selected_bloom != "Semua":
        filtered_cpmk = [c for c in filtered_cpmk if c.get('bloom_level') == selected_bloom]
    
    st.metric("Total CPMK", len(filtered_cpmk))
    
    # Display CPMK
    for i, cpmk in enumerate(filtered_cpmk):
        with st.expander(f"{cpmk.get('id', '')}: {cpmk.get('cpmk_text', '')}", expanded=i==0):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Mata Kuliah:** {cpmk.get('course_kode')} - {cpmk.get('course_nama')}")
                st.write(f"**Level Bloom:** {cpmk.get('bloom_level')}")
                st.write(f"**Kata Kerja:** {cpmk.get('verb')}")
            
            with col2:
                st.write(f"**CPL Relevan:** {', '.join(cpmk.get('cpl_relevan', []))}")
                st.write(f"**ACM KA:** {', '.join(cpmk.get('acm_ka', []))}")
                st.write(f"**Dibuat:** {cpmk.get('created_at', '')[:10]}")
            
            # Delete button
            if st.button(f"🗑️ Hapus", key=f"delete_{cpmk.get('id')}"):
                if cpmk_service.delete_cpmk(cpmk.get('id')):
                    st.success("CPMK berhasil dihapus!")
                    st.rerun()

def course_selection_form(courses_data):
    """Render course selection form"""
    
    if not courses_data or 'mata_kuliah_list' not in courses_data:
        st.warning("Tidak ada data mata kuliah")
        return None
    
    courses_df = [(course['kode'], course['nama']) for course in courses_data['mata_kuliah_list']]
    course_options = [f"{code} - {name}" for code, name in courses_df]
    
    selected_course = st.selectbox(
        "Pilih Mata Kuliah",
        course_options,
        help="Pilih mata kuliah yang akan dibuat CPMK-nya"
    )
    
    if selected_course:
        course_code = selected_course.split(" - ")[0]
        # Find course data
        for course in courses_data['mata_kuliah_list']:
            if course['kode'] == course_code:
                return course
    
    return None

def bloom_level_selection_form(master_data):
    """Render Bloom level selection form"""
    
    if 'bloom' not in master_data:
        st.error("Data Bloom taxonomy tidak tersedia")
        return None, None
    
    bloom_levels = list(master_data['bloom'].keys())
    
    selected_level = st.selectbox(
        "Level Taksonomi Bloom",
        bloom_levels,
        help="Pilih level kognitif berdasarkan taksonomi Bloom"
    )
    
    if selected_level:
        verbs = master_data['bloom'][selected_level]
        selected_verb = st.selectbox(
            "Kata Kerja Operasional",
            verbs,
            help="Pilih kata kerja yang sesuai dengan level Bloom"
        )
        return selected_level, selected_verb
    
    return None, None

if __name__ == "__main__":
    main()