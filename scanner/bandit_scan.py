"""Bandit scanner module for Python security vulnerabilities."""
import subprocess
import json
import os
from typing import Dict, List


class BanditScanner:
    """Scans Python code for security issues using Bandit."""
    
    def __init__(self, target_path: str):
        self.target_path = target_path
        
    def scan(self) -> List[Dict]:
        """
        Run Bandit scan and return results.
        
        Returns:
            List of vulnerability dictionaries
        """
        try:
            cmd = [
                "bandit",
                "-r",
                self.target_path,
                "-f", "json",
                "-o", "bandit_results.json"
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            # Bandit returns non-zero if vulnerabilities found
            if os.path.exists("bandit_results.json"):
                with open("bandit_results.json", "r") as f:
                    data = json.load(f)
                os.remove("bandit_results.json")
                return self._parse_results(data)
            
            return []
            
        except subprocess.TimeoutExpired:
            print("Bandit scan timed out")
            return []
        except FileNotFoundError:
            print("Bandit not found. Install with: pip install bandit")
            return []
        except Exception as e:
            print(f"Bandit scan error: {e}")
            return []
    
    def _parse_results(self, data: Dict) -> List[Dict]:
        """Parse Bandit JSON output into standardized format."""
        vulnerabilities = []
        
        if "results" in data:
            for issue in data["results"]:
                vuln = {
                    "file": issue.get("filename", "unknown"),
                    "line": issue.get("line_number", 0),
                    "vulnerability": issue.get("test_name", "Unknown"),
                    "severity": issue.get("issue_severity", "MEDIUM"),
                    "confidence": issue.get("issue_confidence", "MEDIUM"),
                    "tool": "Bandit",
                    "description": issue.get("issue_text", ""),
                    "code": issue.get("code", "")
                }
                vulnerabilities.append(vuln)
        
        return vulnerabilities
