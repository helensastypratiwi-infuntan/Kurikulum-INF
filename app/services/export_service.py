"""
Export service
"""

import pandas as pd
from datetime import datetime
from typing import List, Dict, Any

class ExportService:
    """Service for export operations"""
    
    def export_to_csv(self, cpmk_list: List[Dict[str, Any]]) -> str:
        """Export CPMK data to CSV format"""
        if not cpmk_list:
            return ""
        
        # Flatten CPMK data for CSV
        flattened_data = []
        for cpmk in cpmk_list:
            flattened = {
                'ID': cpmk.get('id', ''),
                'Kode_MK': cpmk.get('course_kode', ''),
                'Nama_MK': cpmk.get('course_nama', ''),
                'CPMK_Text': cpmk.get('cpmk_text', ''),
                'Bloom_Level': cpmk.get('bloom_level', ''),
                'Bloom_Code': cpmk.get('bloom_code', ''),
                'Kata_Kerja': cpmk.get('verb', ''),
                'Objek': cpmk.get('object', ''),
                'Kriteria': cpmk.get('criteria', ''),
                'CPL_Relevan': ', '.join(cpmk.get('cpl_relevan', [])),
                'ACM_KA': ', '.join(cpmk.get('acm_ka', [])),
                'Semester': cpmk.get('semester', ''),
                'SKS': cpmk.get('sks', ''),
                'Created_At': cpmk.get('created_at', ''),
                'Status': cpmk.get('status', 'draft')
            }
            flattened_data.append(flattened)
        
        df = pd.DataFrame(flattened_data)
        return df.to_csv(index=False)
    
    def export_to_json(self, cpmk_list: List[Dict[str, Any]]) -> str:
        """Export CPMK data to JSON format"""
        export_data = {
            "export_info": {
                "timestamp": datetime.now().isoformat(),
                "version": "1.0",
                "type": "full_export"
            },
            "cpmk_data": cpmk_list
        }
        
        import json
        return json.dumps(export_data, indent=2, ensure_ascii=False)