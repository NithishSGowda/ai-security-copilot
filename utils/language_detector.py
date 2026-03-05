"""Language and framework detector for projects."""
import os
from typing import List, Dict


class LanguageDetector:
    """Detect programming languages and frameworks in a project."""
    
    LANGUAGE_PATTERNS = {
        'python': ['.py'],
        'javascript': ['.js', '.jsx', '.mjs'],
        'typescript': ['.ts', '.tsx'],
        'go': ['.go'],
        'ruby': ['.rb'],
        'php': ['.php'],
        'java': ['.java'],
        'rust': ['.rs'],
        'csharp': ['.cs']
    }
    
    FRAMEWORK_INDICATORS = {
        'django': ['manage.py', 'settings.py', 'wsgi.py'],
        'flask': ['app.py', 'requirements.txt'],
        'fastapi': ['main.py', 'requirements.txt'],
        'spring': ['pom.xml', 'build.gradle'],
        'rails': ['Gemfile', 'config/routes.rb'],
        'express': ['package.json', 'app.js'],
        'react': ['package.json', 'src/App.jsx'],
        'vue': ['package.json', 'vue.config.js'],
        'laravel': ['composer.json', 'artisan']
    }
    
    def __init__(self, target_path: str):
        self.target_path = target_path
    
    def detect(self) -> Dict[str, any]:
        """Detect languages and frameworks."""
        languages = self._detect_languages()
        frameworks = self._detect_frameworks()
        
        return {
            'languages': languages,
            'frameworks': frameworks,
            'primary_language': self._get_primary_language(languages)
        }
    
    def _detect_languages(self) -> Dict[str, int]:
        """Count files by language."""
        language_counts = {lang: 0 for lang in self.LANGUAGE_PATTERNS.keys()}
        
        for root, dirs, files in os.walk(self.target_path):
            dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', 'venv', '__pycache__']]
            
            for file in files:
                for lang, extensions in self.LANGUAGE_PATTERNS.items():
                    if any(file.endswith(ext) for ext in extensions):
                        language_counts[lang] += 1
        
        # Return only languages with files
        return {lang: count for lang, count in language_counts.items() if count > 0}
    
    def _detect_frameworks(self) -> List[str]:
        """Detect frameworks used in project."""
        detected_frameworks = []
        
        for framework, indicators in self.FRAMEWORK_INDICATORS.items():
            if self._has_framework_indicators(indicators):
                detected_frameworks.append(framework)
        
        return detected_frameworks
    
    def _has_framework_indicators(self, indicators: List[str]) -> bool:
        """Check if framework indicators exist."""
        for root, dirs, files in os.walk(self.target_path):
            for indicator in indicators:
                if '/' in indicator:
                    # Check for path
                    full_path = os.path.join(self.target_path, indicator)
                    if os.path.exists(full_path):
                        return True
                else:
                    # Check for file
                    if indicator in files:
                        return True
        return False
    
    def _get_primary_language(self, languages: Dict[str, int]) -> str:
        """Get primary language by file count."""
        if not languages:
            return 'unknown'
        return max(languages.items(), key=lambda x: x[1])[0]
    
    def get_recommended_scanners(self) -> List[str]:
        """Get recommended scanners based on detected languages."""
        detection = self.detect()
        scanners = ['Semgrep', 'Trivy', 'Secrets']  # Always run these
        
        languages = detection['languages']
        frameworks = detection['frameworks']
        
        if 'python' in languages:
            scanners.append('Bandit')
            if any(fw in frameworks for fw in ['django', 'flask', 'fastapi']):
                scanners.append('AI-Review')
        
        if 'go' in languages:
            scanners.append('GoSec')
        
        if 'ruby' in languages:
            scanners.append('Brakeman')
        
        if 'php' in languages:
            scanners.append('PHP-Security')
        
        if any(lang in languages for lang in ['javascript', 'typescript']):
            scanners.append('AI-Review')
        
        return scanners
