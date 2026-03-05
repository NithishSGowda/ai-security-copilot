"""Secrets scanner to detect API keys, passwords, tokens."""
import subprocess
import json
import re
import os


class SecretsScanner:
    """Scanner for detecting secrets in code using multiple methods."""
    
    # Common secret patterns
    PATTERNS = {
        "AWS Access Key": r"AKIA[0-9A-Z]{16}",
        "AWS Secret Key": r"aws(.{0,20})?['\"][0-9a-zA-Z/+]{40}['\"]",
        "GitHub Token": r"gh[pousr]_[0-9a-zA-Z]{36}",
        "Generic API Key": r"[aA][pP][iI][-_]?[kK][eE][yY][\s]*[:=][\s]*['\"]?[0-9a-zA-Z]{20,}['\"]?",
        "Generic Secret": r"[sS][eE][cC][rR][eE][tT][\s]*[:=][\s]*['\"]?[0-9a-zA-Z]{20,}['\"]?",
        "Password": r"[pP][aA][sS][sS][wW][oO][rR][dD][\s]*[:=][\s]*['\"]?[^\s'\"]{8,}['\"]?",
        "Private Key": r"-----BEGIN (RSA|DSA|EC|OPENSSH) PRIVATE KEY-----",
        "Slack Token": r"xox[baprs]-[0-9a-zA-Z]{10,48}",
        "Stripe Key": r"sk_live_[0-9a-zA-Z]{24}",
        "Google API Key": r"AIza[0-9A-Za-z\\-_]{35}",
        "JWT Token": r"eyJ[A-Za-z0-9-_=]+\.eyJ[A-Za-z0-9-_=]+\.[A-Za-z0-9-_.+/=]*",
        "Database URL": r"(postgres|mysql|mongodb)://[^\s]+:[^\s]+@[^\s]+",
    }
    
    def __init__(self, target_path: str):
        self.target_path = target_path
    
    def scan(self) -> dict:
        """Run secrets scan using gitleaks and regex patterns."""
        results = {"vulnerabilities": []}
        
        # Try gitleaks first
        gitleaks_results = self._scan_with_gitleaks()
        if gitleaks_results:
            results["vulnerabilities"].extend(gitleaks_results)
        
        # Fallback to regex patterns
        regex_results = self._scan_with_regex()
        results["vulnerabilities"].extend(regex_results)
        
        return results
    
    def _scan_with_gitleaks(self) -> list:
        """Scan using gitleaks tool."""
        try:
            result = subprocess.run(
                ["gitleaks", "detect", "--source", self.target_path, "--report-format", "json", "--report-path", "gitleaks-report.json", "--no-git"],
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if os.path.exists("gitleaks-report.json"):
                with open("gitleaks-report.json", "r") as f:
                    data = json.load(f)
                os.remove("gitleaks-report.json")
                return self._parse_gitleaks(data)
            
            return []
            
        except FileNotFoundError:
            print("Gitleaks not installed. Install: https://github.com/gitleaks/gitleaks")
            return []
        except Exception as e:
            print(f"Gitleaks scan error: {e}")
            return []
    
    def _parse_gitleaks(self, data: list) -> list:
        """Parse gitleaks results."""
        vulnerabilities = []
        
        for finding in data:
            vulnerabilities.append({
                "file": finding.get("File", ""),
                "line": finding.get("StartLine", ""),
                "vulnerability": f"Secret Detected: {finding.get('RuleID', 'Unknown')}",
                "severity": "CRITICAL",
                "description": f"Potential secret found: {finding.get('Description', '')}",
                "secret_type": finding.get("RuleID", ""),
                "match": finding.get("Match", "")[:50] + "..."  # Truncate for safety
            })
        
        return vulnerabilities
    
    def _scan_with_regex(self) -> list:
        """Scan using regex patterns."""
        vulnerabilities = []
        
        for root, dirs, files in os.walk(self.target_path):
            # Skip common directories
            dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', 'venv', '__pycache__', '.venv']]
            
            for file in files:
                if file.endswith(('.py', '.js', '.ts', '.java', '.go', '.rb', '.php', '.env', '.config', '.yml', '.yaml', '.json')):
                    filepath = os.path.join(root, file)
                    vulnerabilities.extend(self._scan_file(filepath))
        
        return vulnerabilities
    
    def _scan_file(self, filepath: str) -> list:
        """Scan a single file for secrets."""
        vulnerabilities = []
        
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    for secret_type, pattern in self.PATTERNS.items():
                        matches = re.finditer(pattern, line)
                        for match in matches:
                            # Skip if it looks like a placeholder
                            if self._is_placeholder(match.group()):
                                continue
                            
                            vulnerabilities.append({
                                "file": filepath,
                                "line": str(line_num),
                                "vulnerability": f"Secret Detected: {secret_type}",
                                "severity": "CRITICAL",
                                "description": f"Potential {secret_type} found in code",
                                "secret_type": secret_type,
                                "recommendation": self._get_recommendation(secret_type)
                            })
        except Exception as e:
            pass
        
        return vulnerabilities
    
    def _is_placeholder(self, text: str) -> bool:
        """Check if the match is likely a placeholder."""
        placeholders = ['example', 'test', 'dummy', 'placeholder', 'your_', 'xxx', '***', '...']
        text_lower = text.lower()
        return any(p in text_lower for p in placeholders)
    
    def _get_recommendation(self, secret_type: str) -> str:
        """Get remediation recommendation for secret type."""
        recommendations = {
            "AWS Access Key": "Move to AWS Secrets Manager or environment variables",
            "GitHub Token": "Use GitHub Actions secrets or environment variables",
            "Generic API Key": "Store in environment variables or secret management system",
            "Password": "Use environment variables or HashiCorp Vault",
            "Private Key": "Store in secure key management system, never commit to repository",
            "Database URL": "Use environment variables with proper access controls"
        }
        return recommendations.get(secret_type, "Move to environment variables or secret management system")
