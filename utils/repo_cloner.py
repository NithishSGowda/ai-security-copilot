"""Repository cloner utility."""
import subprocess
import os
import tempfile
from typing import Optional


class RepoCloner:
    """Clones Git repositories for scanning."""
    
    @staticmethod
    def clone(repo_url: str, target_dir: Optional[str] = None) -> Optional[str]:
        """
        Clone a Git repository.
        
        Args:
            repo_url: GitHub repository URL
            target_dir: Target directory (creates temp if None)
            
        Returns:
            Path to cloned repository or None if failed
        """
        try:
            if target_dir is None:
                target_dir = tempfile.mkdtemp(prefix="security_scan_")
            
            cmd = ["git", "clone", "--depth", "1", repo_url, target_dir]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode == 0 and os.path.exists(target_dir):
                print(f"Repository cloned to: {target_dir}")
                return target_dir
            else:
                print(f"Clone failed: {result.stderr}")
                return None
                
        except subprocess.TimeoutExpired:
            print("Git clone timed out")
            return None
        except FileNotFoundError:
            print("Git not found. Install Git for Windows from: https://git-scm.com/")
            return None
        except Exception as e:
            print(f"Clone error: {e}")
            return None
    
    @staticmethod
    def is_git_repo(path: str) -> bool:
        """Check if path is a git repository."""
        git_dir = os.path.join(path, ".git")
        return os.path.exists(git_dir)
