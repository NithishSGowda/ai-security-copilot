"""AI-Powered Code Review for logic flaws and code quality."""
import os
from typing import Dict, List
from ai_engine import UnifiedAIClient


class AICodeReviewer:
    """AI-powered code review for security and quality analysis."""
    
    def __init__(self, ai_client: UnifiedAIClient = None):
        self.ai_client = ai_client or UnifiedAIClient()
    
    def review_code(self, target_path: str) -> dict:
        """Perform AI-powered code review."""
        vulnerabilities = []
        
        for root, dirs, files in os.walk(target_path):
            dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', 'venv', '__pycache__', '.venv', 'dist', 'build']]
            
            for file in files:
                if self._is_code_file(file):
                    filepath = os.path.join(root, file)
                    file_issues = self._review_file(filepath)
                    vulnerabilities.extend(file_issues)
        
        return {"vulnerabilities": vulnerabilities}
    
    def _is_code_file(self, filename: str) -> bool:
        """Check if file is a code file."""
        code_extensions = ['.py', '.js', '.ts', '.java', '.go', '.rb', '.php', '.cs', '.cpp', '.c', '.rs']
        return any(filename.endswith(ext) for ext in code_extensions)
    
    def _review_file(self, filepath: str) -> List[Dict]:
        """Review a single file with AI."""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                code = f.read()
            
            # Skip very large files
            if len(code) > 50000:
                return []
            
            issues = []
            
            # Check for common logic flaws
            logic_issues = self._check_logic_flaws(code, filepath)
            issues.extend(logic_issues)
            
            # Check code quality
            quality_issues = self._check_code_quality(code, filepath)
            issues.extend(quality_issues)
            
            # AI-powered deep analysis (for critical files)
            if self._is_critical_file(filepath):
                ai_issues = self._ai_deep_analysis(code, filepath)
                issues.extend(ai_issues)
            
            return issues
            
        except Exception as e:
            return []
    
    def _check_logic_flaws(self, code: str, filepath: str) -> List[Dict]:
        """Check for common logic flaws."""
        issues = []
        lines = code.split('\n')
        
        for i, line in enumerate(lines, 1):
            # Race condition patterns
            if 'time.sleep' in line or 'Thread(' in line:
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "Potential Race Condition",
                    "severity": "MEDIUM",
                    "description": "Code contains threading/timing operations that may lead to race conditions",
                    "category": "Logic Flaw"
                })
            
            # Insecure randomness
            if 'random.random()' in line or 'Math.random()' in line:
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "Weak Random Number Generation",
                    "severity": "MEDIUM",
                    "description": "Using weak random number generator for security-sensitive operations",
                    "category": "Logic Flaw",
                    "recommendation": "Use secrets module (Python) or crypto.randomBytes (Node.js)"
                })
            
            # Integer overflow potential
            if any(op in line for op in ['* 1000000', '** 10', '<< 30']):
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "Potential Integer Overflow",
                    "severity": "LOW",
                    "description": "Large arithmetic operations may cause integer overflow",
                    "category": "Logic Flaw"
                })
            
            # Unvalidated redirects
            if 'redirect(' in line and 'request.' in line:
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "Unvalidated Redirect",
                    "severity": "HIGH",
                    "description": "Redirect using user input without validation",
                    "category": "Logic Flaw"
                })
        
        return issues
    
    def _check_code_quality(self, code: str, filepath: str) -> List[Dict]:
        """Check code quality and maintainability."""
        issues = []
        lines = code.split('\n')
        
        # Check function complexity
        for i, line in enumerate(lines, 1):
            # Too many nested blocks
            indent_level = len(line) - len(line.lstrip())
            if indent_level > 24:  # More than 6 levels of indentation
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "High Cyclomatic Complexity",
                    "severity": "LOW",
                    "description": "Deeply nested code reduces maintainability",
                    "category": "Code Quality",
                    "recommendation": "Refactor into smaller functions"
                })
            
            # Hardcoded credentials patterns
            if any(pattern in line.lower() for pattern in ['password = "', 'api_key = "', 'secret = "']):
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "Hardcoded Credentials",
                    "severity": "CRITICAL",
                    "description": "Credentials hardcoded in source code",
                    "category": "Security Best Practice"
                })
            
            # TODO/FIXME comments
            if 'TODO' in line or 'FIXME' in line:
                issues.append({
                    "file": filepath,
                    "line": str(i),
                    "vulnerability": "Incomplete Implementation",
                    "severity": "LOW",
                    "description": "Code contains TODO/FIXME markers indicating incomplete work",
                    "category": "Code Quality"
                })
        
        return issues
    
    def _is_critical_file(self, filepath: str) -> bool:
        """Check if file is critical (auth, payment, etc)."""
        critical_keywords = ['auth', 'login', 'payment', 'admin', 'security', 'crypto', 'password']
        filepath_lower = filepath.lower()
        return any(keyword in filepath_lower for keyword in critical_keywords)
    
    def _ai_deep_analysis(self, code: str, filepath: str) -> List[Dict]:
        """Perform deep AI analysis on critical files."""
        try:
            prompt = f"""Analyze this code for security vulnerabilities, logic flaws, and best practice violations:

File: {filepath}

Code:
{code[:3000]}  # Limit to first 3000 chars

Identify:
1. Logic flaws and business logic vulnerabilities
2. Security best practice violations
3. Potential race conditions or timing issues
4. Input validation issues
5. Error handling problems

Format: Return JSON array with: {{"line": "X", "issue": "description", "severity": "HIGH/MEDIUM/LOW", "recommendation": "fix"}}
"""
            
            response = self.ai_client.generate(prompt)
            
            # Parse AI response and convert to issues
            # This is a simplified version - you'd want more robust parsing
            issues = []
            if "logic flaw" in response.lower() or "vulnerability" in response.lower():
                issues.append({
                    "file": filepath,
                    "line": "1",
                    "vulnerability": "AI-Detected Security Issue",
                    "severity": "MEDIUM",
                    "description": response[:500],
                    "category": "AI Code Review"
                })
            
            return issues
            
        except Exception as e:
            return []
