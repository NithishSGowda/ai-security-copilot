# 🛡️ AI Security Copilot for Developers

A production-ready cybersecurity tool that scans source code for vulnerabilities and uses local AI models to explain issues and recommend secure fixes.

## 🆕 What's New - Advanced Features

### 🌐 Multi-Language Support
- **Go**: GoSec scanner for Go security analysis
- **Ruby/Rails**: Brakeman scanner for Rails applications
- **PHP**: PHP security scanner via Semgrep
- **Auto-Detection**: Automatically detects project languages and frameworks

### 🔐 Secrets Scanning
- Detects AWS keys, GitHub tokens, API keys, passwords
- Supports 12+ secret types
- Integration with Gitleaks for enhanced detection
- Automatic remediation recommendations

### 🤖 AI-Powered Code Review
- Logic flaw detection (race conditions, timing issues)
- Code quality analysis (complexity, maintainability)
- Security best practices validation
- Deep analysis of critical files (auth, payment, admin)

**See [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md) for detailed documentation.**

---

## 📚 Documentation

- **[LOCAL_AI_SETUP.md](LOCAL_AI_SETUP.md)** - 🚀 Run AI locally (Ollama/LM Studio) - ZERO API cost!
- **[AI_BACKEND_COMPARISON.md](AI_BACKEND_COMPARISON.md)** - Compare all AI options (local vs cloud)
- **[ADVANCED_FEATURES.md](ADVANCED_FEATURES.md)** - Multi-language, secrets scanning, AI code review
- **[AI_SETUP.md](AI_SETUP.md)** - AI backend configuration (Groq/OpenAI/Ollama)
- **[README.md](README.md)** - This file (getting started)

---

AI Security Copilot combines multiple industry-standard security scanners with local LLM intelligence to provide comprehensive vulnerability analysis. It runs entirely on your local machine, ensuring code privacy and security.

### Key Features

- **Multi-Language Support**: Python, Go, Ruby, PHP, JavaScript/TypeScript, Java, Rust
- **Multi-Scanner Analysis**: Integrates Bandit, Semgrep, Trivy, GoSec, Brakeman, and more
- **Secrets Detection**: Finds API keys, passwords, tokens, and credentials in code
- **AI-Powered Code Review**: Detects logic flaws, code quality issues, and security best practices
- **AI Explanations**: Uses Groq/OpenAI/Ollama to explain vulnerabilities in plain language
- **Auto-Fix Vulnerabilities**: AI generates and applies secure code fixes
- **Risk Scoring Engine**: Calculates overall project security scores
- **Interactive Dashboard**: Beautiful Streamlit UI for visualization and analysis
- **PDF Reports**: Generate comprehensive reports with AI analysis and charts
- **GitHub Actions Integration**: Automated scanning in CI/CD pipelines
- **Privacy-First**: All processing happens locally, no cloud dependencies

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Target Project                          │
└────────────────────┬────────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │   Scanner Engine      │
         ├───────────────────────┤
         │  • Bandit (Python)    │
         │  • Semgrep (SAST)     │
         │  • Trivy (Dependencies)│
         └───────────┬───────────┘
                     │
         ┌───────────▼───────────┐
         │  Result Parser        │
         │  (Normalization)      │
         └───────────┬───────────┘
                     │
         ┌───────────▼───────────┐
         │  Risk Calculator      │
         │  (Scoring Engine)     │
         └───────────┬───────────┘
                     │
         ┌───────────▼───────────┐
         │  AI Engine (Ollama)   │
         │  • Explainer          │
         │  • Patch Generator    │
         └───────────┬───────────┘
                     │
         ┌───────────▼───────────┐
         │  Output Layer         │
         ├───────────────────────┤
         │  • Dashboard (UI)     │
         │  • CLI Reports        │
         │  • JSON Export        │
         └───────────────────────┘
```

## 📋 Prerequisites

- **Python 3.10+**
- **Git** (for repository cloning)
- **Ollama** (for AI features)

## 🚀 Installation

### Quick Start

```bash
# Clone repository
git clone <repository-url>
cd ai-security-copilot

# Install dependencies
pip install -r requirements.txt

# Run setup script (installs optional scanners)
# Linux/Mac:
bash setup_advanced.sh

# Windows:
setup_advanced.bat
```

### Manual Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ai-security-copilot
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Trivy

**Windows (using Chocolatey):**
```bash
choco install trivy
```

**Or download from:** https://aquasecurity.github.io/trivy/latest/getting-started/installation/

### 4. Install Ollama

Download and install from: https://ollama.ai/

**Pull a model:**
```bash
ollama pull llama3
# or
ollama pull mistral
```

**Start Ollama server:**
```bash
ollama serve
```

## 💻 Usage

### CLI Interface

**Scan a local project:**
```bash
python main.py --path ./target_project
```

**Scan a GitHub repository:**
```bash
python main.py --repo https://github.com/user/repo
```

**With AI explanations:**
```bash
python main.py --path ./target_project --ai-explain --model llama3
```

**Custom output location:**
```bash
python main.py --path ./target_project --output ./my_results.json
```

### Dashboard Interface

**Launch the interactive dashboard:**
```bash
streamlit run dashboard/app.py
```

Then open your browser to `http://localhost:8501`

**Dashboard Features:**
- 📊 Real-time vulnerability scanning
- 📈 Interactive charts and metrics
- 🤖 AI-powered analysis on-demand
- 💾 Export results (JSON/CSV)
- 🔍 Filter and search vulnerabilities
- 🩹 Generate secure patches

## 📁 Project Structure

