"""Trivy scanner module for dependency vulnerabilities."""
import subprocess
import json
import os
from typing import Dict, List


class TrivyScanner:
    """Scans dependencies for vulnerabilities using Trivy."""
    
    def __init__(self, target_path: str):
        self.target_path = target_path
        
    def scan(self) -> List[Dict]:
        """
        Run Trivy scan and return results.
        
        Returns:
            List of vulnerability dictionaries
        """
        try:
            cmd = [
                "trivy",
                "fs",
                "--format", "json",
                "--output", "trivy_results.json",
                self.target_path
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if os.path.exists("trivy_results.json"):
                with open("trivy_results.json", "r") as f:
                    data = json.load(f)
                os.remove("trivy_results.json")
                return self._parse_results(data)
            
            return []
            
        except subprocess.TimeoutExpired:
            print("Trivy scan timed out")
            return []
        except FileNotFoundError:
            print("Trivy not found. Install from: https://aquasecurity.github.io/trivy/")
            return []
        except Exception as e:
            print(f"Trivy scan error: {e}")
            return []
    
    def _parse_results(self, data: Dict) -> List[Dict]:
        """Parse Trivy JSON output into standardized format."""
        vulnerabilities = []
        
        if "Results" in data:
            for result in data["Results"]:
                target = result.get("Target", "unknown")
                
                if "Vulnerabilities" in result and result["Vulnerabilities"]:
                    for vuln in result["Vulnerabilities"]:
                        vulnerability = {
                            "file": target,
                            "line": 0,
                            "vulnerability": vuln.get("VulnerabilityID", "Unknown"),
                            "severity": vuln.get("Severity", "MEDIUM"),
                            "tool": "Trivy",
                            "description": vuln.get("Title", ""),
                            "package": vuln.get("PkgName", ""),
                            "installed_version": vuln.get("InstalledVersion", ""),
                            "fixed_version": vuln.get("FixedVersion", "")
                        }
                        vulnerabilities.append(vulnerability)
        
        return vulnerabilities
