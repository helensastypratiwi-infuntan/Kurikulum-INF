"""
Application Configuration
"""

import os

class Config:
    """Application configuration class"""
    
    # App settings
    APP_NAME = "OBE CPMK Builder"
    APP_VERSION = "1.0.0"
    APP_ICON = "🎓"
    
    # Data paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    MASTER_DATA_DIR = os.path.join(DATA_DIR, "master")
    PROGRAM_DATA_DIR = os.path.join(DATA_DIR, "program")
    COURSES_DATA_DIR = os.path.join(DATA_DIR, "courses")
    CPMK_DATA_DIR = os.path.join(DATA_DIR, "cpmk")
    
    # File paths
    CPL_DATA_FILE = os.path.join(PROGRAM_DATA_DIR, "cpl_data.json")
    COURSES_DATA_FILE = os.path.join(COURSES_DATA_DIR, "courses_data.json")
    CPMK_DATA_FILE = os.path.join(CPMK_DATA_DIR, "cpmk_data.json")
    
    # Default values
    DEFAULT_SEMESTER = 1
    DEFAULT_SKS = 3
    DEFAULT_BLOOM_LEVEL = "C3 (Applying)"