```
ai-security-copilot/
│
├── scanner/                    # Vulnerability scanners
│   ├── bandit_scan.py         # Python security scanner
│   ├── semgrep_scan.py        # Static analysis scanner
│   └── trivy_scan.py          # Dependency scanner
│
├── ai_engine/                  # AI integration
│   ├── ollama_client.py       # Ollama API client
│   ├── vulnerability_explainer.py  # AI explanations
│   └── patch_generator.py     # Secure code generation
│
├── parser/                     # Result processing
│   └── result_parser.py       # Normalize scanner outputs
│
├── risk_engine/                # Risk assessment
│   └── risk_calculator.py     # Security scoring
│
├── dashboard/                  # Web UI
│   └── app.py                 # Streamlit dashboard
│
├── utils/                      # Utilities
│   ├── repo_cloner.py         # Git repository cloning
│   └── helpers.py             # Helper functions
│
├── reports/                    # Scan results (generated)
│   └── scan_results.json
│
├── main.py                     # CLI entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 How It Works

### 1. Code Scanning

The tool runs three complementary scanners:

- **Bandit**: Detects common Python security issues (SQL injection, hardcoded passwords, etc.)
- **Semgrep**: Performs static analysis using pattern matching rules
- **Trivy**: Scans dependencies for known CVEs

Each scanner outputs JSON results that are normalized into a unified format.

### 2. Vulnerability Aggregation

The `ResultParser` collects and normalizes results:

```json
{
  "file": "app/login.py",
  "line": 42,
  "vulnerability": "SQL Injection",
  "severity": "HIGH",
  "tool": "Semgrep",
  "description": "User input used directly in SQL query",
  "code": "query = f'SELECT * FROM users WHERE id={user_id}'"
}
```

### 3. Risk Scoring

The `RiskCalculator` assigns weights to vulnerabilities:

- **CRITICAL**: 10 points
- **HIGH**: 7 points
- **MEDIUM**: 4 points
- **LOW**: 1 point

Overall project risk level is calculated based on total score.

### 4. AI Analysis

When AI analysis is enabled:

1. Vulnerability details are sent to local Ollama instance
2. LLM generates:
   - Plain-language explanation
   - Security impact assessment
   - Mitigation strategies
   - Secure code examples
3. Results are displayed in dashboard or CLI

**Example AI Prompt:**
```
You are a cybersecurity expert. Analyze this vulnerability:

Vulnerability: SQL Injection
Severity: HIGH
File: app/login.py
Line: 42
Description: User input used directly in SQL query

Code snippet:
query = f'SELECT * FROM users WHERE id={user_id}'

Provide:
1. EXPLANATION: What is this vulnerability?
2. SECURITY IMPACT: What are the risks?
3. MITIGATION: How to fix it?
4. SECURE CODE: Provide a corrected version
```

## 📊 Risk Scoring System

| Risk Level | Score Range | Description |
|------------|-------------|-------------|
| SECURE     | 0           | No vulnerabilities found |
| LOW        | 1-9         | Minor issues, low impact |
| MEDIUM     | 10-29       | Moderate issues requiring attention |
| HIGH       | 30-69       | Serious issues, fix soon |
| CRITICAL   | 70+         | Severe issues, fix immediately |

## 🎨 Dashboard Screenshots

### Main Dashboard
*[Screenshot placeholder: Overview with metrics and charts]*

### Vulnerability Table
*[Screenshot placeholder: Filterable table of vulnerabilities]*

### AI Analysis
*[Screenshot placeholder: AI-generated explanations and patches]*

## 🔌 API Integration

### Ollama API

The tool communicates with Ollama via HTTP:

```python
POST http://localhost:11434/api/generate
{
  "model": "llama3",
  "prompt": "Explain this vulnerability...",
  "stream": false
}
```

Response:
```json
{
  "response": "This is a SQL injection vulnerability..."
}
```

## 🛠️ Configuration

### Changing AI Model

Edit `main.py` or use CLI flag:
```bash
python main.py --path ./project --model mistral
```

Available models:
- `llama3` (recommended)
- `mistral`
- `codellama`
- Any model installed in Ollama

### Custom Scanner Configuration

Modify scanner classes in `scanner/` directory to adjust:
- Timeout values
- Output formats
- Rule sets

## 🧪 Testing

**Test on a sample vulnerable project:**

```bash
# Create a test file with vulnerabilities
mkdir test_project
echo "import os; os.system(input('cmd: '))" > test_project/vulnerable.py

# Scan it
python main.py --path test_project --ai-explain
```

## 🚨 Troubleshooting

### Scanners Not Found

**Error:** `Bandit not found`
**Solution:** `pip install bandit`

**Error:** `Semgrep not found`
**Solution:** `pip install semgrep`

**Error:** `Trivy not found`
**Solution:** Install from https://aquasecurity.github.io/trivy/

### Ollama Connection Issues

**Error:** `Cannot connect to Ollama`
**Solution:** 
1. Start Ollama: `ollama serve`
2. Verify it's running: `curl http://localhost:11434/api/tags`
3. Pull a model: `ollama pull llama3`

### Git Clone Failures

**Error:** `Git not found`
**Solution:** Install Git from https://git-scm.com/

## 🔐 Security Considerations

- All scanning happens locally
- No data is sent to external services
- Ollama runs on localhost
- Results stored locally in `reports/`

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Additional scanner integrations
- More AI prompt templates
- PDF report generation
- CI/CD pipeline integration
- Support for more languages

## 📝 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- **Bandit**: PyCQA team
- **Semgrep**: r2c/Semgrep team
- **Trivy**: Aqua Security
- **Ollama**: Ollama team
- **Streamlit**: Streamlit team

## 📧 Support

For issues and questions:
- Open an issue on GitHub
- Check documentation
- Review troubleshooting section

---

**Built with ❤️ for secure software development**
#   a i - s e c u r i t y - c o p i l o t  
 