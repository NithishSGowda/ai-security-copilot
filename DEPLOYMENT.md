# 🚀 Deployment Guide - AI Security Copilot

## Best FREE Deployment Option: Streamlit Community Cloud + Groq API

### Why This Combo?
- ✅ **100% FREE Forever**
- ✅ Streamlit Cloud: Unlimited public apps
- ✅ Groq API: 14,400 requests/day FREE
- ✅ No credit card required
- ✅ Auto-deploy from GitHub
- ✅ Public URL for anyone to access

---

## 📋 Step-by-Step Deployment

### 1. Get Free Groq API Key (2 minutes)
1. Go to: https://console.groq.com/
2. Sign up with Google/GitHub (free)
3. Click "API Keys" → "Create API Key"
4. Copy your key (starts with `gsk_...`)

### 2. Push Code to GitHub (3 minutes)
```bash
cd d:\new\ai-security-copilot
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/ai-security-copilot.git
git push -u origin main
```

### 3. Deploy on Streamlit Cloud (2 minutes)
1. Go to: https://share.streamlit.io/
2. Sign in with GitHub
3. Click "New app"
4. Select your repository: `ai-security-copilot`
5. Main file path: `dashboard/app.py`
6. Click "Advanced settings"
7. Add secrets:
   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```
8. Click "Deploy"

### 4. Done! 🎉
Your app will be live at: `https://YOUR_USERNAME-ai-security-copilot.streamlit.app`

---

## 🔧 Alternative Platforms

### Option 2: Hugging Face Spaces (More Resources)
**Pros**: 16GB RAM, Docker support
**Cons**: Slightly more complex setup

1. Create account: https://huggingface.co/
2. Create new Space (Streamlit)
3. Upload files or connect GitHub
4. Add `GROQ_API_KEY` in Settings → Secrets
5. Deploy

**URL**: `https://huggingface.co/spaces/YOUR_USERNAME/ai-security-copilot`

### Option 3: Railway (Full Docker + Ollama)
**Pros**: Can run Ollama locally, full control
**Cons**: $5/month credit (runs out with heavy use)

1. Sign up: https://railway.app/
2. New Project → Deploy from GitHub
3. Add environment variable: `GROQ_API_KEY`
4. Deploy

**Cost**: FREE $5 credit/month

### Option 4: Render (Budget Option)
**Pros**: Simple deployment
**Cons**: 512MB RAM, spins down after 15min

1. Sign up: https://render.com/
2. New Web Service → Connect GitHub
3. Build command: `pip install -r requirements.txt`
4. Start command: `streamlit run dashboard/app.py`
5. Add env var: `GROQ_API_KEY`

---

## 🔑 Using Cloud AI Instead of Ollama

Since Streamlit Cloud can't run Ollama, update config:

**File**: `config/api_keys.py`
```python
USE_LOCAL_AI = False  # Disable Ollama
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")  # Use from secrets
```

**File**: `ai_engine/unified_client.py` - Already configured to fallback to Groq!

---

## 📊 Platform Comparison

| Platform | RAM | Storage | AI Support | Cost | Best For |
|----------|-----|---------|------------|------|----------|
| **Streamlit Cloud** | 1GB | Limited | Cloud API | FREE | Quick deploy |
| **Hugging Face** | 16GB | 50GB | Cloud API | FREE | More resources |
| **Railway** | 8GB | 100GB | Ollama OK | $5/mo | Full control |
| **Render** | 512MB | Limited | Cloud API | FREE | Basic use |

---

## 🎯 Recommended: Streamlit Cloud

**Why?**
1. Built for Streamlit apps
2. Zero configuration
3. Auto-deploy on git push
4. FREE forever
5. Perfect for public demos

**Setup Time**: 7 minutes total

**Public Access**: Anyone can use your app at the Streamlit URL!

---

## 🔒 Security Notes

- Never commit API keys to GitHub
- Use Streamlit secrets for API keys
- Groq free tier is sufficient for demos
- For production: Consider paid tiers or self-hosting

---

## 📞 Support

- Streamlit Docs: https://docs.streamlit.io/streamlit-community-cloud
- Groq Docs: https://console.groq.com/docs
- Issues: Create GitHub issue in your repo
