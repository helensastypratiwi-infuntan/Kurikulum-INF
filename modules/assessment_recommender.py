class AssessmentRecommender:
    def __init__(self):
        self.acm_assessment_guidelines = {
            "AL": {  # Algorithms and Complexity
                "C1": ["algorithm_identification_quiz", "complexity_term_test"],
                "C2": ["algorithm_explanation", "complexity_comparison"],
                "C3": ["algorithm_implementation", "complexity_calculation"],
                "C4": ["algorithm_analysis", "optimization_evaluation"],
                "C5": ["algorithm_comparison", "efficiency_assessment"],
                "C6": ["new_algorithm_design", "complex_problem_solving"]
            },
            "SE": {  # Software Engineering
                "C1": ["process_definition", "methodology_identification"],
                "C2": ["requirement_explanation", "design_principles"],
                "C3": ["tool_application", "method_implementation"],
                "C4": ["system_analysis", "architecture_evaluation"],
                "C5": ["project_review", "quality_assessment"],
                "C6": ["system_design", "development_process_creation"]
            },
            "PL": {  # Programming Languages
                "C1": ["syntax_quiz", "paradigm_identification"],
                "C2": ["concept_explanation", "language_comparison"],
                "C3": ["coding_exercise", "language_application"],
                "C4": ["code_analysis", "performance_evaluation"],
                "C5": ["language_critique", "feature_assessment"],
                "C6": ["language_design", "compiler_development"]
            }
        }
        
        self.obe_assessment_principles = {
            "alignment": "Assessment harus align dengan CPMK",
            "authenticity": "Gunakan assessment yang autentik dan kontekstual",
            "variety": "Gunakan berbagai metode assessment",
            "feedback": "Berikan feedback yang konstruktif dan timely",
            "transparency": "Kriteria assessment harus jelas dan transparan"
        }

    def recommend_assessments(self, bloom_level, acm_ka, meeting_type):
        """Recommend assessment methods based on multiple criteria"""
        recommendations = []
        
        # ACM-specific recommendations
        for ka in acm_ka:
            if ka in self.acm_assessment_guidelines:
                ka_recommendations = self.acm_assessment_guidelines[ka].get(bloom_level, [])
                recommendations.extend(ka_recommendations)
        
        # General OBE recommendations
        obe_recommendations = self._get_obe_assessments(bloom_level)
        recommendations.extend(obe_recommendations)
        
        # Remove duplicates and return top recommendations
        return list(dict.fromkeys(recommendations))[:4]

    def _get_obe_assessments(self, bloom_level):
        """Get OBE-aligned assessment methods"""
        obe_map = {
            "C1": ["quiz", "objective_test", "identification_exercise"],
            "C2": ["short_essay", "concept_map", "explanation_task"],
            "C3": ["practical_assignment", "simulation", "demonstration"],
            "C4": ["case_study", "research_analysis", "comparative_study"],
            "C5": ["critical_review", "peer_evaluation", "self_assessment"],
            "C6": ["project_work", "portfolio", "creative_product"]
        }
        return obe_map.get(bloom_level, [])