"""GoSec scanner for Go language security analysis."""
import subprocess
import json
import os


class GoSecScanner:
    """Scanner for Go code using gosec."""
    
    def __init__(self, target_path: str):
        self.target_path = target_path
    
    def scan(self) -> dict:
        """Run gosec scan."""
        try:
            result = subprocess.run(
                ["gosec", "-fmt=json", "-no-fail", "./..."],
                cwd=self.target_path,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.stdout:
                data = json.loads(result.stdout)
                return self._parse_results(data)
            
            return {"vulnerabilities": []}
            
        except FileNotFoundError:
            print("GoSec not installed. Install: go install github.com/securego/gosec/v2/cmd/gosec@latest")
            return {"vulnerabilities": []}
        except Exception as e:
            print(f"GoSec scan error: {e}")
            return {"vulnerabilities": []}
    
    def _parse_results(self, data: dict) -> dict:
        """Parse gosec JSON output."""
        vulnerabilities = []
        
        for issue in data.get("Issues", []):
            vulnerabilities.append({
                "file": issue.get("file", ""),
                "line": issue.get("line", ""),
                "vulnerability": issue.get("rule_id", ""),
                "severity": issue.get("severity", "MEDIUM").upper(),
                "description": issue.get("details", ""),
                "code": issue.get("code", "")
            })
        
        return {"vulnerabilities": vulnerabilities}
