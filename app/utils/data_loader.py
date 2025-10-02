"""
Data loading utilities
"""

import json
import os
from typing import Dict, Any

def load_json_file(file_path: str) -> Dict[str, Any]:
    """Load JSON file with error handling"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: File {file_path} not found")
        return {}
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from {file_path}: {e}")
        return {}

def save_json_file(data: Dict[str, Any], file_path: str) -> bool:
    """Save data to JSON file"""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving to {file_path}: {e}")
        return False

def load_master_data() -> Dict[str, Any]:
    """Load all master data files"""
    master_data = {}
    
    # Load Bloom taxonomy
    master_data['bloom'] = load_json_file('data/master/bloom_taxonomy.json')
    
    # Load ACM CS2023 data
    master_data['acm'] = load_json_file('data/master/acm_cs2023.json')
    
    # Load learning methods
    master_data['learning_methods'] = load_json_file('data/master/learning_methods.json')
    
    # Load assessment methods
    master_data['assessment_methods'] = load_json_file('data/master/assessment_methods.json')
    
    return master_data

def load_program_data() -> Dict[str, Any]:
    """Load program-specific data"""
    program_data = {}
    
    # Load CPL data
    program_data['cpl'] = load_json_file('data/program/cpl_data.json')
    
    # Load program info
    program_data['info'] = load_json_file('data/program/program_info.json')
    
    return program_data

def load_courses_data() -> Dict[str, Any]:
    """Load courses data"""
    return load_json_file('data/courses/courses_data.json')

def load_cpmk_data() -> Dict[str, Any]:
    """Load CPMK data"""
    return load_json_file('data/cpmk/cpmk_data.json')

def save_cpmk_data(data: Dict[str, Any]) -> bool:
    """Save CPMK data"""
    return save_json_file(data, 'data/cpmk/cpmk_data.json')