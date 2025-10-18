# Apex Auto Prompt - LLM-Powered Prompt Refinement

## Overview
The Apex Auto Prompt node uses Microsoft's **Phi-3.5-mini-instruct** (3.8B parameter) language model to intelligently refine and enhance your image generation prompts.

## Features

### LLM-Powered Refinement
- **Model**: Phi-3.5-mini-instruct (3.8B parameters)
- **Size**: ~7.6GB download (FP16)
- **Runs on**: GPU (CUDA) or CPU
- Converts tag-based prompts into natural, descriptive language
- Adds artistic quality descriptions automatically
- Maintains original intent while enhancing details

### Rule-Based Fallback
If LLM is disabled or fails, the node falls back to rule-based processing:
- Random bracket selection: `[option1, option2, option3]`
- Tag-to-natural-language conversion
- Quality boost phrases
- Grammar fixes
- Whitespace cleanup

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `input_text` | STRING | "" | Your original prompt (tags or natural language) |
| `use_llm` | BOOLEAN | True | Enable LLM refinement (disable for faster rule-based) |
| `enable_cleanup` | BOOLEAN | True | Clean whitespace and punctuation |
| `enable_natural_language` | BOOLEAN | True | Convert tags to sentences |
| `enable_quality_boost` | BOOLEAN | True | Add quality descriptors |
| `enable_grammar_fix` | BOOLEAN | True | Fix common grammar issues |
| `temperature` | FLOAT | 0.7 | LLM creativity (0.1=conservative, 2.0=creative) |
| `max_tokens` | INT | 256 | Maximum output length |

## Usage Examples

### Example 1: Tag-Based Input
**Input:**
```
woman, red dress, city street, sunset, professional photography
```

**LLM Output:**
```
A professional photograph of an elegant woman in a flowing red dress standing on a city street during golden hour sunset, with cinematic composition, warm lighting, and highly detailed urban background.
```

### Example 2: Random Selection
**Input:**
```
cyberpunk [warrior, hacker, samurai], neon lights, [tokyo, hong kong, seoul]
```

**LLM Output:**
```
A cyberpunk hacker illuminated by vibrant neon lights in the futuristic streets of Seoul, with highly detailed sci-fi elements, cinematic lighting, and professional digital art quality.
```

### Example 3: Simple Refinement
**Input:**
```
dragon flying
```

**LLM Output:**
```
A majestic dragon soaring through dramatic cloudy skies, with highly detailed scales, cinematic composition, dynamic lighting, and photorealistic quality.
```

## First-Time Setup

The model will auto-download on first use (requires internet connection):
1. First run triggers download of Phi-3.5-mini (~7.6GB)
2. Model cached in HuggingFace cache (`~/.cache/huggingface/`)
3. Subsequent uses are instant (model stays loaded in memory)

## Performance

### GPU (CUDA)
- **First load**: 10-20 seconds
- **Generation**: 1-3 seconds per prompt
- **VRAM usage**: ~4GB (FP16)

### CPU
- **First load**: 30-60 seconds
- **Generation**: 10-30 seconds per prompt
- **RAM usage**: ~8GB (FP32)

## Tips for Best Results

1. **Temperature tuning**:
   - 0.3-0.5: More consistent, literal refinements
   - 0.7-0.9: Balanced creativity
   - 1.0-1.5: More creative interpretations

2. **Input style**:
   - Tag-based works great: `woman, forest, magic, fantasy`
   - Simple phrases work too: `a magical forest scene`
   - Use brackets for variations: `[forest, desert, mountains]`

3. **Performance**:
   - Disable `use_llm` for instant rule-based processing
   - Lower `max_tokens` (128-192) for faster generation
   - Model stays loaded between generations (no reload penalty)

4. **Quality vs Speed**:
   - LLM mode: Best quality, slower (1-30s depending on hardware)
   - Rule-based mode: Fast (<0.1s), good for simple cleanup

## Troubleshooting

### Model fails to load
- **Check VRAM/RAM**: Minimum 8GB RAM or 4GB VRAM
- **Disable LLM**: Set `use_llm=False` for rule-based mode
- **Check internet**: First download requires connection

### Out of memory
- Close other applications
- Use CPU instead of GPU (automatic fallback)
- Lower `max_tokens` to reduce memory usage

### Slow generation
- First generation is slower (model load)
- CPU is much slower than GPU (expected)
- Consider using rule-based mode for speed

## Advanced: Model Caching

The model is cached at class level, meaning:
- ✅ Model loads once per ComfyUI session
- ✅ Stays in memory for fast subsequent runs
- ✅ Shared across multiple Auto Prompt nodes in workflow
- ❌ Unloads when ComfyUI restarts

## Dependencies

Added to `requirements.txt`:
```
transformers>=4.36.0
accelerate>=0.25.0
```

Install with:
```bash
pip install transformers accelerate
```

Or let ComfyUI Manager handle it automatically.

## Architecture

**Model**: [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)
- **Size**: 3.8B parameters
- **License**: MIT
- **Context**: 128K tokens
- **Optimizations**: FP16 on GPU, FP32 on CPU, lazy loading

