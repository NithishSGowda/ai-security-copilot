# Google AI (Gemini) Setup Guide

## ✅ Why Google AI?

- **FREE** - Generous free tier
- **Fast** - Quick response times
- **Powerful** - Gemini 1.5 Flash & Pro models
- **No Rate Limits** (on free tier for reasonable use)

## 🚀 Quick Setup (2 minutes)

### Step 1: Get API Key

1. Go to: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy your API key

### Step 2: Set Environment Variable

**Windows:**
```bash
setx GOOGLE_API_KEY "your_api_key_here"
```

**Linux/Mac:**
```bash
export GOOGLE_API_KEY="your_api_key_here"
# Add to ~/.bashrc or ~/.zshrc for persistence
echo 'export GOOGLE_API_KEY="your_api_key_here"' >> ~/.bashrc
```

### Step 3: Restart Dashboard

```bash
# Close the current dashboard (Ctrl+C)
# Restart it
streamlit run dashboard/app.py
```

## 🎯 Usage

The tool will automatically detect and use Google AI if `GOOGLE_API_KEY` is set.

You can also manually select it:
1. In dashboard sidebar
2. Select "AI Backend" → "google"
3. Choose model: "gemini-1.5-flash" (recommended) or "gemini-1.5-pro"

## 📊 Models

### gemini-1.5-flash (Recommended)
- **Speed**: Very fast
- **Cost**: Free
- **Best for**: Quick analysis, explanations
- **Rate limit**: Generous

### gemini-1.5-pro
- **Speed**: Fast
- **Cost**: Free (with limits)
- **Best for**: Complex analysis, detailed explanations
- **Rate limit**: Lower than flash

## 🆚 Comparison

| Feature | Google AI | Groq | OpenAI |
|---------|-----------|------|--------|
| Cost | FREE | FREE | PAID |
| Speed | Fast | Very Fast | Fast |
| Rate Limit | Generous | 100K tokens/day | Pay-per-use |
| Models | Gemini 1.5 | Llama 3.3 | GPT-3.5/4 |
| Setup | Easy | Easy | Easy |

## ✅ Verify Setup

Run this test:
```python
import os
from ai_engine import GoogleAIClient

client = GoogleAIClient()
response = client.generate("Hello, test connection")
print(response)
```

If you see a response, you're all set! ✅

## 🔧 Troubleshooting

### Error: "GOOGLE_API_KEY not set"
**Solution:** Set the environment variable and restart terminal/IDE

### Error: "API key not valid"
**Solution:** 
1. Check your API key at https://aistudio.google.com/app/apikey
2. Make sure you copied it correctly
3. Regenerate if needed

### Error: "Rate limit exceeded"
**Solution:** 
- Wait a few minutes
- Switch to "gemini-1.5-flash" (higher limits)
- Upgrade to paid tier (optional)

## 💡 Tips

1. **Use gemini-1.5-flash** for most tasks (faster, higher limits)
2. **Use gemini-1.5-pro** for complex security analysis
3. **Set environment variable permanently** in your shell config
4. **Monitor usage** at https://aistudio.google.com/

## 🎉 Benefits

With Google AI, you get:
- ✅ AI explanations for vulnerabilities
- ✅ Secure code generation
- ✅ Auto-fix suggestions
- ✅ PDF reports with AI analysis
- ✅ No rate limit issues (unlike Groq free tier)

## 📚 Resources

- API Keys: https://aistudio.google.com/app/apikey
- Documentation: https://ai.google.dev/docs
- Pricing: https://ai.google.dev/pricing
- Models: https://ai.google.dev/models/gemini

---

**Ready to use Google AI!** 🚀

Your AI Security Copilot will now use Google's Gemini models for vulnerability analysis.
