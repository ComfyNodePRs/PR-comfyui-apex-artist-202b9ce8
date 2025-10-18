# LLM Model Options for Apex Auto Prompt

## Current Model: Qwen2.5-0.5B-Instruct ⭐
**Model ID**: `Qwen/Qwen2.5-0.5B-Instruct`
- **Size**: ~500MB
- **Speed**: Very fast (3-5x faster than Phi-3.5-mini)
- **Quality**: Good for prompt refinement tasks
- **Memory**: ~1-2GB GPU VRAM or ~2-3GB system RAM
- **License**: Apache 2.0 (commercial use OK)
- **Release**: 2024 (modern architecture)

---

## Alternative Models

### Small & Fast (~500MB - 2GB)

#### 1. **TinyLlama-1.1B-Chat-v1.0**
```python
_model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
```
- **Size**: ~1.1GB
- **Speed**: Very fast
- **Quality**: Decent for simple tasks
- **License**: Apache 2.0
- **Memory**: ~2-3GB VRAM

#### 2. **google/gemma-2b-it**
```python
_model_name = "google/gemma-2b-it"
```
- **Size**: ~2GB
- **Speed**: Fast
- **Quality**: Good instruction following
- **License**: Gemma Terms of Use
- **Memory**: ~3-4GB VRAM

---

### Medium Quality (~2-4GB)

#### 3. **microsoft/phi-2** ⭐ Good balance
```python
_model_name = "microsoft/phi-2"
```
- **Size**: ~2.7GB
- **Speed**: Fast
- **Quality**: Excellent for size
- **License**: MIT
- **Memory**: ~4-5GB VRAM

#### 4. **microsoft/Phi-3.5-mini-instruct** (Original)
```python
_model_name = "microsoft/Phi-3.5-mini-instruct"
```
- **Size**: ~7.6GB
- **Speed**: Moderate
- **Quality**: Very good
- **License**: MIT
- **Memory**: ~7-8GB VRAM

---

### High Quality (~7-13GB)

#### 5. **mistralai/Mistral-7B-Instruct-v0.3**
```python
_model_name = "mistralai/Mistral-7B-Instruct-v0.3"
```
- **Size**: ~13GB
- **Speed**: Moderate-slow
- **Quality**: Excellent
- **License**: Apache 2.0
- **Memory**: ~14-16GB VRAM

#### 6. **meta-llama/Llama-3.2-3B-Instruct**
```python
_model_name = "meta-llama/Llama-3.2-3B-Instruct"
```
- **Size**: ~6GB
- **Speed**: Moderate
- **Quality**: Very good
- **License**: Llama 3.2 License
- **Memory**: ~7-8GB VRAM

---

## How to Change Model

### Method 1: Edit the File (Permanent)
Open `apex_auto_prompt.py` and change line ~30:
```python
_model_name = "Qwen/Qwen2.5-0.5B-Instruct"  # Change this
```

### Method 2: Quick Test (Temporary)
In ComfyUI Python console:
```python
from custom_nodes.comfyui_apex_artist.apex_auto_prompt import ApexAutoPrompt
ApexAutoPrompt._model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
ApexAutoPrompt._model = None  # Force reload
```

---

## Model Comparison Table

| Model | Size | Speed | Quality | License | Best For |
|-------|------|-------|---------|---------|----------|
| **Qwen2.5-0.5B** ⭐ | ~500MB | ⚡⚡⚡⚡⚡ | ⭐⭐⭐ | Apache 2.0 | **Fast iterations** |
| TinyLlama-1.1B | ~1.1GB | ⚡⚡⚡⚡ | ⭐⭐ | Apache 2.0 | Low memory |
| Gemma-2B | ~2GB | ⚡⚡⚡⚡ | ⭐⭐⭐ | Gemma ToU | Good balance |
| Phi-2 | ~2.7GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | MIT | Quality/speed |
| Phi-3.5-mini | ~7.6GB | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | MIT | High quality |
| Mistral-7B | ~13GB | ⚡⚡ | ⭐⭐⭐⭐⭐ | Apache 2.0 | Best quality |

---

## Performance Benchmarks (Approximate)

### GPU: RTX 3060 (12GB VRAM)
| Model | Load Time | Generation Time (256 tokens) | VRAM Usage |
|-------|-----------|------------------------------|------------|
| Qwen2.5-0.5B | ~5s | ~1-2s | ~1.5GB |
| TinyLlama-1.1B | ~8s | ~2-3s | ~2.5GB |
| Phi-2 | ~15s | ~3-4s | ~4.5GB |
| Phi-3.5-mini | ~30s | ~5-7s | ~8GB |
| Mistral-7B | ~45s | ~10-15s | ~14GB |

### CPU: AMD Ryzen 7 (32GB RAM)
| Model | Load Time | Generation Time (256 tokens) | RAM Usage |
|-------|-----------|------------------------------|-----------|
| Qwen2.5-0.5B | ~10s | ~10-15s | ~3GB |
| TinyLlama-1.1B | ~15s | ~15-20s | ~4GB |
| Phi-2 | ~30s | ~30-40s | ~8GB |
| Phi-3.5-mini | ~60s | ~60-90s | ~15GB |

---

## Recommendations by Use Case

### 🚀 **Fast Workflow (Interactive)**
→ **Qwen2.5-0.5B** or **TinyLlama-1.1B**
- Quick iterations
- Multiple prompts per minute
- Good for experimentation

### ⚖️ **Balanced (Default)**
→ **Qwen2.5-0.5B** (current) or **Phi-2**
- Good quality + reasonable speed
- Works on modest GPUs
- Reliable results

### 🎨 **High Quality (Final Output)**
→ **Phi-3.5-mini** or **Mistral-7B**
- Best refinement quality
- Complex prompt enhancement
- Requires powerful GPU

### 💻 **CPU Only / Low Memory**
→ **Qwen2.5-0.5B** (must have)
- Smallest footprint
- Reasonable CPU performance
- Fits in 4GB systems

---

## Installation

Models download automatically on first use. To pre-download:

```bash
# Activate ComfyUI environment
& "F:/AI/Python Sandbox/ComfyUI-Sandbox/ComfyUI/.venv/Scripts/Activate.ps1"

# Pre-download a model (optional)
python -c "from transformers import AutoModelForCausalLM; AutoModelForCausalLM.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct')"
```

---

## Current Status

✅ **Active Model**: Qwen2.5-0.5B-Instruct (~500MB)
- Fast, efficient, modern
- Perfect for ComfyUI workflows
- Low memory footprint
- Apache 2.0 license

**Previous Model**: microsoft/Phi-3.5-mini-instruct (~7.6GB)
- Available by changing `_model_name`
- Better quality but much larger

---

**Updated**: 2025-10-18
