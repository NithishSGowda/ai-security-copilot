# Run AI Locally - Zero Cost! 🚀

## Why Local AI?

✅ **Unlimited usage** - No rate limits  
✅ **No API keys** - No signup required  
✅ **Works offline** - No internet needed  
✅ **Free forever** - Zero cost  
✅ **Privacy** - Data stays on your machine

## Quick Setup (5 minutes)

### Step 1: Install Ollama

**Windows/Mac/Linux:**
```bash
# Visit: https://ollama.ai/download
# Or use curl:
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Pull a Model

```bash
# Recommended: Llama 3.2 (3B - Fast & Good)
ollama pull llama3.2:3b

# Alternative: DeepSeek R1 (7B - Better quality)
ollama pull deepseek-r1:7b

# Alternative: Mistral (7B - Balanced)
ollama pull mistral:7b
```

### Step 3: Start Ollama

```bash
ollama serve
```

### Step 4: Enable in Config

Edit `config/api_keys.py`:

```python
USE_LOCAL_AI = True
OLLAMA_MODEL = "llama3.2:3b"
```

### Step 5: Run Dashboard

```bash
streamlit run dashboard/app.py
```

## Model Comparison

| Model | Size | Speed | Quality | RAM |
|-------|------|-------|---------|-----|
| llama3.2:3b | 3GB | ⚡⚡⚡ | ⭐⭐⭐ | 8GB |
| deepseek-r1:7b | 7GB | ⚡⚡ | ⭐⭐⭐⭐ | 16GB |
| mistral:7b | 7GB | ⚡⚡ | ⭐⭐⭐⭐ | 16GB |

## Test Ollama

```bash
# Test if working
ollama run llama3.2:3b "Explain SQL injection"
```

## Benefits vs Cloud APIs

| Feature | Local (Ollama) | Cloud APIs |
|---------|----------------|------------|
| Cost | FREE | $$ |
| Rate Limits | NONE | 20-100/day |
| Privacy | 100% Private | Sent to cloud |
| Offline | ✅ Works | ❌ Needs internet |
| Speed | Fast (local) | Network dependent |

## Troubleshooting

**Ollama not connecting?**
```bash
# Check if running
curl http://localhost:11434/api/tags

# Restart Ollama
ollama serve
```

**Model too slow?**
- Use smaller model: `llama3.2:3b`
- Close other apps
- Upgrade RAM

**Out of memory?**
- Use 3B model instead of 7B
- Close browser tabs
- Restart computer

## Alternative: LM Studio

1. Download: https://lmstudio.ai/
2. Install and open
3. Download a model (e.g., Llama 3.2)
4. Start local server
5. Update config:
```python
USE_LOCAL_AI = True
LOCAL_AI_BACKEND = "lmstudio"
```

## Result

You now have:
- ✅ Unlimited AI analysis
- ✅ No API costs
- ✅ Complete privacy
- ✅ Works offline

**Restart Streamlit and enjoy free unlimited AI security analysis!**
