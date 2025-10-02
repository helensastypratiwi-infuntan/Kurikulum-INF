import streamlit as st
import json
import os
import pandas as pd
from datetime import datetime
from io import BytesIO

# Konfigurasi admin statis
ADMIN_CREDENTIALS = {
    "username": "admin",
    "password": "timadmin123"  # Ganti dengan password yang lebih kuat di production
}

def check_admin_authentication():
    """Check if user is authenticated as admin"""
    if 'admin_authenticated' not in st.session_state:
        st.session_state.admin_authenticated = False
    return st.session_state.admin_authenticated

def show_login_form():
    """Show admin login form"""
    st.title("🔐 Admin Authentication")
    
    st.warning("Halaman ini hanya dapat diakses oleh administrator sistem.")
    
    with st.form("admin_login"):
        username = st.text_input("Username", placeholder="Masukkan username admin")
        password = st.text_input("Password", type="password", placeholder="Masukkan password admin")
        
        submitted = st.form_submit_button("Login")
        
        if submitted:
            if username == ADMIN_CREDENTIALS["username"] and password == ADMIN_CREDENTIALS["password"]:
                st.session_state.admin_authenticated = True
                st.success("Login berhasil! Mengarahkan ke halaman Settings...")
                st.rerun()
            else:
                st.error("Username atau password salah!")
    
    # Information about the admin account (optional, bisa dihapus di production)
    with st.expander("Info Admin (Development Only)"):
        st.info(f"""
        **Default Admin Credentials:**
        - Username: `{ADMIN_CREDENTIALS["username"]}`
        - Password: `{ADMIN_CREDENTIALS["password"]}`
        
        *Note: Ganti credentials ini di production environment*
        """)

def logout_admin():
    """Logout admin user"""
    st.session_state.admin_authenticated = False
    st.success("Logout berhasil!")
    st.rerun()

def main():
    st.set_page_config(page_title="Settings", page_icon="⚙️", layout="wide")
    
    # Check authentication
    if not check_admin_authentication():
        show_login_form()
        return
    
    # Jika sudah terautentikasi, tampilkan halaman settings
    show_settings_page()

def show_settings_page():
    """Show the main settings page (only for authenticated admins)"""
    
    # Admin header dengan logout button
    col1, col2 = st.columns([4, 1])
    
    with col1:
        st.title("⚙️ Settings - Admin Panel")
    
    with col2:
        st.write("")  # Spacer
        st.write("")  # Spacer
        if st.button("🚪 Logout", width='stretch'):
            logout_admin()
    
    st.success("🔒 Anda login sebagai Administrator")
    
    st.header("Data Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Program Data", "Courses Data", "Import Excel", "System Info"])
    
    with tab1:
        show_program_data_management()
    
    with tab2:
        show_courses_data_management()
    
    with tab3:
        show_excel_import()
    
    with tab4:
        show_system_info()

def show_program_data_management():
    """Show program data management"""
    
    st.subheader("Data CPL Program Studi")
    
    # Warning untuk admin
    st.warning("""
    ⚠️ **Perhatian Administrator:**
    Perubahan pada data CPL akan mempengaruhi seluruh sistem penilaian dan mapping CPMK.
    """)
    
    try:
        with open('data/program/cpl_data.json', 'r', encoding='utf-8') as f:
            cpl_data = json.load(f)
    except:
        cpl_data = {"cpl_list": []}
    
    if cpl_data.get('cpl_list'):
        st.metric("Jumlah CPL", len(cpl_data['cpl_list']))
        st.metric("Program Studi", cpl_data.get('program_studi', 'Teknik Informatika'))
        
        # Show CPL list
        for cpl in cpl_data['cpl_list']:
            with st.expander(f"{cpl['kode']}: {cpl['deskripsi']}"):
                st.write(f"**Kategori:** {cpl.get('kategori', '')}")
                st.write(f"**Level Bloom:** {cpl.get('level_bloom', '')}")
                
                # Edit CPL option for admin
                col1, col2 = st.columns([3, 1])
                with col2:
                    if st.button("✏️ Edit", key=f"edit_{cpl['kode']}"):
                        st.info("Fitur edit CPL akan segera tersedia")
    else:
        st.warning("Data CPL belum tersedia")
    
    st.divider()
    
    # Data backup/restore dengan konfirmasi
    st.subheader("Backup & Restore Data CPL")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("💾 Backup CPL Data", width='stretch'):
            backup_data(cpl_data, "cpl_backup.json")
    
    with col2:
        uploaded_file = st.file_uploader("Restore CPL Data", type=['json'], key="cpl_upload")
        if uploaded_file is not None:
            # Konfirmasi restore
            st.warning("⚠️ **Restore akan mengganti semua data CPL yang ada!**")
            if st.button("✅ Konfirmasi Restore", type="primary"):
                try:
                    cpl_data = json.load(uploaded_file)
                    with open('data/program/cpl_data.json', 'w', encoding='utf-8') as f:
                        json.dump(cpl_data, f, indent=2, ensure_ascii=False)
                    st.success("Data CPL berhasil di-restore!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error restoring data: {e}")

