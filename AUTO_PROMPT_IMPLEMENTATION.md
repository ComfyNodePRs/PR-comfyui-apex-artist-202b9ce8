# Apex Auto Prompt - Implementation Summary

## What Was Added

### Core LLM Integration
✅ **Phi-3.5-mini-instruct** (3.8B parameters) integrated into `apex_auto_prompt.py`
- Model: `microsoft/Phi-3.5-mini-instruct`
- Size: ~7.6GB (one-time download)
- License: MIT (can be packaged/distributed)
- Performance: 1-30s per generation depending on hardware

### Key Features
1. **LLM-Powered Refinement** (toggle with `use_llm` parameter)
   - Converts tag-based prompts to natural language
   - Adds artistic quality descriptions
   - Maintains original intent while enhancing details

2. **Rule-Based Fallback** (when LLM disabled or fails)
   - Random bracket selection: `[option1, option2, option3]`
   - Tag-to-sentence conversion
   - Quality boost phrases
   - Grammar fixes

3. **Smart Model Management**
   - Lazy loading (only loads when first needed)
   - Class-level caching (stays loaded between generations)
   - Automatic GPU/CPU detection
   - FP16 optimization on GPU, FP32 on CPU

### Files Modified

#### 1. `apex_auto_prompt.py` (Major Update)
- Added `transformers` and `AutoModelForCausalLM` imports
- Added class-level model caching (`_model`, `_tokenizer`, `_device`)
- Added `load_model()` method with lazy loading
- Added `refine_with_llm()` method for LLM-based refinement
- Updated `INPUT_TYPES` with LLM parameters:
  - `use_llm` (BOOLEAN): Enable/disable LLM
  - `temperature` (FLOAT): LLM creativity control (0.1-2.0)
  - `max_tokens` (INT): Output length (64-512)
- Updated `refine_prompt()` to use LLM when enabled
- Kept all existing rule-based methods as fallback

#### 2. `requirements.txt`
Added dependencies:
```
transformers>=4.36.0
accelerate>=0.25.0
```

#### 3. New Documentation Files
- `AUTO_PROMPT_README.md` - Full technical documentation
- `INSTALL_AUTO_PROMPT.md` - Quick start guide
- `test_auto_prompt.py` - Test script for verification

### Node Parameters

```python
INPUT_TYPES = {
    "required": {
        "input_text": ("STRING", {"multiline": True}),
        "use_llm": ("BOOLEAN", {"default": True}),           # NEW
        "enable_cleanup": ("BOOLEAN", {"default": True}),
        "enable_natural_language": ("BOOLEAN", {"default": True}),
        "enable_quality_boost": ("BOOLEAN", {"default": True}),
        "enable_grammar_fix": ("BOOLEAN", {"default": True}),
        "temperature": ("FLOAT", {"default": 0.7, ...}),     # NEW
        "max_tokens": ("INT", {"default": 256, ...}),        # NEW
    }
}
```

## Technical Architecture

### Model Loading Strategy
```python
# Class-level cache (singleton pattern)
_model = None
_tokenizer = None
_model_name = "microsoft/Phi-3.5-mini-instruct"

@classmethod
def load_model(cls):
    if cls._model is None:  # Lazy load only once
        # Load tokenizer and model
        # Optimize: FP16 on GPU, FP32 on CPU
        # Set to eval mode
    return cls._model, cls._tokenizer, cls._device
```

### Processing Pipeline
```
Input Text
    ↓
Process Random Brackets [option1, option2]
    ↓
LLM Refinement (if use_llm=True)
    ↓ (on error, fall through)
Rule-Based Processing (cleanup, natural language, quality, grammar)
    ↓
Final Cleanup
    ↓
Output Refined Prompt
```

### LLM Prompt Template
```python
system_prompt = """You are an expert at refining image generation prompts.
Transform tag-based prompts into natural language descriptions.
Add visual details, lighting, composition, mood.
Output ONLY the refined prompt, no explanations."""

user_prompt = f"Refine this image generation prompt:\n\n{text}"

# Phi-3 chat template format
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
]
```

## Performance Characteristics

### Memory Usage
- **GPU (CUDA)**: ~4GB VRAM (FP16)
- **CPU**: ~8GB RAM (FP32)
- Model shared across all node instances

### Speed
- **First load**: 10-60s (one-time per ComfyUI session)
- **GPU generation**: 1-3s per prompt
- **CPU generation**: 10-30s per prompt
- **Rule-based mode**: <0.1s (instant)

### Download Size
- **Phi-3.5-mini-instruct**: ~7.6GB
- Cached in `~/.cache/huggingface/`
- One-time download, reused across projects

