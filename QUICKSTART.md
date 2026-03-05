# 🚀 Quick Start Guide - AI Security Copilot

## 5-Minute Setup

### Step 1: Install Python Dependencies (1 min)
```bash
pip install -r requirements.txt
```

### Step 2: Setup AI Backend (2 min)

**Option A: Groq (Recommended - Free)**
```bash
# Get free API key from: https://console.groq.com/
export GROQ_API_KEY="your_key_here"
```

**Option B: OpenAI (Paid)**
```bash
export OPENAI_API_KEY="your_key_here"
```

**Option C: Ollama (Local - Free)**
```bash
# Install from: https://ollama.ai/
ollama pull llama3
ollama serve
```

### Step 3: Run Your First Scan (2 min)
```bash
streamlit run dashboard/app.py
```

Then:
1. Enter your project path (e.g., `C:\Users\YourName\my-project`)
2. Click "🔍 Start Scan"
3. Wait for results (1-2 minutes)
4. Review vulnerabilities and AI analysis

## 🎯 What You Get

### Immediate Results:
- ✅ **Secrets Detection** - API keys, passwords, tokens
- ✅ **Code Vulnerabilities** - SQL injection, XSS, etc.
- ✅ **Dependency Issues** - Known CVEs in packages
- ✅ **Code Quality** - Logic flaws, complexity issues
- ✅ **AI Analysis** - Plain-language explanations

### Example Output:
```
✅ Scan complete! Found 12 vulnerabilities

Detected: python, javascript
Frameworks: django, react

Results:
- 3 CRITICAL (secrets, SQL injection)
- 4 HIGH (XSS, hardcoded credentials)
- 3 MEDIUM (code quality)
- 2 LOW (minor issues)

Risk Score: 45 (HIGH)
```

## 📊 Dashboard Features

### Main View:
- **Metrics**: Total vulnerabilities, risk score, critical issues
- **Charts**: Severity distribution, scanner breakdown
- **Table**: Filterable vulnerability list

### AI Analysis:
1. Select a vulnerability
2. Click "Generate AI Explanation"
3. Get detailed explanation and fix
4. Click "Generate Secure Patch" for code fix

### Export Options:
- 💾 JSON export
- 📄 PDF report with AI analysis
- 📥 CSV download

## 🔧 Optional: Install Language-Specific Scanners

### For Go Projects:
```bash
go install github.com/securego/gosec/v2/cmd/gosec@latest
```

### For Ruby/Rails Projects:
```bash
gem install brakeman
```

### For Enhanced Secrets Detection:
```bash
# macOS
brew install gitleaks

# Linux
wget https://github.com/gitleaks/gitleaks/releases/download/v8.18.0/gitleaks_8.18.0_linux_x64.tar.gz
tar -xzf gitleaks_8.18.0_linux_x64.tar.gz
sudo mv gitleaks /usr/local/bin/

# Windows
# Download from: https://github.com/gitleaks/gitleaks/releases
```

## 🎓 Common Use Cases

### Use Case 1: Quick Security Check
```bash
# Scan your project
streamlit run dashboard/app.py
# Enter path, click scan, review CRITICAL issues
```

### Use Case 2: Pre-Commit Scan
```bash
# Scan before committing
python main.py --path . --output scan_results.json
# Review results, fix issues, commit
```

### Use Case 3: CI/CD Integration
```yaml
# Add to .github/workflows/security-scan.yml
- name: Security Scan
  run: python main.py --path . --output results.json
```

### Use Case 4: Team Code Review
```bash
# Generate PDF report
# In dashboard: Click "Generate PDF Report"
# Share PDF with team for review
```

## 🐛 Troubleshooting

### Issue: "No AI backend available"
**Solution:** Set up an AI backend (see Step 2 above)

### Issue: "Trivy not found"
**Solution:** Install Trivy from https://aquasecurity.github.io/trivy/

### Issue: "Permission denied"
**Solution:** Run with appropriate permissions or use virtual environment

### Issue: Scan takes too long
**Solution:** 
- Exclude large directories (node_modules, venv)
- Scan specific subdirectories
- Use faster AI backend (Groq)

## 📚 Next Steps

1. **Read Documentation**:
   - [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md) - Detailed feature guide
   - [AI_SETUP.md](AI_SETUP.md) - AI backend configuration
   - [README.md](README.md) - Complete documentation

2. **Customize**:
   - Add custom secret patterns
   - Configure scanner options
   - Set up CI/CD integration

3. **Integrate**:
   - Add to GitHub Actions
   - Set up scheduled scans
   - Configure notifications

## 💡 Pro Tips

1. **Start with Groq** - Free, fast, no setup hassle
2. **Scan regularly** - Catch issues early
3. **Fix CRITICAL first** - Prioritize by severity
4. **Use AI explanations** - Learn from vulnerabilities
5. **Export reports** - Track progress over time

## 🎉 You're Ready!

You now have a production-ready security scanner that:
- ✅ Supports 7+ programming languages
- ✅ Detects 12+ types of secrets
- ✅ Performs AI-powered code review
- ✅ Generates comprehensive reports
- ✅ Integrates with CI/CD pipelines

**Happy Scanning! 🛡️**

---

**Need Help?**
- Check [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md) for detailed docs
- Review [Troubleshooting](#-troubleshooting) section
- Open an issue on GitHub
