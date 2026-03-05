# Advanced Features Guide

## 🚀 New Advanced Features

### 1. Multi-Language Support

The AI Security Copilot now automatically detects and scans multiple programming languages:

#### Supported Languages
- **Python** - Bandit scanner
- **Go** - GoSec scanner
- **Ruby/Rails** - Brakeman scanner
- **PHP** - PHP Security scanner (via Semgrep)
- **JavaScript/TypeScript** - Semgrep + AI Review
- **Java** - Semgrep
- **Rust** - Semgrep

#### Framework Detection
Automatically detects frameworks:
- Django, Flask, FastAPI (Python)
- Spring Boot (Java)
- Ruby on Rails
- Express.js, React, Vue (JavaScript)
- Laravel (PHP)

#### Installation

**GoSec (Go):**
```bash
go install github.com/securego/gosec/v2/cmd/gosec@latest
```

**Brakeman (Ruby):**
```bash
gem install brakeman
```

**PHP Security:**
Already included via Semgrep (no additional installation needed)

### 2. AI-Powered Code Review

Advanced AI analysis that goes beyond traditional scanners:

#### Features
- **Logic Flaw Detection**: Identifies race conditions, timing issues, business logic vulnerabilities
- **Code Quality Analysis**: Detects high complexity, maintainability issues
- **Security Best Practices**: Checks for hardcoded credentials, weak randomness, unvalidated redirects
- **Deep Analysis**: AI-powered review of critical files (auth, payment, admin)

#### What It Detects
```python
# Race Conditions
time.sleep(1)  # Detected: Potential race condition

# Weak Randomness
random.random()  # Detected: Use secrets module instead

# Hardcoded Credentials
password = "admin123"  # Detected: CRITICAL - Hardcoded credentials

# Unvalidated Redirects
redirect(request.args.get('url'))  # Detected: HIGH - Unvalidated redirect

# High Complexity
if x:
    if y:
        if z:  # Detected: Too many nested blocks
```

#### Configuration
The AI Code Reviewer automatically:
- Skips large files (>50KB)
- Focuses on critical files (auth, payment, security)
- Provides actionable recommendations
- Integrates with your AI backend (Groq/OpenAI/Ollama)

### 3. Secrets Scanning Enhancement

Comprehensive secrets detection using multiple methods:

#### Detection Methods
1. **Gitleaks** (if installed) - Industry-standard secrets scanner
2. **Regex Patterns** - Fallback detection for common secrets

#### Detected Secret Types
- AWS Access Keys & Secret Keys
- GitHub Tokens (classic, PAT, OAuth)
- Generic API Keys
- Passwords
- Private Keys (RSA, DSA, EC, OpenSSH)
- Slack Tokens
- Stripe API Keys
- Google API Keys
- JWT Tokens
- Database Connection Strings

#### Installation

**Gitleaks (Recommended):**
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

#### Smart Detection
The scanner automatically:
- Skips common directories (.git, node_modules, venv)
- Filters out placeholders (example, test, dummy)
- Provides remediation recommendations
- Marks all secrets as CRITICAL severity

#### Example Output
```json
{
  "vulnerability": "Secret Detected: AWS Access Key",
  "severity": "CRITICAL",
  "description": "Potential AWS Access Key found in code",
  "recommendation": "Move to AWS Secrets Manager or environment variables"
}
```

### 4. Automatic Language Detection

The system automatically:
1. Scans your project directory
2. Detects all programming languages
3. Identifies frameworks
4. Selects appropriate scanners
5. Runs optimized security analysis

#### Example Detection Output
```
Detected: python, javascript, go
Frameworks: django, react
Running: Bandit, Semgrep, GoSec, Secrets, AI-Review
```

## 🎯 Usage

### Basic Scan
```bash
streamlit run dashboard/app.py
```

1. Enter your project path
2. Click "Start Scan"
3. System automatically:
   - Detects languages
   - Runs appropriate scanners
   - Performs AI code review
   - Scans for secrets

### Advanced Options

**Scan Specific Languages:**
The system automatically detects and scans all languages in your project.

**Enable/Disable Scanners:**
Edit `run_scan()` function in `dashboard/app.py` to customize scanner selection.

**Custom Secret Patterns:**
Add patterns to `scanner/secrets_scanner.py`:
```python
PATTERNS = {
    "Custom API Key": r"custom_api_[0-9a-zA-Z]{32}",
    # Add your patterns here
}
```

## 📊 Results

### Enhanced Dashboard
- Language detection summary
- Framework identification
- Scanner coverage by language
- Secrets detection results
- AI code review findings

### PDF Reports
Now include:
- Multi-language analysis
- Secrets detection summary
- AI code review insights
- Framework-specific recommendations

## 🔧 Troubleshooting

### GoSec Not Found
```bash
# Ensure Go is installed
go version

# Install GoSec
go install github.com/securego/gosec/v2/cmd/gosec@latest

# Add to PATH
export PATH=$PATH:$(go env GOPATH)/bin
```

### Brakeman Not Found
```bash
# Ensure Ruby is installed
ruby --version

# Install Brakeman
gem install brakeman
```

### Gitleaks Not Found
The scanner will fallback to regex patterns automatically. For better results, install Gitleaks.

### AI Code Review Not Working
Ensure you have an AI backend configured:
```bash
# Groq (Free)
export GROQ_API_KEY="your_key_here"

# OpenAI
export OPENAI_API_KEY="your_key_here"

# Ollama (Local)
ollama serve
```

## 🎓 Best Practices

### 1. Multi-Language Projects
- Run full scan on entire codebase
- Review language-specific findings separately
- Pay attention to framework-specific issues

### 2. Secrets Management
- Never commit secrets to repository
- Use environment variables
- Consider HashiCorp Vault or AWS Secrets Manager
- Rotate exposed secrets immediately

### 3. AI Code Review
- Focus on CRITICAL and HIGH severity issues first
- Review AI recommendations carefully
- Use AI explanations to understand vulnerabilities
- Apply fixes incrementally and test

### 4. Continuous Scanning
- Integrate into CI/CD pipeline
- Run on every commit
- Block merges with CRITICAL issues
- Track trends over time

## 📈 Performance

### Scan Times (Approximate)
- Small project (<1000 files): 1-2 minutes
- Medium project (1000-5000 files): 3-5 minutes
- Large project (>5000 files): 5-10 minutes

### Optimization Tips
- Exclude build directories (.git, node_modules, dist)
- Limit AI review to critical files
- Run language-specific scanners only when needed
- Use parallel scanning (future feature)

## 🔐 Security Considerations

### False Positives
- Secrets scanner may flag test data
- Review each finding manually
- Use suppression rules for known false positives

### Privacy
- All scanning happens locally
- AI analysis uses your configured backend
- No data sent to third parties (except AI provider)

### Credentials
- Never log or display full secrets
- Truncate matches in output
- Store API keys in environment variables

## 🚀 Future Enhancements

Coming soon:
- SBOM generation
- Historical trend analysis
- Compliance reporting (OWASP, PCI-DSS)
- Slack/Email notifications
- Custom rule engine
- Parallel scanning
- Container scanning
- Infrastructure as Code analysis

## 📚 Additional Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [CWE Top 25](https://cwe.mitre.org/top25/)
- [Semgrep Rules](https://semgrep.dev/explore)
- [GoSec Rules](https://github.com/securego/gosec#available-rules)
- [Gitleaks Documentation](https://github.com/gitleaks/gitleaks)
