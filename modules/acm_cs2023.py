class ACM_CS2023_Manager:
    def __init__(self):
        self.knowledge_areas = {
            "AL": "Algorithms and Complexity",
            "AR": "Architecture and Organization", 
            "HC": "Human-Computer Interaction",
            "OS": "Operating Systems", 
            "PD": "Parallel and Distributed Computing",
            "PL": "Programming Languages",
            "SF": "Software Fundamentals",
            "SE": "Software Engineering",
            "CN": "Computer Networks",
            "DS": "Discrete Structures",
            "GV": "Graphics and Visualization", 
            "IM": "Information Management",
            "IS": "Intelligent Systems",
            "SP": "Security and Privacy"
        }
        
        self.competency_domains = {
            "technical_knowledge": "Pengetahuan teknis dan teoritis",
            "problem_solving": "Kemampuan pemecahan masalah",
            "software_development": "Pengembangan perangkat lunak", 
            "communication": "Komunikasi efektif",
            "teamwork": "Kolaborasi tim",
            "professional_ethics": "Etika profesional",
            "lifelong_learning": "Pembelajaran sepanjang hayat"
        }

    def calculate_coverage(self, cpmk_list):
        """Calculate ACM CS2023 coverage based on CPMK"""
        
        # Count occurrences of each knowledge area
        ka_count = {}
        total_cpmk = len(cpmk_list)
        
        for cpmk in cpmk_list:
            for ka in cpmk.get('acm_ka', []):
                ka_count[ka] = ka_count.get(ka, 0) + 1
        
        # Calculate coverage percentages
        ka_coverage = {}
        for ka in self.knowledge_areas:
            count = ka_count.get(ka, 0)
            percentage = (count / total_cpmk) * 100 if total_cpmk > 0 else 0
            ka_coverage[ka] = round(percentage, 1)
        
        # Overall coverage (average of all KAs)
        overall_coverage = round(sum(ka_coverage.values()) / len(ka_coverage), 1)
        
        return {
            "overall_coverage": overall_coverage,
            "ka_coverage": ka_coverage,
            "covered_areas": [ka for ka, cov in ka_coverage.items() if cov > 0],
            "missing_areas": [ka for ka, cov in ka_coverage.items() if cov == 0]
        }

    def get_recommendations(self, coverage_data):
        """Get recommendations for improving ACM coverage"""
        recommendations = []
        
        for ka, coverage in coverage_data['ka_coverage'].items():
            if coverage < 30:
                recommendations.append(f"Tambah konten untuk {self.knowledge_areas[ka]} ({ka})")
            elif coverage < 70:
                recommendations.append(f"Tingkatkan coverage untuk {self.knowledge_areas[ka]} ({ka})")
        
        return recommendations