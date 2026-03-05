"""PHP Security scanner using PHPCS with security standards."""
import subprocess
import json
import re


class PHPSecurityScanner:
    """Scanner for PHP code security."""
    
    def __init__(self, target_path: str):
        self.target_path = target_path
    
    def scan(self) -> dict:
        """Run PHP security scan using Semgrep PHP rules."""
        try:
            # Use semgrep with PHP security rules
            result = subprocess.run(
                ["semgrep", "--config=p/php", "--json", self.target_path],
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.stdout:
                data = json.loads(result.stdout)
                return self._parse_results(data)
            
            return {"vulnerabilities": []}
            
        except Exception as e:
            print(f"PHP security scan error: {e}")
            return {"vulnerabilities": []}
    
    def _parse_results(self, data: dict) -> dict:
        """Parse semgrep PHP results."""
        vulnerabilities = []
        
        for result in data.get("results", []):
            vulnerabilities.append({
                "file": result.get("path", ""),
                "line": result.get("start", {}).get("line", ""),
                "vulnerability": result.get("check_id", ""),
                "severity": result.get("extra", {}).get("severity", "MEDIUM").upper(),
                "description": result.get("extra", {}).get("message", ""),
                "code": result.get("extra", {}).get("lines", "")
            })
        
        return {"vulnerabilities": vulnerabilities}
