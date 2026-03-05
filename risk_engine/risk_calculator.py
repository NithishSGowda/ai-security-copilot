"""Risk calculator for security scoring."""
from typing import List, Dict


class RiskCalculator:
    """Calculates security risk scores for projects."""
    
    SEVERITY_WEIGHTS = {
        "CRITICAL": 10,
        "HIGH": 7,
        "MEDIUM": 4,
        "LOW": 1
    }
    
    def __init__(self, vulnerabilities: List[Dict]):
        self.vulnerabilities = vulnerabilities
        
    def calculate_score(self) -> Dict:
        """
        Calculate overall security risk score.
        
        Returns:
            Dictionary with score and risk level
        """
        if not self.vulnerabilities:
            return {
                "risk_score": 0,
                "risk_level": "SECURE",
                "total_vulnerabilities": 0
            }
        
        total_score = 0
        severity_breakdown = {
            "CRITICAL": 0,
            "HIGH": 0,
            "MEDIUM": 0,
            "LOW": 0
        }
        
        for vuln in self.vulnerabilities:
            severity = vuln.get("severity", "MEDIUM").upper()
            weight = self.SEVERITY_WEIGHTS.get(severity, 4)
            total_score += weight
            
            if severity in severity_breakdown:
                severity_breakdown[severity] += 1
        
        risk_level = self._determine_risk_level(total_score, len(self.vulnerabilities))
        
        return {
            "risk_score": total_score,
            "risk_level": risk_level,
            "total_vulnerabilities": len(self.vulnerabilities),
            "severity_breakdown": severity_breakdown,
            "average_severity": total_score / len(self.vulnerabilities) if self.vulnerabilities else 0
        }
    
    def _determine_risk_level(self, score: int, count: int) -> str:
        """Determine risk level based on score."""
        if score == 0:
            return "SECURE"
        elif score < 10:
            return "LOW"
        elif score < 30:
            return "MEDIUM"
        elif score < 70:
            return "HIGH"
        else:
            return "CRITICAL"
    
    def get_top_vulnerabilities(self, limit: int = 10) -> List[Dict]:
        """Get top vulnerabilities by severity."""
        sorted_vulns = sorted(
            self.vulnerabilities,
            key=lambda x: self.SEVERITY_WEIGHTS.get(x.get("severity", "MEDIUM").upper(), 4),
            reverse=True
        )
        return sorted_vulns[:limit]
