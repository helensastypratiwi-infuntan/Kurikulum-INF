"""
CPMK management service
"""

import json
from datetime import datetime
from typing import Dict, List, Any

class CPMKService:
    """Service for managing CPMK data"""
    
    def __init__(self):
        self.cpmk_data = self._load_cpmk_data()
    
    def _load_cpmk_data(self) -> Dict[str, Any]:
        """Load CPMK data from file"""
        try:
            with open('data/cpmk/cpmk_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"cpmk_list": []}
    
    def _save_cpmk_data(self) -> bool:
        """Save CPMK data to file"""
        try:
            with open('data/cpmk/cpmk_data.json', 'w', encoding='utf-8') as f:
                json.dump(self.cpmk_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving CPMK data: {e}")
            return False
    
    def create_cpmk(self, cpmk_data: Dict[str, Any]) -> bool:
        """Create new CPMK"""
        try:
            if 'cpmk_list' not in self.cpmk_data:
                self.cpmk_data['cpmk_list'] = []
            
            # Add metadata
            cpmk_data['id'] = f"CPMK-{len(self.cpmk_data['cpmk_list']) + 1:03d}"
            cpmk_data['created_at'] = datetime.now().isoformat()
            cpmk_data['updated_at'] = datetime.now().isoformat()
            cpmk_data['status'] = 'draft'
            
            self.cpmk_data['cpmk_list'].append(cpmk_data)
            
            return self._save_cpmk_data()
            
        except Exception as e:
            print(f"Error creating CPMK: {e}")
            return False
    
    def get_cpmk_by_course(self, course_code: str) -> List[Dict[str, Any]]:
        """Get CPMK by course code"""
        if 'cpmk_list' not in self.cpmk_data:
            return []
        
        return [cpmk for cpmk in self.cpmk_data['cpmk_list'] 
                if cpmk.get('course_kode') == course_code]
    
    def get_all_cpmk(self) -> List[Dict[str, Any]]:
        """Get all CPMK"""
        return self.cpmk_data.get('cpmk_list', [])
    
    def delete_cpmk(self, cpmk_id: str) -> bool:
        """Delete CPMK by ID"""
        try:
            if 'cpmk_list' in self.cpmk_data:
                self.cpmk_data['cpmk_list'] = [
                    cpmk for cpmk in self.cpmk_data['cpmk_list'] 
                    if cpmk.get('id') != cpmk_id
                ]
                return self._save_cpmk_data()
            return False
        except Exception as e:
            print(f"Error deleting CPMK: {e}")
            return False