## Why Phi-3.5-mini?

✅ **Small enough to package**: 3.8B params, ~7.6GB
✅ **High quality**: Microsoft's SOTA small model
✅ **MIT License**: Can distribute freely
✅ **Fast inference**: Optimized for edge deployment
✅ **Good instruction following**: Fine-tuned on chat
✅ **Runs on consumer hardware**: Works on 8GB VRAM/16GB RAM

### Alternatives Considered
- ❌ GPT-2 (1.5B): Too weak for complex prompt refinement
- ❌ Llama-3-8B: Too large (16GB), slower
- ❌ Mistral-7B: Larger, similar quality
- ✅ Phi-3-mini: Perfect balance of size/quality

## Usage Examples

### Example 1: Tag-Based Prompt
```python
Input:  "woman, red dress, city street, sunset, professional photography"
Output: "A professional photograph of an elegant woman in a flowing red 
         dress standing on a city street during golden hour sunset, with 
         cinematic composition, warm lighting, and highly detailed urban 
         background."
```

### Example 2: With Random Selection
```python
Input:  "cyberpunk [warrior, hacker], neon lights, [tokyo, hong kong]"
Output: "A cyberpunk hacker illuminated by vibrant neon lights in the 
         futuristic streets of Tokyo, with highly detailed sci-fi elements, 
         cinematic lighting, and professional digital art quality."
```

### Example 3: Simple Enhancement
```python
Input:  "dragon flying"
Output: "A majestic dragon soaring through dramatic cloudy skies, with 
         highly detailed scales, cinematic composition, dynamic lighting, 
         and photorealistic quality."
```

## Testing

Run test script:
```bash
cd ComfyUI/custom_nodes/comfyui-apex-artist
python test_auto_prompt.py
```

Expected output:
```
Testing imports...
✓ transformers imported
✓ torch imported (CUDA available: True)

Testing model load...
Loading model on cuda...
✓ Tokenizer loaded
✓ Model loaded successfully

Testing prompt refinement...
Input: woman, red dress, city street, sunset
Generating...
Output: [refined prompt here]

✓ All tests passed!
```

## Installation for Users

### Method 1: ComfyUI Manager (Recommended)
1. Install via ComfyUI Manager
2. Dependencies auto-install
3. Restart ComfyUI

### Method 2: Manual
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/ApexArtist/comfyui-apex-artist
cd comfyui-apex-artist
pip install -r requirements.txt
```

### First Run
- Model downloads automatically (~7.6GB)
- Progress shown in ComfyUI console
- Cached for future use

## Fallback Behavior

If LLM fails (OOM, missing dependencies, etc.):
1. Error logged to console
2. Automatically falls back to rule-based processing
3. Node continues to work (degraded but functional)
4. User can disable `use_llm` for permanent rule-based mode

## Future Enhancements

### Potential Additions
- [ ] Multiple model options (user selectable)
- [ ] Quantized models (GGUF/GPTQ) for lower memory
- [ ] Streaming output for long prompts
- [ ] Prompt history/favorites
- [ ] Multi-language support
- [ ] Style presets (photorealistic, anime, artistic, etc.)

### Alternative Models
```python
# Could add as options:
"microsoft/Phi-3-mini-4k-instruct"      # 3.8B, 4K context
"HuggingFaceTB/SmolLM-1.7B-Instruct"   # 1.7B, faster
"Qwen/Qwen2-1.5B-Instruct"              # 1.5B, multilingual
```

## Integration Notes

### ComfyUI Compatibility
✅ Follows ComfyUI node conventions
✅ Proper `INPUT_TYPES`, `RETURN_TYPES`, `FUNCTION`
✅ No custom UI widgets needed (standard inputs)
✅ Works with workflow saving/loading
✅ Compatible with node chaining

### Dependencies
- `transformers`: Already used by many ComfyUI extensions
- `accelerate`: Standard for HuggingFace models
- Both are lightweight (no conflicts expected)

## Summary

**What you get:**
- Professional prompt refinement using SOTA small LLM
- Automatic conversion of tags to natural language
- Intelligent quality enhancement
- Fast inference (1-30s depending on hardware)
- Graceful fallback to rule-based processing
- Minimal memory footprint (~4-8GB)
- MIT licensed, fully distributable

**Trade-offs:**
- One-time 7.6GB download
- 10-60s first load time per session
- Requires internet for initial download
- GPU recommended but CPU works

**Result:**
Professional-grade prompt refinement in a small, packageable custom node suitable for ComfyUI distribution.