def show_courses_data_management():
    """Show courses data management"""
    
    st.subheader("Data Mata Kuliah")
    
    st.warning("""
    ⚠️ **Perhatian Administrator:**
    Perubahan pada data mata kuliah akan mempengaruhi mapping CPMK dan analisis kurikulum.
    """)
    
    try:
        with open('data/courses/courses_data.json', 'r', encoding='utf-8') as f:
            courses_data = json.load(f)
    except:
        courses_data = {"mata_kuliah_list": []}
    
    if courses_data.get('mata_kuliah_list'):
        st.metric("Jumlah Mata Kuliah", len(courses_data['mata_kuliah_list']))
        
        # Show courses table
        courses_df = []
        for course in courses_data['mata_kuliah_list']:
            courses_df.append({
                'Kode': course['kode'],
                'Nama': course['nama'],
                'SKS': course['sks'],
                'Semester': course['semester'],
                'Tipe': course['tipe'],
                'Dosen': ', '.join(course.get('dosen_pengampu', []))
            })
        
        if courses_df:
            df = pd.DataFrame(courses_df)
            st.dataframe(df, width='stretch')
    else:
        st.warning("Data mata kuliah belum tersedia")
    
    st.divider()
    
    # Add new course form
    with st.expander("➕ Tambah Mata Kuliah Baru"):
        col1, col2 = st.columns(2)
        
        with col1:
            new_code = st.text_input("Kode Mata Kuliah*")
            new_name = st.text_input("Nama Mata Kuliah*")
            new_sks = st.number_input("SKS*", 1, 6, 3)
        
        with col2:
            new_semester = st.number_input("Semester*", 1, 8, 1)
            new_type = st.selectbox("Tipe*", ["Teori", "Praktikum", "Teori & Praktikum", "Project"])
            new_lecturers = st.text_input("Dosen Pengampu (pisahkan dengan koma)")
        
        if st.button("Tambah Mata Kuliah", type="primary"):
            if new_code and new_name:
                add_new_course(courses_data, {
                    'kode': new_code,
                    'nama': new_name,
                    'sks': new_sks,
                    'semester': new_semester,
                    'tipe': new_type,
                    'dosen_pengampu': [lecturer.strip() for lecturer in new_lecturers.split(',')] if new_lecturers else [],
                    'prasyarat': [],
                    'cpl_relevan': [],
                    'deskripsi': ''
                })
            else:
                st.error("Kode dan nama mata kuliah wajib diisi (*)")
    
    # Bulk delete courses (admin only feature)
    with st.expander("🗑️ Hapus Mata Kuliah", icon="⚠️"):
        st.error("Fitur berbahaya! Hapus mata kuliah hanya jika benar-benar diperlukan.")
        
        if courses_data.get('mata_kuliah_list'):
            course_options = {course['kode']: course['nama'] for course in courses_data['mata_kuliah_list']}
            selected_course = st.selectbox("Pilih mata kuliah untuk dihapus:", list(course_options.keys()), 
                                         format_func=lambda x: f"{x} - {course_options[x]}")
            
            if st.button("🗑️ Hapus Mata Kuliah Terpilih", type="secondary"):
                if delete_course(selected_course, courses_data):
                    st.success(f"Mata kuliah {selected_course} berhasil dihapus!")
                    st.rerun()

