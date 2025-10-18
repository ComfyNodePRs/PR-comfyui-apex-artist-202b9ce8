# Quick Start Guide - Apex Auto Prompt with Phi-3.5-mini

## Installation

### 1. Install Dependencies
In your ComfyUI environment:

```bash
# Navigate to custom_nodes directory
cd ComfyUI/custom_nodes/comfyui-apex-artist

# Install required packages
pip install transformers accelerate
```

Or if using ComfyUI Manager, it will auto-install from `requirements.txt`.

### 2. Test the Installation (Optional)
Run the test script to verify everything works:

```bash
python test_auto_prompt.py
```

**First run will download ~7.6GB** (Phi-3.5-mini model from HuggingFace).
This is a one-time download and will be cached.

### 3. Restart ComfyUI
The node will appear under: **Apex Artist → Text → Apex Auto Prompt**

## First Use

### Quick Test Workflow
1. Add "Apex Auto Prompt" node
2. Input: `woman, red dress, sunset, city street`
3. Enable `use_llm` (default: True)
4. Click "Queue Prompt"

**First generation**: Model loads (10-60s depending on hardware)
**Subsequent**: Fast (1-30s per prompt)

### Expected Behavior

**Input (tags):**
```
woman, red dress, sunset, city street
```

**Output (refined):**
```
A professional photograph of an elegant woman in a flowing red dress 
standing on a city street during golden hour sunset, with cinematic 
composition, warm lighting, and highly detailed urban background.
```

## Performance Expectations

| Hardware | Model Load | Generation Speed | VRAM/RAM |
|----------|-----------|------------------|----------|
| **RTX 4090** | ~10s | 1-2s | 4GB VRAM |
| **RTX 3080** | ~15s | 2-4s | 4GB VRAM |
| **CPU (16-core)** | ~30-60s | 10-30s | 8GB RAM |
| **CPU (8-core)** | ~60s | 20-40s | 8GB RAM |

## Node Parameters

### Essential
- **input_text**: Your prompt (tags or natural language)
- **use_llm**: Enable/disable LLM (fallback to rule-based if disabled)

### LLM Tuning
- **temperature**: 0.1 (conservative) to 2.0 (creative) - default: 0.7
- **max_tokens**: Output length - default: 256

### Rule-Based (when use_llm=False)
- **enable_cleanup**: Clean whitespace
- **enable_natural_language**: Convert tags to sentences
- **enable_quality_boost**: Add quality descriptors
- **enable_grammar_fix**: Fix grammar

## Common Issues

### Issue: "transformers not found"
**Solution:**
```bash
pip install transformers accelerate
```

### Issue: "Out of memory"
**Solutions:**
- Close other GPU applications
- Lower `max_tokens` to 128 or 192
- Set `use_llm=False` for rule-based mode (no GPU needed)

### Issue: "Model download failed"
**Solutions:**
- Check internet connection
- Try again (downloads can be interrupted)
- Manual download: Visit https://huggingface.co/microsoft/Phi-3.5-mini-instruct

### Issue: "Generation is very slow"
**Expected if:**
- First run (model loading)
- Using CPU instead of GPU
- Large `max_tokens` value

**Solutions:**
- Wait for first load to complete (one-time)
- Use GPU if available
- Lower `max_tokens` for faster results

## Tips & Tricks

### 1. Random Variations with Brackets
```
[warrior, mage, archer] in [forest, desert, mountains]
```
Each generation picks random options from brackets.

### 2. Temperature Sweet Spots
- **0.3-0.5**: Literal, consistent refinements
- **0.7-0.9**: Balanced creativity (recommended)
- **1.2-1.5**: Creative, varied interpretations

### 3. Speed vs Quality
- **Fast mode**: Set `use_llm=False` (instant, rule-based)
- **Quality mode**: Set `use_llm=True` (1-30s, LLM-powered)

### 4. Memory Management
Model stays loaded in memory between generations:
- ✅ No reload penalty after first use
- ✅ Fast subsequent generations
- ❌ Unloads when ComfyUI restarts

## Examples

### Example 1: Tag Conversion
**Input:** `cyberpunk, hacker, neon lights, tokyo, night`  
**Output:** `A cyberpunk hacker illuminated by vibrant neon lights in the futuristic streets of Tokyo at night, with highly detailed sci-fi elements and cinematic composition.`

### Example 2: Simple Enhancement
**Input:** `dragon flying`  
**Output:** `A majestic dragon soaring through dramatic cloudy skies, with highly detailed scales, cinematic composition, and dynamic lighting.`

### Example 3: With Random Selection
**Input:** `[warrior, wizard] in [castle, forest], [sunrise, moonlight]`  
**Possible Outputs:**
- `A powerful wizard in an ancient castle bathed in moonlight...`
- `A fierce warrior in a mystical forest at sunrise...`

## Advanced Configuration

### Change Model (Advanced Users)
Edit `apex_auto_prompt.py` line 29:
```python
_model_name = "microsoft/Phi-3.5-mini-instruct"  # Default
# Alternative smaller model:
# _model_name = "microsoft/Phi-3-mini-4k-instruct"  # 3.8B, 4K context
```

### Batch Processing
Connect multiple Auto Prompt nodes in parallel - they share the same loaded model (no extra memory).

## Support

See full documentation: `AUTO_PROMPT_README.md`

For issues: https://github.com/ApexArtist/comfyui-apex-artist/issues
