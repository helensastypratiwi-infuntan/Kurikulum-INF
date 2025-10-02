"""
Bloom taxonomy service
"""

from typing import List, Dict, Any

class BloomService:
    """Service for Bloom taxonomy operations"""
    
    def __init__(self):
        self.progression_templates = {
            "introductory": ["C1", "C1", "C2", "C2", "C3", "C3", "C3", "C4", "C4", "C4", "C4", "C5", "C5", "C6", "C6", "Review"],
            "intermediate": ["C2", "C2", "C3", "C3", "C4", "C4", "C4", "C4", "C5", "C5", "C5", "C6", "C6", "C6", "Project", "Evaluation"],
            "advanced": ["C3", "C4", "C4", "C5", "C5", "C5", "C6", "C6", "C6", "C6", "C6", "C6", "Synthesis", "Research", "Innovation", "Dissemination"],
            "capstone": ["C4", "C5", "C5", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "C6", "Final"]
        }
        
        self.learning_activities = {
            "C1": ["Ceramah interaktif", "Diskusi kelompok", "Membaca referensi", "Quiz formatif"],
            "C2": ["Studi kasus sederhana", "Diskusi pemahaman", "Presentasi konsep", "Mind mapping"],
            "C3": ["Praktikum laboratorium", "Simulasi software", "Demo coding", "Problem sets"],
            "C4": ["Analisis kasus kompleks", "Eksperimen mandiri", "Comparative analysis", "Debugging session"],
            "C5": ["Peer review", "Critical evaluation", "Debat akademik", "Quality assessment"],
            "C6": ["Project development", "Research project", "Prototype creation", "Design thinking"]
        }
        
        self.assessment_methods = {
            "C1": ["Multiple choice quiz", "Definition test", "Identification exercise"],
            "C2": ["Short answer essay", "Concept explanation", "Comparison chart"],
            "C3": ["Coding assignment", "Lab report", "Implementation task"],
            "C4": ["Case analysis report", "Research analysis", "Performance evaluation"],
            "C5": ["Critical review paper", "Project evaluation", "Peer assessment"],
            "C6": ["Capstone project", "Research paper", "Prototype demonstration"]
        }
    
    def generate_progression(self, target_bloom: str, semester: int) -> List[Dict[str, Any]]:
        """Generate Bloom progression for 16 meetings"""
        
        # Determine course type based on semester
        if semester <= 2:
            template_type = "introductory"
        elif semester <= 4:
            template_type = "intermediate" 
        elif semester <= 6:
            template_type = "advanced"
        else:
            template_type = "capstone"
        
        bloom_levels = self.progression_templates[template_type]
        
        progression = []
        for i, level in enumerate(bloom_levels):
            progression.append({
                "week": i + 1,
                "bloom_level": level,
                "learning_activities": self.learning_activities.get(level, self.learning_activities["C3"])[:2],
                "assessment_methods": self.assessment_methods.get(level, self.assessment_methods["C3"])[:2]
            })
        
        return progression