def show_excel_import():
    """Show Excel import functionality"""
    
    st.subheader("📤 Import Data dari Excel")
    
    st.warning("""
    ⚠️ **Perhatian Administrator:**
    Import data dalam jumlah besar dapat mempengaruhi performa sistem. Pastikan format file sesuai template.
    """)
    
    st.info("""
    **Format Excel yang didukung:**
    - **Sheet Mata Kuliah**: Import data mata kuliah
    - **Sheet CPL**: Import data CPL Program Studi
    """)
    
    uploaded_file = st.file_uploader(
        "Pilih file Excel", 
        type=['xlsx', 'xls'],
        help="File Excel dengan sheet 'Mata_Kuliah' dan/atau 'CPL'"
    )
    
    if uploaded_file is not None:
        try:
            # Read all sheets
            excel_file = pd.ExcelFile(uploaded_file)
            sheet_names = excel_file.sheet_names
            
            st.success(f"File berhasil diupload! Sheets tersedia: {', '.join(sheet_names)}")
            
            # Process Courses Sheet
            if 'Mata_Kuliah' in sheet_names:
                st.subheader("📚 Import Data Mata Kuliah")
                df_courses = pd.read_excel(uploaded_file, sheet_name='Mata_Kuliah')
                st.write("Preview Data Mata Kuliah:")
                st.dataframe(df_courses)
                
                if st.button("Import Data Mata Kuliah", key="import_courses", type="primary"):
                    imported_count = import_courses_from_excel(df_courses)
                    st.success(f"Berhasil mengimport {imported_count} mata kuliah!")
            
            # Process CPL Sheet
            if 'CPL' in sheet_names:
                st.subheader("🎯 Import Data CPL")
                df_cpl = pd.read_excel(uploaded_file, sheet_name='CPL')
                st.write("Preview Data CPL:")
                st.dataframe(df_cpl)
                
                if st.button("Import Data CPL", key="import_cpl", type="primary"):
                    imported_count = import_cpl_from_excel(df_cpl)
                    st.success(f"Berhasil mengimport {imported_count} CPL!")
            
            # Template download
            st.divider()
            st.subheader("📥 Download Template")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("Download Template Mata Kuliah", width='stretch'):
                    download_courses_template()
            
            with col2:
                if st.button("Download Template CPL", width='stretch'):
                    download_cpl_template()
                    
        except Exception as e:
            st.error(f"Error membaca file Excel: {e}")

