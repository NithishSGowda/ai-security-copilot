"""Brakeman scanner for Ruby/Rails security analysis."""
import subprocess
import json


class BrakemanScanner:
    """Scanner for Ruby/Rails code using Brakeman."""
    
    def __init__(self, target_path: str):
        self.target_path = target_path
    
    def scan(self) -> dict:
        """Run Brakeman scan."""
        try:
            result = subprocess.run(
                ["brakeman", "-f", "json", "-q", self.target_path],
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.stdout:
                data = json.loads(result.stdout)
                return self._parse_results(data)
            
            return {"vulnerabilities": []}
            
        except FileNotFoundError:
            print("Brakeman not installed. Install: gem install brakeman")
            return {"vulnerabilities": []}
        except Exception as e:
            print(f"Brakeman scan error: {e}")
            return {"vulnerabilities": []}
    
    def _parse_results(self, data: dict) -> dict:
        """Parse Brakeman JSON output."""
        vulnerabilities = []
        
        for warning in data.get("warnings", []):
            vulnerabilities.append({
                "file": warning.get("file", ""),
                "line": warning.get("line", ""),
                "vulnerability": warning.get("warning_type", ""),
                "severity": self._map_confidence(warning.get("confidence", "Medium")),
                "description": warning.get("message", ""),
                "code": warning.get("code", "")
            })
        
        return {"vulnerabilities": vulnerabilities}
    
    def _map_confidence(self, confidence: str) -> str:
        """Map Brakeman confidence to severity."""
        mapping = {
            "High": "HIGH",
            "Medium": "MEDIUM",
            "Weak": "LOW"
        }
        return mapping.get(confidence, "MEDIUM")
