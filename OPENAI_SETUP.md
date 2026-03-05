# Quick AI Setup with OpenAI (5 Minutes)

## Step 1: Install OpenAI Package

```powershell
pip install openai
```

## Step 2: Get API Key

1. Go to: https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)

## Step 3: Set Environment Variable

**In PowerShell:**
```powershell
$env:OPENAI_API_KEY="sk-your-key-here"
```

## Step 4: Restart Dashboard

```powershell
streamlit run dashboard/app.py
```

## Done! ✅

The dashboard will now show: "✅ Using OPENAI backend"

AI features will work immediately!

---

## Cost

- Very cheap: ~$0.01 per scan
- First $5 free credit for new accounts

---

## Alternative: Use Ollama (Free but requires installation)

See [AI_SETUP.md](AI_SETUP.md) for Ollama setup instructions.
