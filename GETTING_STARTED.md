# Getting Started with AI Security Copilot

Welcome! This guide will help you get up and running in 5 minutes.

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] Windows 10/11
- [ ] Python 3.10 or higher
- [ ] Internet connection (for initial setup)
- [ ] Administrator privileges (for installations)

## 🚀 5-Minute Quick Start

### Step 1: Install Python Dependencies (1 minute)

Open Command Prompt in the project directory and run:

```bash
setup.bat
```

Or manually:

```bash
pip install -r requirements.txt
```

**Expected output**: All packages installed successfully

### Step 2: Install Trivy (2 minutes)

**Option A - Using Chocolatey (Recommended):**
```bash
choco install trivy
```

**Option B - Manual Download:**
1. Visit: https://aquasecurity.github.io/trivy/latest/getting-started/installation/
2. Download Windows binary
3. Add to PATH

**Verify installation:**
```bash
trivy --version
```

### Step 3: Install Ollama (2 minutes)

1. Download from: https://ollama.ai/
2. Run the installer
3. Ollama will start automatically

**Pull a model:**
```bash
ollama pull llama3
```

This will download ~4GB. Wait for completion.

**Verify installation:**
```bash
ollama list
```

You should see `llama3` in the list.

### Step 4: Run Your First Scan (30 seconds)

```bash
python main.py --path sample_vulnerable.py
```

**Expected output:**
```
============================================================
AI Security Copilot - Vulnerability Scanner
============================================================

Target: sample_vulnerable.py

[1/3] Running Bandit scanner...
  Found 7 issues

[2/3] Running Semgrep scanner...
  Found 0 issues

[3/3] Running Trivy scanner...
  Found 0 issues

============================================================
SCAN SUMMARY
============================================================
Total Vulnerabilities: 7
Risk Score: 35
Risk Level: HIGH

By Severity:
  HIGH: 5
  MEDIUM: 2

Results exported to: reports/scan_results.json
```

🎉 **Congratulations!** You've completed your first security scan!

## 🎨 Try the Dashboard

Launch the interactive dashboard:

```bash
streamlit run dashboard/app.py
```

Your browser will open to `http://localhost:8501`

### Dashboard Quick Tour

1. **Sidebar**: Configure scan settings
2. **Metrics**: View vulnerability counts and risk score
3. **Charts**: Visualize severity distribution
4. **Table**: Browse all vulnerabilities
5. **AI Analysis**: Get explanations for specific issues

## 🧪 Test with AI Explanations

Run a scan with AI-powered explanations:

```bash
python main.py --path sample_vulnerable.py --ai-explain
```

**Note**: Ensure Ollama is running (`ollama serve`)

## 📁 Scan Your Own Project

```bash
python main.py --path C:\path\to\your\project
```

Or scan a GitHub repository:

```bash
python main.py --repo https://github.com/username/repository
```

## 🔍 Understanding Your Results

### Vulnerability Table

Each vulnerability shows:
- **File**: Where the issue is located
- **Line**: Exact line number
- **Vulnerability**: Type of security issue
- **Severity**: CRITICAL, HIGH, MEDIUM, or LOW
- **Tool**: Which scanner found it
- **Description**: What the issue is

### Risk Score

Your project gets a risk score based on:
- Number of vulnerabilities
- Severity of each issue
- Weighted scoring system

**Risk Levels:**
- 🟢 **SECURE** (0): No issues
- 🟡 **LOW** (1-9): Minor issues
- 🟠 **MEDIUM** (10-29): Moderate issues
- 🔴 **HIGH** (30-69): Serious issues
- ⚫ **CRITICAL** (70+): Severe issues

### What to Fix First

1. **CRITICAL** severity issues - Fix immediately
2. **HIGH** severity issues - Fix within days
3. **MEDIUM** severity issues - Schedule for next sprint
4. **LOW** severity issues - Fix when convenient

## 🤖 Using AI Features

### Get Explanations

1. Run scan with `--ai-explain` flag
2. Or use dashboard's "Generate AI Explanation" button
3. AI will explain:
   - What the vulnerability is
   - Why it's dangerous
   - How to fix it
   - Secure code example

### Generate Patches

In the dashboard:
1. Select a vulnerability
2. Click "Generate AI Explanation"
3. Click "Generate Secure Patch"
4. Review and apply the suggested fix

**Important**: Always review AI suggestions before applying!

## 📊 Export Results

### JSON Export (CLI)
```bash
python main.py --path ./project --output my_results.json
```

### CSV Export (Dashboard)
1. Click "Download CSV" button
2. Open in Excel or Google Sheets

## 🔧 Common First-Time Issues

### Issue: "Bandit not found"
**Solution:**
```bash
pip install bandit
```

### Issue: "Cannot connect to Ollama"
**Solution:**
```bash
# Start Ollama server
ollama serve
```

### Issue: "Trivy not found"
**Solution:**
- Install Trivy from: https://aquasecurity.github.io/trivy/
- Ensure it's in your PATH

### Issue: "Git not found" (when cloning repos)
**Solution:**
- Install Git from: https://git-scm.com/
- Restart Command Prompt after installation

### Issue: Dashboard won't start
**Solution:**
```bash
pip install --upgrade streamlit
```

## 📚 Next Steps

Now that you're set up, explore these features:

1. **Scan Multiple Projects**: Create a batch script
2. **Integrate with CI/CD**: Add to your pipeline
3. **Customize Risk Weights**: Edit `risk_engine/risk_calculator.py`
4. **Try Different AI Models**: Use `--model mistral` or `--model codellama`
5. **Explore the Code**: Check out `example.py` for programmatic usage

## 📖 Learn More

- **README.md**: Full project documentation
- **USAGE.md**: Detailed usage guide
- **QUICKREF.md**: Quick command reference
- **CONTRIBUTING.md**: How to contribute
- **example.py**: Code examples

## 💡 Pro Tips

1. **Regular Scans**: Scan before every commit
2. **Focus on Critical**: Fix high-severity issues first
3. **Use AI Wisely**: Enable for complex vulnerabilities
4. **Track Progress**: Export results to track improvements
5. **Learn from AI**: Read explanations to improve security knowledge

## 🆘 Getting Help

If you encounter issues:

1. Check the **Troubleshooting** section in README.md
2. Review **USAGE.md** for detailed instructions
3. Verify all prerequisites are installed
4. Check that Ollama is running for AI features
5. Try the sample file first: `sample_vulnerable.py`

## ✅ Verification Checklist

Before scanning your projects, verify:

- [ ] Python dependencies installed
- [ ] Trivy installed and in PATH
- [ ] Ollama installed and running
- [ ] Model downloaded (llama3)
- [ ] Sample scan completed successfully
- [ ] Dashboard launches without errors

## 🎯 Your First Real Scan

Ready to scan your project? Follow this workflow:

```bash
# 1. Navigate to your project
cd C:\path\to\your\project

# 2. Run initial scan
python C:\path\to\ai-security-copilot\main.py --path .

# 3. Review results
# Check reports/scan_results.json

# 4. Get AI explanations for critical issues
python C:\path\to\ai-security-copilot\main.py --path . --ai-explain

# 5. Fix vulnerabilities

# 6. Re-scan to verify fixes
python C:\path\to\ai-security-copilot\main.py --path .
```

## 🎉 You're Ready!

You now have a powerful security tool at your fingertips. Start scanning and make your code more secure!

**Happy Scanning! 🛡️**

---

**Need help?** Check the documentation or review the example files.

**Want to contribute?** See CONTRIBUTING.md for guidelines.
