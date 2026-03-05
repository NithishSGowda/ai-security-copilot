# Quick Reference Card - AI Security Copilot

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Or use setup script
setup.bat
```

## Ollama Setup

```bash
# Start Ollama
ollama serve

# Pull a model
ollama pull llama3
```

## CLI Commands

### Basic Scanning
```bash
# Scan local project
python main.py --path ./my_project

# Scan GitHub repo
python main.py --repo https://github.com/user/repo

# Scan with AI explanations
python main.py --path ./my_project --ai-explain

# Use different model
python main.py --path ./my_project --ai-explain --model mistral

# Custom output
python main.py --path ./my_project --output ./results.json
```

### Quick Test
```bash
# Test with sample file
python main.py --path sample_vulnerable.py

# Or use test script
test.bat
```

## Dashboard

```bash
# Start dashboard
streamlit run dashboard/app.py

# Access at: http://localhost:8501
```

## Programmatic Usage

```python
from scanner import BanditScanner
from parser import ResultParser
from risk_engine import RiskCalculator

# Scan project
scanner = BanditScanner("./my_project")
results = scanner.scan()

# Parse results
parser = ResultParser()
parser.add_results(results, "Bandit")

# Calculate risk
risk_calc = RiskCalculator(parser.get_all())
risk_data = risk_calc.calculate_score()

print(f"Risk Score: {risk_data['risk_score']}")
print(f"Risk Level: {risk_data['risk_level']}")
```

## Severity Levels

| Level    | Score | Action           |
|----------|-------|------------------|
| CRITICAL | 10    | Fix immediately  |
| HIGH     | 7     | Fix within days  |
| MEDIUM   | 4     | Schedule fix     |
| LOW      | 1     | Monitor          |

## Risk Levels

| Score  | Level    |
|--------|----------|
| 0      | SECURE   |
| 1-9    | LOW      |
| 10-29  | MEDIUM   |
| 30-69  | HIGH     |
| 70+    | CRITICAL |

## Scanners

### Bandit
- **Purpose**: Python security issues
- **Detects**: SQL injection, command injection, hardcoded secrets
- **Format**: JSON

### Semgrep
- **Purpose**: Static code analysis
- **Detects**: OWASP Top 10, pattern-based vulnerabilities
- **Format**: JSON

### Trivy
- **Purpose**: Dependency vulnerabilities
- **Detects**: Known CVEs in packages
- **Format**: JSON

## AI Models

| Model     | Best For              | Speed  |
|-----------|-----------------------|--------|
| llama3    | Overall (recommended) | Medium |
| mistral   | Quick analysis        | Fast   |
| codellama | Code patches          | Medium |

## Common Issues

### "Bandit not found"
```bash
pip install bandit
```

### "Cannot connect to Ollama"
```bash
ollama serve
```

### "Trivy not found"
Install from: https://aquasecurity.github.io/trivy/

### "Git not found"
Install from: https://git-scm.com/

## File Locations

- **Results**: `reports/scan_results.json`
- **Config**: `config.ini`
- **Sample**: `sample_vulnerable.py`
- **Example**: `example.py`

## Dashboard Features

- 📊 Real-time scanning
- 📈 Interactive charts
- 🤖 AI analysis
- 💾 Export (JSON/CSV)
- 🔍 Filter vulnerabilities
- 🩹 Generate patches

## Export Formats

### JSON
```bash
python main.py --path ./project --output results.json
```

### CSV (Dashboard only)
Click "Download CSV" button in dashboard

## Integration

### GitHub Actions
```yaml
- name: Security Scan
  run: python main.py --path . --output results.json
```

### Pre-commit Hook
```bash
#!/bin/bash
python main.py --path . --output scan.json
```

## Tips

1. **Start with sample**: Test with `sample_vulnerable.py`
2. **Use AI selectively**: Enable for critical issues only
3. **Filter results**: Focus on HIGH and CRITICAL first
4. **Regular scans**: Integrate into CI/CD
5. **Track progress**: Export and compare results

## Resources

- **README**: Full documentation
- **USAGE**: Detailed usage guide
- **CONTRIBUTING**: Contribution guidelines
- **CHANGELOG**: Version history
- **Example**: Programmatic usage examples

## Support

- Check documentation first
- Review troubleshooting section
- Verify all dependencies installed
- Ensure Ollama is running for AI features

---

**Quick Start**: `setup.bat` → `ollama serve` → `python main.py --path sample_vulnerable.py`