def show_system_info():
    """Show system information"""
    
    st.subheader("System Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("**Aplikasi**")
        st.write("Nama: OBE CPMK Builder")
        st.write("Versi: 1.0.0")
        st.write("Developer: Tim Pengembang")
        
        st.info("**Data Files**")
        # Check if data files exist
        data_files = [
            ('CPL Data', 'data/program/cpl_data.json'),
            ('Courses Data', 'data/courses/courses_data.json'),
            ('CPMK Data', 'data/cpmk/cpmk_data.json'),
            ('Bloom Taxonomy', 'data/master/bloom_taxonomy.json'),
            ('ACM CS2023', 'data/master/acm_cs2023.json')
        ]
        
        for name, path in data_files:
            if os.path.exists(path):
                st.success(f"✅ {name}")
            else:
                st.error(f"❌ {name}")
    
    with col2:
        st.info("**Statistics**")
        
        # Load data for stats
        try:
            with open('data/cpmk/cpmk_data.json', 'r', encoding='utf-8') as f:
                cpmk_data = json.load(f)
                cpmk_count = len(cpmk_data.get('cpmk_list', []))
        except:
            cpmk_count = 0
        
        try:
            with open('data/program/cpl_data.json', 'r', encoding='utf-8') as f:
                cpl_data = json.load(f)
                cpl_count = len(cpl_data.get('cpl_list', []))
        except:
            cpl_count = 0
        
        try:
            with open('data/courses/courses_data.json', 'r', encoding='utf-8') as f:
                courses_data = json.load(f)
                courses_count = len(courses_data.get('mata_kuliah_list', []))
        except:
            courses_count = 0
        
        st.metric("Total CPMK", cpmk_count)
        st.metric("Total CPL", cpl_count)
        st.metric("Total Mata Kuliah", courses_count)
    
    # System actions
    st.divider()
    st.subheader("System Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Refresh Data", width='stretch'):
            st.session_state.clear()
            st.rerun()
    
    with col2:
        if st.button("🗂️ Backup All Data", width='stretch'):
            backup_all_data()
    
    with col3:
        if st.button("🧹 Clear Cache", width='stretch'):
            st.cache_data.clear()
            st.success("Cache cleared!")
    
    # Danger zone - hanya untuk admin
    st.divider()
    st.subheader("🚨 Danger Zone")
    
    with st.expander("Reset Data", icon="⚠️"):
        st.error("""
        ⚠️ **PERINGATAN TINGGI:**
        Tindakan ini akan menghapus semua data CPMK yang telah dibuat!
        Aksi ini tidak dapat dibatalkan.
        """)
        
        # Double confirmation for dangerous actions
        confirmation = st.text_input("Ketik 'HAPUS SEMUA' untuk konfirmasi:")
        if st.button("🔥 Reset All CPMK Data", type="secondary", disabled=confirmation != "HAPUS SEMUA"):
            reset_cpmk_data()

# Fungsi-fungsi helper yang sudah ada (tetap sama seperti sebelumnya)
def import_courses_from_excel(df):
    """Import courses data from Excel dataframe"""
    try:
        # Load existing data
        try:
            with open('data/courses/courses_data.json', 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        except:
            existing_data = {"mata_kuliah_list": []}
        
        imported_count = 0
        
        for _, row in df.iterrows():
            # Create course object
            course = {
                'kode': str(row.get('Kode', '')).strip(),
                'nama': str(row.get('Nama', '')).strip(),
                'sks': int(row.get('SKS', 3)),
                'semester': int(row.get('Semester', 1)),
                'tipe': str(row.get('Tipe', 'Teori')),
                'deskripsi': str(row.get('Deskripsi', '')),
                'dosen_pengampu': [d.strip() for d in str(row.get('Dosen', '')).split(',') if d.strip()],
                'prasyarat': [p.strip() for p in str(row.get('Prasyarat', '')).split(',') if p.strip()],
                'cpl_relevan': [cpl.strip() for cpl in str(row.get('CPL_Relevan', '')).split(',') if cpl.strip()]
            }
            
            # Check if course already exists
            existing_courses = [c['kode'] for c in existing_data['mata_kuliah_list']]
            if course['kode'] not in existing_courses:
                existing_data['mata_kuliah_list'].append(course)
                imported_count += 1
        
        # Save updated data
        with open('data/courses/courses_data.json', 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        
        return imported_count
        
    except Exception as e:
        st.error(f"Error importing courses: {e}")
        return 0

def import_cpl_from_excel(df):
    """Import CPL data from Excel dataframe"""
    try:
        # Load existing data
        try:
            with open('data/program/cpl_data.json', 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        except:
            existing_data = {"cpl_list": [], "program_studi": "Teknik Informatika"}
        
        imported_count = 0
        
        for _, row in df.iterrows():
            # Create CPL object
            cpl = {
                'kode': str(row.get('Kode', '')).strip(),
                'deskripsi': str(row.get('Deskripsi', '')).strip(),
                'kategori': str(row.get('Kategori', '')).strip(),
                'level_bloom': str(row.get('Level_Bloom', '')).strip(),
                'aspek': str(row.get('Aspek', '')).strip()
            }
            
            # Check if CPL already exists
            existing_cpls = [c['kode'] for c in existing_data['cpl_list']]
            if cpl['kode'] not in existing_cpls:
                existing_data['cpl_list'].append(cpl)
                imported_count += 1
        
        # Save updated data
        with open('data/program/cpl_data.json', 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        
        return imported_count
        
    except Exception as e:
        st.error(f"Error importing CPL: {e}")
        return 0

def download_courses_template():
    """Download courses template Excel file"""
    template_data = {
        'Kode': ['TIF3001', 'TIF3002', 'TIF3003'],
        'Nama': ['Algoritma dan Pemrograman', 'Struktur Data', 'Basis Data'],
        'SKS': [3, 3, 3],
        'Semester': [1, 2, 3],
        'Tipe': ['Teori & Praktikum', 'Teori & Praktikum', 'Teori & Praktikum'],
        'Deskripsi': [
            'Mata kuliah dasar tentang algoritma dan pemrograman',
            'Mempelajari struktur data dasar dan implementasinya',
            'Konsep basis data relasional dan SQL'
        ],
        'Dosen': ['Dr. Ahmad, Dr. Sari', 'Prof. Budi', 'Dr. Citra'],
        'Prasyarat': ['', 'TIF3001', 'TIF3001'],
        'CPL_Relevan': ['CPL-01,CPL-02', 'CPL-01,CPL-02,CPL-03', 'CPL-02,CPL-07']
    }
    
    df = pd.DataFrame(template_data)
    
    # Create Excel file
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Mata_Kuliah', index=False)
        
        # Auto-adjust columns width
        worksheet = writer.sheets['Mata_Kuliah']
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    processed_data = output.getvalue()
    
    st.download_button(
        label="⬇️ Download Template Mata Kuliah.xlsx",
        data=processed_data,
        file_name="Template_Mata_Kuliah.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

def download_cpl_template():
    """Download CPL template Excel file"""
    template_data = {
        'Kode': ['CPL-01', 'CPL-02', 'CPL-03'],
        'Deskripsi': [
            'Mampu menerapkan pengetahuan matematika dan komputasi',
            'Mampu menganalisis masalah kompleks',
            'Mampu merancang solusi yang efektif'
        ],
        'Kategori': ['Pengetahuan', 'Keterampilan', 'Keterampilan'],
        'Level_Bloom': ['C3', 'C4', 'C5'],
        'Aspek': ['Kognitif', 'Kognitif', 'Kognitif']
    }
    
    df = pd.DataFrame(template_data)
    
    # Create Excel file
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='CPL', index=False)
        
        # Auto-adjust columns width
        worksheet = writer.sheets['CPL']
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    processed_data = output.getvalue()
    
    st.download_button(
        label="⬇️ Download Template CPL.xlsx",
        data=processed_data,
        file_name="Template_CPL.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

def backup_data(data, filename):
    """Backup data to file"""
    try:
        os.makedirs('data/backups', exist_ok=True)
        with open(f'data/backups/{filename}', 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        st.success(f"Data berhasil di-backup ke {filename}")
    except Exception as e:
        st.error(f"Gagal backup data: {e}")

def add_new_course(courses_data, new_course):
    """Add new course to courses data"""
    try:
        courses_data['mata_kuliah_list'].append(new_course)
        with open('data/courses/courses_data.json', 'w', encoding='utf-8') as f:
            json.dump(courses_data, f, indent=2, ensure_ascii=False)
        st.success("Mata kuliah berhasil ditambahkan!")
        st.rerun()
    except Exception as e:
        st.error(f"Gagal menambah mata kuliah: {e}")

def delete_course(course_code, courses_data):
    """Delete a course from courses data"""
    try:
        courses_data['mata_kuliah_list'] = [c for c in courses_data['mata_kuliah_list'] if c['kode'] != course_code]
        with open('data/courses/courses_data.json', 'w', encoding='utf-8') as f:
            json.dump(courses_data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        st.error(f"Gagal menghapus mata kuliah: {e}")
        return False

def backup_all_data():
    """Backup all data"""
    try:
        # Create backups directory if not exists
        os.makedirs('data/backups', exist_ok=True)
        
        # Backup timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Backup all data files
        data_files = [
            ('cpl_data.json', 'data/program/cpl_data.json'),
            ('courses_data.json', 'data/courses/courses_data.json'),
            ('cpmk_data.json', 'data/cpmk/cpmk_data.json')
        ]
        
        for backup_name, original_path in data_files:
            if os.path.exists(original_path):
                with open(original_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                with open(f'data/backups/{timestamp}_{backup_name}', 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
        
        st.success("Semua data berhasil di-backup!")
        
    except Exception as e:
        st.error(f"Gagal backup data: {e}")

def reset_cpmk_data():
    """Reset CPMK data"""
    try:
        reset_data = {
            "cpmk_list": [],
            "timestamp_created": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat()
        }
        
        with open('data/cpmk/cpmk_data.json', 'w', encoding='utf-8') as f:
            json.dump(reset_data, f, indent=2, ensure_ascii=False)
        
        st.session_state.cpmk_data = []
        st.success("Data CPMK berhasil direset!")
        st.rerun()
        
    except Exception as e:
        st.error(f"Gagal reset data: {e}")

if __name__ == "__main__":
    main()