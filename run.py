#!/usr/bin/env python3
"""
OBE CPMK Builder - Main Entry Point
Aplikasi Streamlit untuk menyusun CPMK berbasis OBE dan ACM CS2023

Optimized for Virtual Environment
"""

import streamlit as st
import sys
import os
import importlib

def setup_environment():
    """Setup Python path and check environment"""
    
    # Get current directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Add app directory to Python path
    app_dir = os.path.join(current_dir, 'app')
    if app_dir not in sys.path:
        sys.path.insert(0, app_dir)
    
    # Add current directory to Python path
    if current_dir not in sys.path:
        sys.path.insert(0, current_dir)
    
    return current_dir, app_dir

def check_virtual_environment():
    """Check if running in virtual environment"""
    in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.prefix != sys.base_prefix)
    
    if not in_venv:
        st.warning("""
        ⚠️ **Virtual Environment Tidak Aktif**
        
        Direkomendasikan untuk menggunakan virtual environment:
        ```bash
        python -m venv obe_env
        # Windows:
        obe_env\\Scripts\\activate
        # Mac/Linux:
        source obe_env/bin/activate
        pip install -r requirements.txt
        ```
        """)
    
    return in_venv

def check_required_directories():
    """Check if all required directories exist"""
    required_dirs = [
        'app',
        'pages', 
        'data/master',
        'data/program',
        'data/courses',
        'data/cpmk'
    ]
    
    missing_dirs = []
    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            missing_dirs.append(dir_path)
    
    return missing_dirs

