# Usage Guide - AI Security Copilot

## Quick Start

### 1. First Time Setup

```bash
# Run the setup script
setup.bat

# Or manually:
pip install -r requirements.txt
```

### 2. Start Ollama

```bash
# Start the Ollama server
ollama serve

# In another terminal, pull a model
ollama pull llama3
```

### 3. Run Your First Scan

```bash
# Test with the sample vulnerable file
python main.py --path sample_vulnerable.py

# Or test with your own project
python main.py --path C:\path\to\your\project
```

## CLI Usage Examples

### Basic Scanning

```bash
# Scan a local directory
python main.py --path ./my_project

# Scan a GitHub repository
python main.py --repo https://github.com/username/repo

# Scan with custom output location
python main.py --path ./my_project --output ./custom_results.json
```

### AI-Enhanced Scanning

```bash
# Enable AI explanations
python main.py --path ./my_project --ai-explain

# Use a different AI model
python main.py --path ./my_project --ai-explain --model mistral

# Full scan with AI on a GitHub repo
python main.py --repo https://github.com/user/repo --ai-explain --model codellama
```

## Dashboard Usage

### Starting the Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open at `http://localhost:8501`

### Dashboard Features

#### 1. Scanning Projects

**Local Path:**
1. Select "Local Path" in sidebar
2. Enter the full path to your project
3. Choose AI model (llama3, mistral, codellama)
4. Click "Start Scan"

