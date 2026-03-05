"""Semgrep scanner module for static code analysis."""
import subprocess
import json
import os
from typing import Dict, List


class SemgrepScanner:
    """Scans code for security issues using Semgrep."""
    
    def __init__(self, target_path: str):
        self.target_path = target_path
        
    def scan(self) -> List[Dict]:
        """
        Run Semgrep scan and return results.
        
        Returns:
            List of vulnerability dictionaries
        """
        try:
            cmd = [
                "semgrep",
                "--config=auto",
                "--json",
                "--exclude", ".venv",
                "--exclude", "venv",
                "--exclude", "node_modules",
                "--exclude", ".git",
                "--exclude", "vendor",
                self.target_path
            ]
            
            with open("semgrep_results.json", "w", encoding="utf-8") as out_file:
                result = subprocess.run(
                    cmd,
                    stdout=out_file,
                    stderr=subprocess.PIPE,
                    timeout=300
                )
            
            if os.path.exists("semgrep_results.json"):
                with open("semgrep_results.json", "r", encoding="utf-8") as f:
                    try:
                        data = json.load(f)
                    except json.JSONDecodeError:
                        data = {}
                os.remove("semgrep_results.json")
                return self._parse_results(data)
            
            return []
            
        except subprocess.TimeoutExpired:
            print("Semgrep scan timed out")
            return []
        except FileNotFoundError:
            print("Semgrep not found. Install with: pip install semgrep")
            return []
        except Exception as e:
            print(f"Semgrep scan error: {e}")
            return []
    
    def _parse_results(self, data: Dict) -> List[Dict]:
        """Parse Semgrep JSON output into standardized format."""
        vulnerabilities = []
        
        if "results" in data:
            for issue in data["results"]:
                severity_map = {
                    "ERROR": "HIGH",
                    "WARNING": "MEDIUM",
                    "INFO": "LOW"
                }
                
                vuln = {
                    "file": issue.get("path", "unknown"),
                    "line": issue.get("start", {}).get("line", 0),
                    "vulnerability": issue.get("check_id", "Unknown").split(".")[-1],
                    "severity": severity_map.get(
                        issue.get("extra", {}).get("severity", "WARNING"),
                        "MEDIUM"
                    ),
                    "tool": "Semgrep",
                    "description": issue.get("extra", {}).get("message", ""),
                    "code": issue.get("extra", {}).get("lines", "")
                }
                vulnerabilities.append(vuln)
        
        return vulnerabilities