def check_required_files():
    """Check if all required files exist"""
    required_files = [
        'app/main.py',
        'app/utils/constants.py',
        'app/utils/data_loader.py',
        'app/components/sidebar.py',
        'pages/Dashboard.py',
        'pages/CPMK_Generator.py',
        'data/master/bloom_taxonomy.json',
        'data/master/acm_cs2023.json',
        'data/program/cpl_data.json',
        'data/courses/courses_data.json',
        'data/cpmk/cpmk_data.json'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    return missing_files

def setup_streamlit_config():
    """Setup Streamlit page configuration"""
    st.set_page_config(
        page_title="OBE CPMK Builder",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded",
        menu_items={
            'Get Help': 'https://github.com/your-username/obe-cpmk-builder',
            'Report a bug': 'https://github.com/your-username/obe-cpmk-builder/issues',
            'About': "OBE CPMK Builder - Aplikasi untuk menyusun kurikulum berbasis OBE dan ACM CS2023"
        }
    )

def display_environment_info():
    """Display environment information"""
    st.sidebar.markdown("---")
    st.sidebar.subheader("Environment Info")
    
    # Python version
    python_version = sys.version.split()[0]
    st.sidebar.write(f"Python: {python_version}")
    
    # Streamlit version
    try:
        import streamlit as st_module
        st.sidebar.write(f"Streamlit: {st_module.__version__}")
    except:
        st.sidebar.write("Streamlit: Unknown")
    
    # Virtual environment status
    in_venv = check_virtual_environment()
    venv_status = "✅ Active" if in_venv else "❌ Inactive"
    st.sidebar.write(f"Virtual Env: {venv_status}")
               


def initialize_session_state():
    """Initialize session state variables"""
    if 'app_initialized' not in st.session_state:
        st.session_state.app_initialized = True
        st.session_state.cpmk_data = []
        st.session_state.master_data = {}
        st.session_state.program_data = {}
        st.session_state.courses_data = {}
        st.session_state.current_page = "Dashboard"

def load_dependencies():
    """Load required dependencies with error handling"""
    try:
        from app.utils.data_loader import load_master_data, load_program_data
        from app.components.sidebar import render_sidebar
        from app.components.headers import render_page_header
        return True, load_master_data, load_program_data, render_sidebar, render_page_header
    except ImportError as e:
        st.error(f"Error importing dependencies: {e}")
        return False, None, None, None, None

def show_loading_screen():
    """Show loading screen while initializing"""
    with st.spinner("Memuat OBE CPMK Builder..."):
        st.markdown("""
        <div style='text-align: center; padding: 2rem;'>
            <h1>OBE CPMK Builder</h1>
            <p>Mempersiapkan aplikasi...</p>
        </div>
        """, unsafe_allow_html=True)

def show_error_screen(missing_dirs, missing_files):
    """Show error screen with missing components"""
    st.error("""
    ❌ **Aplikasi Tidak Dapat Dimulai**
    
    Beberapa komponen penting tidak ditemukan.
    """)
    
    if missing_dirs:
        st.error("**Direktori yang tidak ditemukan:**")
        for dir_path in missing_dirs:
            st.write(f"- {dir_path}")
    
    if missing_files:
        st.error("**File yang tidak ditemukan:**")
        for file_path in missing_files:
            st.write(f"- {file_path}")
    
    st.info("""
    **Solusi:**
    1. Pastikan semua file dan folder sudah di-extract dengan benar
    2. Struktur folder harus mengikuti dokumentasi
    3. Jika masih error, download ulang package lengkap
    """)

def main():
    """Main application entry point"""
    
    # Setup environment
    current_dir, app_dir = setup_environment()
    
    # Setup Streamlit config
    setup_streamlit_config()
    
    # Show loading screen
    show_loading_screen()
    
    # Check environment
    st.sidebar.title("OBE CPMK Builder")
    
    # Check virtual environment
    check_virtual_environment()
    
    # Check required directories and files
    missing_dirs = check_required_directories()
    missing_files = check_required_files()
    
    if missing_dirs or missing_files:
        show_error_screen(missing_dirs, missing_files)
        display_environment_info()
        return
    
    # Load dependencies
    success, load_master_data, load_program_data, render_sidebar, render_page_header = load_dependencies()
    
    if not success:
        st.error("Gagal memuat dependencies aplikasi. Pastikan semua module tersedia.")
        display_environment_info()
        return
    
    # Initialize session state
    initialize_session_state()
    
    # Load data into session state
    try:
        if not st.session_state.master_data:
            st.session_state.master_data = load_master_data()
        
        if not st.session_state.program_data:
            st.session_state.program_data = load_program_data()
            
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.info("Pastikan file data JSON tersedia dan formatnya benar.")
        display_environment_info()
        return
    
    # Display environment info in sidebar
    display_environment_info()
    
    # Render sidebar navigation
    try:
        current_page = render_sidebar()
        st.session_state.current_page = current_page
    except Exception as e:
        st.error(f"Error rendering sidebar: {e}")
        current_page = "Dashboard"
    
    # Render page header
    try:
        render_page_header(current_page)
    except Exception as e:
        st.error(f"Error rendering page header: {e}")
    
    # Load and display the selected page
    try:
        page_mapping = {
            "Dashboard": "Dashboard",
            "CPMK Generator": "CPMK_Generator", 
            "Bloom Mapper": "Bloom_Mapper",
            "ACM Analysis": "ACM_Analysis",
            "Export": "Export",
            "Settings": "Settings"
        }
        
        page_filename = page_mapping.get(current_page, "Dashboard")
        
        # Import and run the page module
        page_module = importlib.import_module(f"pages.{page_filename}")
        page_module.main()
        
    except ImportError as e:
        st.error(f"Error loading page module: {e}")
        st.info(f"Pastikan file pages/{page_filename}.py ada dan dapat diimport.")
        
        # Fallback to dashboard
        try:
            from pages import Dashboard as fallback_page
            fallback_page.main()
        except:
            st.error("Tidak dapat memuat halaman fallback.")
    
    except Exception as e:
        st.error(f"Error executing page: {e}")
        st.info("Terjadi error saat mengeksekusi halaman. Periksa log untuk detail.")

def show_welcome_message():
    """Show welcome message for first-time users"""
    st.balloons()
    st.success("""
    **OBE CPMK Builder Berhasil Dimulai!**
    
    Aplikasi siap digunakan untuk menyusun kurikulum berbasis OBE dan ACM CS2023.
    """)

if __name__ == "__main__":
    try:
        main()
        
        # Show welcome message on first run
        if 'welcome_shown' not in st.session_state:
            show_welcome_message()
            st.session_state.welcome_shown = True
            
    except Exception as e:
        st.error(f"Application error: {str(e)}")
        st.info("""
        **Troubleshooting Steps:**
        1. Pastikan virtual environment aktif
        2. Periksa apakah semua dependencies terinstall: `pip install -r requirements.txt`
        3. Pastikan struktur folder sesuai dokumentasi
        4. Check log error untuk detail lebih lanjut
        """)
        
        # Display technical details for debugging
        with st.expander("Technical Details"):
            st.write("Python path:", sys.path)
            st.write("Current directory:", os.getcwd())
            st.write("Python version:", sys.version)



