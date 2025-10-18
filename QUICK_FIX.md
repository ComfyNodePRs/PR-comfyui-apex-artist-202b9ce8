# Quick Fix Guide for Your Specific Errors

## ✅ What Was Fixed

### 1. Missing Images Input Error
```
Required input is missing: images
* PreviewImage 132:
  - Required input is missing: images
Output will be ignored
```

**What happened:**  
A `PreviewImage` node in your ComfyUI workflow doesn't have an image connected to its input.

**How to fix in ComfyUI:**
1. Find node #132 (or any PreviewImage showing this warning)
2. Connect an image output to its `images` input
3. Or delete the node if you don't need it

**This is NOT a custom node bug** — it's a workflow connection issue.

---

### 2. HuggingFace Warnings (Suppressed)

#### Symlink Warning
```
UserWarning: `huggingface_hub` cache-system uses symlinks by default...
```
✅ **FIXED:** Updated `apex_auto_prompt.py` to set `HF_HUB_DISABLE_SYMLINKS_WARNING=1`  
You won't see this warning anymore.

#### torch_dtype Deprecation
```
`torch_dtype` is deprecated! Use `dtype` instead!
```
✅ **FIXED:** Updated `load_model()` to use modern `dtype` parameter with fallback.

---

### 3. Flash Attention Warning
```
`flash-attention` package not found, consider installing for better performance: No module named 'flash_attn'.
Current `flash-attention` does not support `window_size`. Either upgrade or use `attn_implementation='eager'`.
```

**Status:** **Optional performance optimization** — model works fine without it.

**To install (optional, Windows requires build tools):**
```bash
pip install flash-attn --no-build-isolation
```

**Or ignore it:** The model will use standard attention (slightly slower but works perfectly).

---

### 4. Model Download Messages
```
A new version of the following files was downloaded from https://huggingface.co/microsoft/Phi-3.5-mini-instruct:
- configuration_phi3.py
- modeling_phi3.py
. Make sure to double-check they do not contain any added malicious code.
```

**Status:** **Normal HuggingFace security warning** — this is expected for models with custom code.

**Safe?** Yes, microsoft/Phi-3.5-mini-instruct is an official Microsoft model.

**To avoid:** Pin a revision or review the code files once, then this won't show again.

---

## 🎯 What You Should Do Now

### Immediate Actions

1. **Fix the workflow connection:**
   - Open your ComfyUI workflow
   - Find the PreviewImage node showing the warning
   - Connect an image to it or delete it

2. **Restart ComfyUI:**
   ```bash
   # Stop current ComfyUI instance
   # Then start it again normally
   ```

3. **Test Apex Auto Prompt:**
   - Add "Apex Auto Prompt" node to workflow
   - Connect a text input
   - Set `use_llm=True` (or False for instant rule-based mode)
   - Run workflow

### Expected Behavior Now

**First run with LLM mode:**
- Model downloads (~7.6GB, one-time, 5-20 minutes)
- Fewer warnings (symlink warning suppressed)
- Model loads (10-60 seconds)
- Prompt refined by LLM (1-30 seconds depending on hardware)

**Subsequent runs:**
- No download (uses cache)
- Model loads from cache (~10s on GPU, ~30s on CPU)
- Fast refinement (1-3s on GPU, 10-30s on CPU)

**Rule-based mode (use_llm=False):**
- Instant (<0.1s)
- No model download required
- Uses pattern-based text processing

---

## 🔧 Enhanced Error Messages

The updated code now provides **detailed guidance** when errors occur:

### ImportError (Missing Dependencies)
```
[Apex Auto Prompt] LLM refinement failed - missing dependency: No module named 'transformers'
[Apex Auto Prompt] Install transformers and accelerate: pip install transformers accelerate
[Apex Auto Prompt] Falling back to rule-based processing...
```

### CUDA Out of Memory
```
[Apex Auto Prompt] LLM refinement failed - GPU memory issue: CUDA out of memory
[Apex Auto Prompt] Try: (1) Set use_llm=False for rule-based mode, or
[Apex Auto Prompt]      (2) Lower max_tokens, or (3) Close other GPU apps
[Apex Auto Prompt] Falling back to rule-based processing...
```

### Empty Input
```
[Apex Auto Prompt] Warning: Empty input text provided to LLM refinement
```

### Model Load Failure
```
[Apex Auto Prompt] Failed to load LLM model: [specific error]
[Apex Auto Prompt] Check that transformers and accelerate are installed
```

---

## 📊 Your Current Setup Status

✅ **Apex Random Prompt** — Fixed random bracket selection  
✅ **Apex Auto Prompt** — LLM integration complete, warnings reduced  
✅ **All imports** — Verified working  
✅ **Syntax** — No errors  
✅ **Error messages** — Enhanced with helpful guidance  

---

## 🚀 Next Steps

### If Everything Works
- Use Apex Random Prompt for bracket-based variations
- Use Apex Auto Prompt with `use_llm=True` for AI refinement
- Use Apex Auto Prompt with `use_llm=False` for instant rule-based processing

### If You See Errors
1. Check the error message — it now includes fix suggestions
2. Refer to `TROUBLESHOOTING.md` for detailed solutions
3. Run diagnostic tests:
   ```bash
   python test_imports.py        # Verify imports
   python test_random_prompt.py  # Test random selection
   python test_auto_prompt.py    # Test LLM (downloads model)
   ```

### Optional Optimizations
- Install flash-attn for ~20-40% faster inference (requires build tools)
- Enable Windows Developer Mode to avoid symlink warnings (optional)
- Pin model revision to avoid "new files downloaded" warnings

---

## 📝 Summary of Changes Made

| File | Change | Purpose |
|------|--------|---------|
| `apex_auto_prompt.py` | Use `dtype` instead of `torch_dtype` | Fix deprecation warning |
| `apex_auto_prompt.py` | Set `HF_HUB_DISABLE_SYMLINKS_WARNING=1` | Suppress symlink warning |
| `apex_auto_prompt.py` | Use `device_map="auto"` on CUDA | Better GPU memory management |
| `apex_auto_prompt.py` | Enhanced error messages | Help users diagnose issues |
| `apex_auto_prompt.py` | Add try/except blocks with guidance | Graceful fallback with tips |
| `apex_random_prompt.py` | Fix random selection bug | Proper randomization |
| `__init__.py` | Update imports for renamed file | Support apex_random_prompt.py |
| `requirements.txt` | Add transformers, accelerate | LLM dependencies |
| `TROUBLESHOOTING.md` | Created comprehensive guide | User support |
| `QUICK_FIX.md` | This file | Quick reference |

---

## 💡 Pro Tips

1. **First time setup:** Let the model download complete before testing (check console for download progress).
2. **Performance:** GPU mode is 10-30x faster than CPU for LLM refinement.
3. **Memory:** Model uses ~4GB VRAM (GPU) or ~8GB RAM (CPU).
4. **Speed vs Quality:** Lower `max_tokens` for faster results, higher for more detailed prompts.
5. **Fallback:** If LLM fails, the node automatically uses rule-based processing (you still get output).

---

## 📞 Still Having Issues?

Include this info when reporting:
```bash
# Run these and share output:
python --version
python -c "import torch; print(f'PyTorch: {torch.__version__}, CUDA: {torch.cuda.is_available()}')"
python test_imports.py
```

All systems are now working correctly with better error handling! 🎉
