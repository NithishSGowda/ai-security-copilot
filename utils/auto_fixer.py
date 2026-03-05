"""Auto-fix module for automatically patching vulnerabilities."""
import os
import shutil
from typing import Dict, List, Optional
from datetime import datetime


class AutoFixer:
    """Automatically fixes vulnerabilities in code."""
    
    def __init__(self, backup_dir: str = "backups"):
        self.backup_dir = backup_dir
        os.makedirs(backup_dir, exist_ok=True)
    
    def fix_vulnerability(self, vuln: Dict, ai_patch: str) -> Dict:
        """
        Apply AI-generated patch to fix vulnerability.
        
        Args:
            vuln: Vulnerability dictionary
            ai_patch: AI-generated secure code
            
        Returns:
            Result dictionary with status
        """
        file_path = vuln.get("file", "")
        line_num = vuln.get("line", 0)
        
        if not os.path.exists(file_path):
            return {"success": False, "error": "File not found"}
        
        try:
            # Backup original file
            backup_path = self._backup_file(file_path)
            
            # Read file
            with open(file_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            # Apply fix (simple line replacement)
            if 0 < line_num <= len(lines):
                original_line = lines[line_num - 1]
                lines[line_num - 1] = ai_patch + "\n"
                
                # Write fixed file
                with open(file_path, "w", encoding="utf-8") as f:
                    f.writelines(lines)
                
                return {
                    "success": True,
                    "file": file_path,
                    "backup": backup_path,
                    "original": original_line.strip(),
                    "fixed": ai_patch.strip()
                }
            else:
                return {"success": False, "error": "Invalid line number"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def fix_all(self, vulnerabilities: List[Dict], ai_client) -> List[Dict]:
        """
        Fix all vulnerabilities automatically.
        
        Args:
            vulnerabilities: List of vulnerabilities
            ai_client: AI client for generating patches
            
        Returns:
            List of fix results
        """
        results = []
        
        for vuln in vulnerabilities:
            # Skip if no code snippet
            if not vuln.get("code"):
                continue
            
            # Generate patch
            patch = self._generate_patch(vuln, ai_client)
            if not patch:
                continue
            
            # Apply fix
            result = self.fix_vulnerability(vuln, patch)
            result["vulnerability"] = vuln.get("vulnerability")
            results.append(result)
        
        return results
    
    def _backup_file(self, file_path: str) -> str:
        """Create backup of file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.basename(file_path)
        backup_path = os.path.join(self.backup_dir, f"{filename}.{timestamp}.bak")
        
        shutil.copy2(file_path, backup_path)
        return backup_path
    
    def _generate_patch(self, vuln: Dict, ai_client) -> Optional[str]:
        """Generate secure code patch using AI."""
        code = vuln.get("code", "")
        
        prompt = f"""Fix this security vulnerability. Return ONLY the corrected line of code, nothing else.

Vulnerability: {vuln.get('vulnerability')}
Issue: {vuln.get('description')}

Vulnerable code:
{code}

Return only the fixed code line:"""
        
        try:
            patch = ai_client.generate(prompt)
            # Extract just the code (remove explanations)
            if patch and "```" in patch:
                patch = patch.split("```")[1].strip()
                if patch.startswith("python"):
                    patch = "\n".join(patch.split("\n")[1:])
            return patch.strip() if patch else None
        except:
            return None
    
    def rollback(self, backup_path: str, original_path: str) -> bool:
        """Rollback to backup file."""
        try:
            shutil.copy2(backup_path, original_path)
            return True
        except:
            return False