**GitHub Repository:**
1. Select "GitHub Repository" in sidebar
2. Enter repository URL (e.g., https://github.com/user/repo)
3. Choose AI model
4. Click "Start Scan"

#### 2. Viewing Results

After scanning:
- **Metrics**: View total vulnerabilities, risk score, and risk level
- **Charts**: See severity distribution and tool breakdown
- **Table**: Browse all vulnerabilities with filtering options

#### 3. AI Analysis

1. Select a vulnerability from the dropdown
2. Click "Generate AI Explanation"
3. View detailed explanation
4. Click "Generate Secure Patch" for fix suggestions

#### 4. Exporting Results

- **JSON Export**: Click "Export JSON" to save full results
- **CSV Download**: Click "Download CSV" for spreadsheet format

## Understanding Results

### Vulnerability Structure

Each vulnerability contains:

```json
{
  "file": "path/to/file.py",
  "line": 42,
  "vulnerability": "SQL Injection",
  "severity": "HIGH",
  "tool": "Semgrep",
  "description": "User input used directly in SQL query",
  "code": "query = f'SELECT * FROM users WHERE id={user_id}'"
}
```

### Severity Levels

- **CRITICAL**: Immediate action required, severe security risk
- **HIGH**: Fix soon, significant security risk
- **MEDIUM**: Should be addressed, moderate risk
- **LOW**: Minor issue, low risk

### Risk Scores

| Score | Level | Action |
|-------|-------|--------|
| 0 | SECURE | No issues found |
| 1-9 | LOW | Monitor and plan fixes |
| 10-29 | MEDIUM | Schedule fixes |
| 30-69 | HIGH | Fix within days |
| 70+ | CRITICAL | Fix immediately |

## Scanner Details

### Bandit

**What it scans:**
- Python security issues
- Common vulnerabilities (SQL injection, command injection)
- Hardcoded credentials
- Weak cryptography

**Configuration:**
- Timeout: 300 seconds
- Format: JSON
- Recursive scanning enabled

### Semgrep

**What it scans:**
- Static code analysis
- Pattern-based vulnerability detection
- Multiple languages supported
- OWASP Top 10 coverage

**Configuration:**
- Config: Auto (uses Semgrep registry)
- Format: JSON
- Timeout: 300 seconds

### Trivy

**What it scans:**
- Dependency vulnerabilities
- Known CVEs in packages
- requirements.txt, package.json, etc.
- License issues

**Configuration:**
- Scan type: Filesystem
- Format: JSON
- Timeout: 300 seconds

## AI Integration

### How It Works

1. **Vulnerability Selection**: Choose a vulnerability to analyze
2. **Prompt Generation**: System creates a detailed prompt with:
   - Vulnerability type
   - Code snippet
   - Context information
3. **LLM Processing**: Ollama processes the prompt locally
4. **Response Parsing**: AI response is formatted and displayed

### Prompt Template

```
You are a cybersecurity expert. Analyze this vulnerability:

Vulnerability: [TYPE]
Severity: [LEVEL]
File: [PATH]
Line: [NUMBER]
Description: [DETAILS]

Code snippet:
[CODE]

Provide:
1. EXPLANATION: What is this vulnerability?
2. SECURITY IMPACT: What are the risks?
3. MITIGATION: How to fix it?
4. SECURE CODE: Provide a corrected version
```

### Supported Models

- **llama3**: Best overall performance, recommended
- **mistral**: Fast, good for quick analysis
- **codellama**: Specialized for code, best for patches

### Switching Models

```bash
# CLI
python main.py --path ./project --model mistral

# Dashboard: Use the dropdown in sidebar
```

## Advanced Usage

### Filtering Results

**By Severity:**
```python
from parser import ResultParser

parser = ResultParser()
# ... load results ...
critical = parser.get_by_severity("CRITICAL")
```

**By File:**
```python
vulns = parser.get_by_file("login.py")
```

### Custom Risk Weights

Edit `risk_engine/risk_calculator.py`:

```python
SEVERITY_WEIGHTS = {
    "CRITICAL": 15,  # Increase weight
    "HIGH": 10,
    "MEDIUM": 5,
    "LOW": 1
}
```

### Batch Scanning

Create a script to scan multiple projects:

```python
import os
from scanner import BanditScanner
from parser import ResultParser

projects = ["project1", "project2", "project3"]

for project in projects:
    scanner = BanditScanner(project)
    results = scanner.scan()
    # Process results...
```

## Troubleshooting

### Common Issues

**1. "Bandit not found"**
```bash
pip install bandit
```

**2. "Cannot connect to Ollama"**
```bash
# Start Ollama
ollama serve

# Verify it's running
curl http://localhost:11434/api/tags
```

**3. "Trivy not found"**
- Install from: https://aquasecurity.github.io/trivy/
- Add to PATH

**4. "Git clone failed"**
- Install Git: https://git-scm.com/
- Check repository URL
- Verify network connection

**5. Dashboard won't start**
```bash
# Reinstall Streamlit
pip install --upgrade streamlit

# Check port availability
netstat -an | findstr 8501
```

### Performance Tips

**Large Projects:**
- Increase scanner timeouts in code
- Scan specific directories instead of entire project
- Use filters to focus on critical files

**Slow AI Analysis:**
- Use faster models (mistral)
- Analyze fewer vulnerabilities
- Ensure Ollama has sufficient resources

## Integration with CI/CD

### GitHub Actions Example

```yaml
name: Security Scan

on: [push, pull_request]

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          
      - name: Run security scan
        run: |
          python main.py --path . --output results.json
          
      - name: Upload results
        uses: actions/upload-artifact@v2
        with:
          name: security-results
          path: results.json
```

## Best Practices

1. **Regular Scanning**: Scan code before commits
2. **Prioritize Critical**: Fix CRITICAL and HIGH first
3. **Review AI Suggestions**: Always verify AI-generated patches
4. **Track Progress**: Export results to track improvements
5. **Educate Team**: Share vulnerability explanations with developers

## Getting Help

- Check README.md for installation issues
- Review this guide for usage questions
- Check scanner documentation for specific tool issues
- Verify Ollama is running for AI features

## Next Steps

1. Scan your first project
2. Review the vulnerabilities found
3. Use AI to understand critical issues
4. Apply suggested fixes
5. Re-scan to verify fixes
6. Integrate into your development workflow
