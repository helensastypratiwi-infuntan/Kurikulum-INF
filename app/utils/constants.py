"""
Application Constants and Configuration
"""

APP_CONFIG = {
    "APP_NAME": "OBE CPMK Builder",
    "APP_VERSION": "1.0.0",
    "APP_ICON": "🎓",
    "LAYOUT": "wide",
    "SIDEBAR_STATE": "expanded"
}

# Bloom Taxonomy Constants
BLOOM_LEVELS = {
    "C1": {
        "name": "Remembering",
        "description": "Mengingat informasi yang sudah dipelajari",
        "color": "#FF6B6B",
        "verbs": ["menyebutkan", "mendefinisikan", "mengidentifikasi", "mendaftar", "menunjukkan"]
    },
    "C2": {
        "name": "Understanding", 
        "description": "Memahami makna informasi",
        "color": "#4ECDC4",
        "verbs": ["menjelaskan", "menginterpretasikan", "membedakan", "meringkas", "memberi contoh"]
    },
    "C3": {
        "name": "Applying",
        "description": "Menerapkan pengetahuan dalam situasi baru",
        "color": "#45B7D1", 
        "verbs": ["menerapkan", "menggunakan", "mendemonstrasikan", "mengoperasikan", "menghitung"]
    },
    "C4": {
        "name": "Analyzing",
        "description": "Memecah informasi menjadi bagian-bagian",
        "color": "#96CEB4",
        "verbs": ["menganalisis", "membandingkan", "mengkategorikan", "mengorganisir", "menguji"]
    },
    "C5": {
        "name": "Evaluating",
        "description": "Menilai nilai informasi berdasarkan kriteria",
        "color": "#FFEAA7",
        "verbs": ["mengevaluasi", "menilai", "mengkritik", "mempertahankan", "menjustifikasi"]
    },
    "C6": {
        "name": "Creating",
        "description": "Menggabungkan elemen untuk membentuk sesuatu yang baru",
        "color": "#DDA0DD",
        "verbs": ["merancang", "menciptakan", "mengembangkan", "merumuskan", "merencanakan"]
    }
}

# ACM CS2023 Knowledge Areas
ACM_KNOWLEDGE_AREAS = {
    "AL": {"name": "Algorithms and Complexity", "tier": "Core"},
    "AR": {"name": "Architecture and Organization", "tier": "Core"},
    "HC": {"name": "Human-Computer Interaction", "tier": "Core"},
    "OS": {"name": "Operating Systems", "tier": "Core"},
    "PD": {"name": "Parallel and Distributed Computing", "tier": "Core"},
    "PL": {"name": "Programming Languages", "tier": "Core"},
    "SF": {"name": "Software Fundamentals", "tier": "Core"},
    "SE": {"name": "Software Engineering", "tier": "Core"},
    "CN": {"name": "Computer Networks", "tier": "Core"},
    "DS": {"name": "Discrete Structures", "tier": "Core"},
    "GV": {"name": "Graphics and Visualization", "tier": "Elective"},
    "IM": {"name": "Information Management", "tier": "Core"},
    "IS": {"name": "Intelligent Systems", "tier": "Elective"},
    "SP": {"name": "Security and Privacy", "tier": "Core"}
}

# File Paths
DATA_PATHS = {
    "MASTER_DATA": "data/master/",
    "PROGRAM_DATA": "data/program/",
    "COURSES_DATA": "data/courses/",
    "CPMK_DATA": "data/cpmk/"
}