"""
Data validation utilities
"""

def validate_cpmk_text(cpmk_text: str) -> tuple[bool, str]:
    """Validate CPMK text"""
    if not cpmk_text or len(cpmk_text.strip()) < 10:
        return False, "CPMK text terlalu pendek"
    
    if len(cpmk_text) > 500:
        return False, "CPMK text terlalu panjang (max 500 karakter)"
    
    return True, "Valid"

def validate_course_code(code: str) -> tuple[bool, str]:
    """Validate course code format"""
    if not code or len(code.strip()) == 0:
        return False, "Kode mata kuliah tidak boleh kosong"
    
    if len(code) > 20:
        return False, "Kode mata kuliah terlalu panjang"
    
    return True, "Valid"

def validate_sks_value(sks: int) -> tuple[bool, str]:
    """Validate SKS value"""
    if sks < 1 or sks > 6:
        return False, "SKS harus antara 1-6"
    
    return True, "Valid"