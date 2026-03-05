# Contributing to AI Security Copilot

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/ai-security-copilot.git`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes
6. Commit: `git commit -m "Add your feature"`
7. Push: `git push origin feature/your-feature-name`
8. Create a Pull Request

## Development Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black flake8 mypy

# Run tests
pytest

# Format code
black .

# Lint code
flake8 .
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for all functions and classes
- Keep functions focused and small
- Use meaningful variable names

### Example

```python
def scan_project(target_path: str, timeout: int = 300) -> List[Dict]:
    """
    Scan a project for vulnerabilities.
    
    Args:
        target_path: Path to the project directory
        timeout: Scanner timeout in seconds
        
    Returns:
        List of vulnerability dictionaries
        
    Raises:
        ValueError: If target_path doesn't exist
    """
    # Implementation
    pass
```

## Project Structure

```
ai-security-copilot/
├── scanner/           # Scanner implementations
├── ai_engine/         # AI integration
├── parser/            # Result parsing
├── risk_engine/       # Risk calculation
├── dashboard/         # Web UI
├── utils/             # Utilities
└── tests/             # Test files (to be added)
```

## Adding a New Scanner

1. Create a new file in `scanner/` directory
2. Implement the scanner class:

```python
class NewScanner:
    def __init__(self, target_path: str):
        self.target_path = target_path
    
    def scan(self) -> List[Dict]:
        """Run scan and return normalized results."""
        # Implementation
        pass
    
    def _parse_results(self, data: Dict) -> List[Dict]:
        """Parse scanner output to standard format."""
        # Implementation
        pass
```

3. Add to `scanner/__init__.py`
4. Update documentation

## Standard Vulnerability Format

All scanners must return vulnerabilities in this format:

```python
{
    "file": str,           # File path
    "line": int,           # Line number
    "vulnerability": str,  # Vulnerability type
    "severity": str,       # CRITICAL, HIGH, MEDIUM, LOW
    "tool": str,           # Scanner name
    "description": str,    # Description
    "code": str            # Code snippet (optional)
}
```

## Adding AI Features

1. Create new methods in `ai_engine/`
2. Use the OllamaClient for LLM communication
3. Handle errors gracefully
4. Add timeout handling

Example:

```python
from .ollama_client import OllamaClient

class NewAIFeature:
    def __init__(self, model: str = "llama3"):
        self.client = OllamaClient(model=model)
    
    def analyze(self, data: Dict) -> str:
        prompt = self._build_prompt(data)
        response = self.client.generate(prompt)
        return response if response else "Analysis failed"
```

## Testing

### Writing Tests

Create test files in `tests/` directory:

```python
import pytest
from scanner import BanditScanner

def test_bandit_scanner():
    scanner = BanditScanner("test_data/")
    results = scanner.scan()
    assert isinstance(results, list)

def test_vulnerability_format():
    scanner = BanditScanner("test_data/")
    results = scanner.scan()
    
    if results:
        vuln = results[0]
        assert "file" in vuln
        assert "severity" in vuln
        assert "vulnerability" in vuln
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test
pytest tests/test_scanner.py
```

## Documentation

- Update README.md for major features
- Update USAGE.md for new usage patterns
- Add docstrings to all new functions
- Include examples in docstrings

## Pull Request Guidelines

### Before Submitting

- [ ] Code follows project style
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No unnecessary dependencies added
- [ ] Commit messages are clear

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/updated
```

## Feature Requests

We welcome feature requests! Please:

1. Check existing issues first
2. Provide clear use case
3. Explain expected behavior
4. Consider implementation complexity

### Priority Areas

- Additional scanner integrations
- More AI prompt templates
- PDF report generation
- CI/CD pipeline examples
- Support for more languages
- Performance optimizations

## Bug Reports

When reporting bugs, include:

1. **Description**: Clear description of the bug
2. **Steps to Reproduce**: Detailed steps
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**: OS, Python version, dependencies
6. **Logs**: Relevant error messages

### Bug Report Template

```markdown
## Bug Description
Clear description

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: Windows 10
- Python: 3.10.5
- Bandit: 1.7.5
- Semgrep: 1.45.0

## Error Logs
```
Paste error logs here
```
```

## Code Review Process

1. Maintainer reviews PR
2. Feedback provided if needed
3. Changes requested or approved
4. PR merged after approval

## Community Guidelines

- Be respectful and inclusive
- Help others learn
- Provide constructive feedback
- Follow code of conduct

## Questions?

- Open an issue for questions
- Check existing documentation
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to AI Security Copilot! 🛡️
