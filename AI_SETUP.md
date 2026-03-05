# AI Backend Setup Guide

The tool supports multiple AI backends. Choose the one that works best for you:

---

## Option 1: OpenAI (Recommended - Easiest)

### Pros:
- ✅ No installation needed
- ✅ Works immediately
- ✅ High quality responses
- ✅ Fast

### Cons:
- ❌ Requires API key (paid, but cheap)
- ❌ Sends data to OpenAI servers

### Setup:

1. **Get API Key**:
   - Go to: https://platform.openai.com/api-keys
   - Sign up / Log in
   - Create new API key
   - Copy the key

2. **Install Package**:
   ```powershell
   pip install openai
   ```

3. **Set Environment Variable**:
   
   **Windows (PowerShell):**
   ```powershell
   $env:OPENAI_API_KEY="your-api-key-here"
   ```
   
   **Or permanently:**
   ```powershell
   [System.Environment]::SetEnvironmentVariable('OPENAI_API_KEY', 'your-api-key-here', 'User')
   ```

4. **Restart the dashboard** - AI features will work automatically!

---

## Option 2: Ollama (Free - Local)

### Pros:
- ✅ Completely free
- ✅ Runs locally (private)
- ✅ No API keys needed

### Cons:
- ❌ Requires installation
- ❌ Needs ~4GB download
- ❌ Slower than OpenAI

### Setup:

1. **Download Ollama**:
   - Go to: https://ollama.ai/download/windows
   - Download and install

2. **Pull Model**:
   ```powershell
   ollama pull llama3
   ```

3. **Start Server**:
   ```powershell
   ollama serve
   ```

4. **Restart the dashboard** - AI features will work!

---

## Option 3: No AI (Still Useful!)

The tool works perfectly without AI:
- ✅ Scans code with Bandit, Semgrep, Trivy
- ✅ Shows all vulnerabilities
- ✅ Calculates risk scores
- ✅ Exports results

You just won't get AI-generated explanations.

---

## Which Should I Choose?

### For Quick Testing:
→ **OpenAI** (5 minutes setup, costs ~$0.01 per scan)

### For Production/Privacy:
→ **Ollama** (15 minutes setup, completely free)

### For Basic Scanning:
→ **No AI** (works now, no setup needed)

---

## Verify Setup

After setup, the dashboard will show:
- ✅ "Using OpenAI" or "Using Ollama"
- ❌ "AI Backend Not Available" (if not configured)

---

## Cost Comparison

| Backend | Setup Time | Cost | Privacy |
|---------|------------|------|---------|
| OpenAI  | 5 min      | ~$0.01/scan | Cloud |
| Ollama  | 15 min     | Free | Local |
| No AI   | 0 min      | Free | N/A |

---

## Troubleshooting

### OpenAI: "API key not set"
```powershell
# Set the environment variable
$env:OPENAI_API_KEY="sk-your-key-here"

# Restart the dashboard
```

### Ollama: "Cannot connect"
```powershell
# Start Ollama in a separate terminal
ollama serve

# Keep it running while using the dashboard
```

---

## Need Help?

Check the main documentation:
- [GETTING_STARTED.md](GETTING_STARTED.md)
- [README.md](README.md)
