"""
Form components for data input
"""

import streamlit as st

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