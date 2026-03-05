# API Keys Setup Guide

## Quick Setup (2 minutes)

Your AI Security Copilot now uses **embedded API keys** so users don't need to configure anything!

### Step 1: Get Free API Keys

#### Option 1: Google AI (Recommended - Most Generous)
1. Visit: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy your key

#### Option 2: Groq (Fast & Free)
1. Visit: https://console.groq.com/
2. Sign up (free)
3. Go to API Keys section
4. Create new key
5. Copy your key

### Step 2: Add Keys to Config

Open `config/api_keys.py` and replace the placeholder values:

```python
# Your Groq API Key (Free tier: 14,400 requests/day)
GROQ_API_KEY = "gsk_your_actual_groq_key_here"

# Your Google AI API Key (Free tier: Generous limits)
GOOGLE_API_KEY = "AIzaSy_your_actual_google_key_here"
```

### Step 3: Done!

That's it! The system will:
- ✅ Automatically use Google AI first (most generous limits)
- ✅ Fall back to Groq if Google hits rate limit
- ✅ Users can use both models freely without any setup

## Features

### Auto-Fallback
If one API hits rate limit, automatically switches to the other.

### Free Tiers
- **Google AI**: Very generous free tier
- **Groq**: 14,400 requests/day FREE

### User Experience
Users just click "Analyze with AI" - no API key setup needed!

## Security Note

⚠️ **Important**: Add `config/api_keys.py` to `.gitignore` to avoid committing your keys to version control.

```bash
echo "config/api_keys.py" >> .gitignore
```

## Testing

Run the dashboard:
```bash
streamlit run dashboard/app.py
```

The sidebar will show: "🔑 Using embedded API keys (Groq + Google AI)"
