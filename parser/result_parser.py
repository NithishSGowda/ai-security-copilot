"""Result parser for normalizing scanner outputs."""
import json
from typing import List, Dict
from datetime import datetime


class ResultParser:
    """Parses and normalizes vulnerability scan results."""
    
    def __init__(self):
        self.vulnerabilities = []
        
    def add_results(self, results: Dict, source: str):
        """
        Add results from a scanner.
        
        Args:
            results: Dictionary with 'vulnerabilities' key or list of vulnerabilities
            source: Scanner name
        """
        # Handle both dict with 'vulnerabilities' key and direct list
        if isinstance(results, dict):
            vulns = results.get('vulnerabilities', [])
        else:
            vulns = results if isinstance(results, list) else []
        
        for vuln in vulns:
            # Create a copy to avoid modifying the original
            vuln_copy = vuln.copy() if isinstance(vuln, dict) else {}
            vuln_copy["tool"] = source
            self.vulnerabilities.append(vuln_copy)
    
    def get_all(self) -> List[Dict]:
        """Get all vulnerabilities."""
        return self.vulnerabilities
    
    def get_by_severity(self, severity: str) -> List[Dict]:
        """Get vulnerabilities by severity level."""
        return [v for v in self.vulnerabilities if v.get("severity") == severity]
    
    def get_by_file(self, filename: str) -> List[Dict]:
        """Get vulnerabilities for a specific file."""
        return [v for v in self.vulnerabilities if filename in v.get("file", "")]
    
    def get_summary(self) -> Dict:
        """Get summary statistics."""
        severity_counts = {
            "CRITICAL": 0,
            "HIGH": 0,
            "MEDIUM": 0,
            "LOW": 0
        }
        
        tool_counts = {}
        
        for vuln in self.vulnerabilities:
            severity = vuln.get("severity", "MEDIUM").upper()
            if severity in severity_counts:
                severity_counts[severity] += 1
            
            tool = vuln.get("tool", "Unknown")
            tool_counts[tool] = tool_counts.get(tool, 0) + 1
        
        return {
            "total_vulnerabilities": len(self.vulnerabilities),
            "by_severity": severity_counts,
            "by_tool": tool_counts,
            "scan_timestamp": datetime.now().isoformat()
        }
    
    def export_json(self, filepath: str):
        """Export results to JSON file."""
        data = {
            "summary": self.get_summary(),
            "vulnerabilities": self.vulnerabilities
        }
        
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
    
    def normalize_severity(self, severity: str) -> str:
        """Normalize severity levels across tools."""
        severity = severity.upper()
        
        mapping = {
            "ERROR": "HIGH",
            "WARNING": "MEDIUM",
            "INFO": "LOW",
            "UNDEFINED": "MEDIUM"
        }
        
        return mapping.get(severity, severity)
