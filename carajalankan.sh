# 1. Buat virtual environment
python -m venv obe_env

# 2. Aktifkan virtual environment
# Windows:
obe_env\Scripts\activate
# Mac/Linux:
source obe_env/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Jalankan aplikasi
streamlit run app.py