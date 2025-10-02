#!/usr/bin/env python3
"""
Setup script for OBE CPMK Builder Virtual Environment
"""

import os
import sys
import subprocess
import venv

def check_python():
    """Check Python availability"""
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        print(f"Python ditemukan: {result.stdout.strip()}")
        return True
    except:
        print("❌ Python tidak ditemukan. Pastikan Python 3.7+ terinstall.")
        return False

def create_virtual_environment():
    """Create virtual environment"""
    venv_dir = "obe_env"
    
    if os.path.exists(venv_dir):
        print(f"✅ Virtual environment sudah ada: {venv_dir}")
        return True
    
    try:
        print(f"Membuat virtual environment: {venv_dir}")
        venv.create(venv_dir, with_pip=True)
        print("✅ Virtual environment berhasil dibuat")
        return True
    except Exception as e:
        print(f"❌ Gagal membuat virtual environment: {e}")
        return False

def install_requirements():
    """Install requirements in virtual environment"""
    if sys.platform == "win32":
        pip_path = os.path.join("obe_env", "Scripts", "pip")
        python_path = os.path.join("obe_env", "Scripts", "python")
    else:
        pip_path = os.path.join("obe_env", "bin", "pip")
        python_path = os.path.join("obe_env", "bin", "python")
    
    try:
        print("Menginstall dependencies...")
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies berhasil diinstall")
        
        # Verify installation
        result = subprocess.run([python_path, "-c", "import streamlit; print(f'Streamlit: {streamlit.__version__}')"], 
                              capture_output=True, text=True)
        print(result.stdout)
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Gagal install dependencies: {e}")
        return False

def main():
    """Main setup function"""
    print("🎓 OBE CPMK Builder - Setup Virtual Environment")
    print("=" * 50)
    
    if not check_python():
        return
    
    if not create_virtual_environment():
        return
    
    if not install_requirements():
        return
    
    print("\n" + "=" * 50)
    print("✅ Setup selesai!")
    print("\nUntuk menjalankan aplikasi:")
    
    if sys.platform == "win32":
        print("obe_env\\Scripts\\activate")
    else:
        print("source obe_env/bin/activate")
    
    print("streamlit run run.py")
    print("\nAtau gunakan script yang sesuai dengan OS Anda.")

if __name__ == "__main__":
    main()