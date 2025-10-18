# Apex Artist Custom Nodes - Troubleshooting Guide

## Common ComfyUI Console Messages Explained

### "Required input is missing: images" / "PreviewImage: Required input is missing: images"

**What it means:**  
A node in your ComfyUI workflow (typically a `PreviewImage` node or similar display node) expects an `images` input, but nothing is connected to that input socket.

**How to fix:**
1. **Inspect your workflow graph:**
   - Look for nodes with red/yellow warning indicators or error badges.
   - Find any `PreviewImage`, `SaveImage`, or other image-consuming nodes.

2. **Connect the missing input:**
   - Drag a connection from an image-producing node (e.g., `Load Image`, `Upscale`, `VAEDecode`, etc.) to the `images` input of the warning node.

3. **Or remove/disable the node:**
   - If you don't need that preview, delete the node or disconnect it from the execution path.

4. **Understand the message:**
   - The warning `Output will be ignored` means ComfyUI won't process that node because it can't run without required inputs.
   - This is **not a critical error** unless you depend on that node's output later in the graph.

---

## Apex Auto Prompt (LLM Mode) Messages

### Model Loading Messages

#### "[Apex Auto Prompt] Loading microsoft/Phi-3.5-mini-instruct..."
**Normal:** First-time model download or model being loaded into memory.  
**First Run:** Downloads ~7.6GB from HuggingFace (one-time, cached afterward).  
**Subsequent Runs:** Loads from cache (~10-60s depending on hardware).

#### HuggingFace Symlink Warning (Windows)
```
UserWarning: `huggingface_hub` cache-system uses symlinks...
```
**What it means:**  
Your Windows system doesn't support symlinks in the HuggingFace cache directory, so files are duplicated instead of symlinked (uses more disk space but still works fine).

**How to fix (optional):**
- **Enable Windows Developer Mode:**  
  Settings → Update & Security → For Developers → Developer Mode (ON)
- **Or run Python as Administrator** (not recommended for security).
- **Or ignore it:** The warning is informational; caching still works.

**Already suppressed:**  
The updated `apex_auto_prompt.py` sets `HF_HUB_DISABLE_SYMLINKS_WARNING=1` by default to avoid repeated warnings.

---

#### "torch_dtype is deprecated! Use dtype instead!"
**What it means:**  
Older transformers API used `torch_dtype`, newer versions prefer `dtype`.

**Already fixed:**  
The updated `apex_auto_prompt.py` uses the modern `dtype` parameter with automatic fallback to `torch_dtype` for older transformers versions.

---

#### "flash-attention package not found..."
```
`flash-attention` package not found, consider installing for better performance: No module named 'flash_attn'.
```
**What it means:**  
The model can optionally use Flash Attention 2 for faster inference, but it's not installed.

**Impact:**  
- Model still works fine without it.
- With flash-attn: ~20-40% faster inference (GPU only).

**How to install (optional):**
```bash
pip install flash-attn --no-build-isolation
```
**Requirements:**
- CUDA-enabled GPU
- Matching CUDA toolkit version with PyTorch
- C++ build tools (Visual Studio on Windows)

**Recommendation:**  
Only install if you need the extra speed and have the build environment. Otherwise, safely ignore.

---

#### "A new version of the following files was downloaded..."
```
A new version of the following files was downloaded from https://huggingface.co/microsoft/Phi-3.5-mini-instruct:
- configuration_phi3.py
- modeling_phi3.py
. Make sure to double-check they do not contain any added malicious code.
```
**What it means:**  
HuggingFace Transformers warns when downloading model code files (security best practice).

**Is this safe?**  
- Yes, for official models from `microsoft/` or other verified organizations.
- The warning is a general security reminder.

**How to avoid:**
- Pin a specific model revision: `"microsoft/Phi-3.5-mini-instruct@main"`
- Or vendor the model files locally after reviewing them.

---

### LLM Refinement Errors

#### "LLM refinement failed - missing dependency: ImportError"
**Cause:** `transformers` or `accelerate` not installed.

**Fix:**
```bash
pip install transformers accelerate
```

---

#### "LLM refinement failed - GPU memory issue: CUDA out of memory"
**Cause:** Not enough VRAM to load the model (~4GB required for FP16).

**Fix (choose one):**
1. **Use rule-based mode:** Set `use_llm=False` in the node.
2. **Reduce max_tokens:** Lower from 256 to 128 or 64.
3. **Close other GPU apps:** Free up VRAM (close games, other models, browsers with hardware acceleration).
4. **Use CPU mode:** Edit `apex_auto_prompt.py` line 39 to force CPU:
   ```python
   cls._device = "cpu"  # Force CPU instead of CUDA
   ```
5. **Upgrade GPU:** Model requires minimum 4GB VRAM (6GB+ recommended).

---

#### "Failed to load LLM model: [error details]"
**Cause:** Transformers library issue or missing dependencies.

**Fix:**
1. **Update transformers:**
   ```bash
   pip install --upgrade transformers accelerate
   ```
2. **Check PyTorch installation:**
   ```bash
   python -c "import torch; print(torch.__version__); print(torch.cuda.is_available())"
   ```
3. **Reinstall if needed:**
   ```bash
   pip install --force-reinstall torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
   ```
   (Replace `cu121` with your CUDA version: `cu118`, `cu121`, or `cpu`)

---

## Apex Random Prompt Issues

### "Random selection always picks the same option"

**Already fixed** in latest version.

**Verify fix:**
```bash
python test_random_prompt.py
```

Expected: Different options selected across 10 runs.

**If still broken:**
- Ensure you have the latest `apex_random_prompt.py` (renamed from `apex_prompt.py`).
- Check that `process_random_brackets()` uses `random.seed()` and `random.choice()`.

---

## Import Failures

### "0.0 seconds (IMPORT FAILED): comfyui-apex-artist"

**Causes:**
1. **Syntax error in Python files**
2. **Missing dependencies**
3. **Incorrect file naming**

**Diagnosis:**
```bash
cd "F:\AI\Python Sandbox\ComfyUI-Sandbox\ComfyUI\custom_nodes\comfyui-apex-artist"
python test_imports.py
```

**Common fixes:**
- **Syntax errors:** Run `python -m py_compile apex_*.py` to check each file.
- **Missing deps:** `pip install -r requirements.txt`
- **File rename issues:** Ensure `__init__.py` imports match actual filenames.

---

## Performance Tips

### Speed Up Model Loading
1. **Keep model in memory:** Don't restart ComfyUI frequently (model stays loaded).
2. **Use GPU:** CUDA is 10-30x faster than CPU for inference.
3. **Lower max_tokens:** Reduce from 256 to 128 for faster generation.
4. **Install flash-attn:** ~20-40% faster (if you have build tools).

### Reduce Memory Usage
1. **Lower max_tokens:** Uses less memory during generation.
2. **Use FP16 on GPU:** Already default (half precision = half memory).
3. **Close other apps:** Free up VRAM before running.
4. **Use CPU mode:** More RAM required (~8GB) but no VRAM needed.

---

## Quick Diagnostics

### Test All Imports
```bash
cd custom_nodes/comfyui-apex-artist
python test_imports.py
```

### Test Random Prompt
```bash
python test_random_prompt.py
```

### Test LLM (downloads model on first run)
```bash
python test_auto_prompt.py
```

### Check Python Environment
```bash
python --version
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
python -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}')"
python -c "import transformers; print(f'Transformers: {transformers.__version__}')"
```

---

## Getting Help

### Include This Information
When reporting issues, include:
1. **Full error message** from ComfyUI console
2. **Python version:** `python --version`
3. **PyTorch version:** `python -c "import torch; print(torch.__version__)"`
4. **CUDA available:** `python -c "import torch; print(torch.cuda.is_available())"`
5. **GPU model** (if using CUDA)
6. **Operating System:** Windows 10/11, Linux, macOS

### Quick Checks
- [ ] Latest code: `git pull` or re-download the custom node
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] ComfyUI restarted after updates
- [ ] No syntax errors: `python -m py_compile apex_*.py`
- [ ] All imports work: `python test_imports.py`

---

## Reference

### System Requirements

**Minimum (CPU mode):**
- 16GB RAM
- 10GB disk space (model cache)
- Python 3.8+

**Recommended (GPU mode):**
- NVIDIA GPU with 6GB+ VRAM
- 16GB+ RAM
- 10GB disk space
- CUDA 11.8 or 12.1
- Python 3.10+

### Dependencies
```
torch>=2.0.0
transformers>=4.36.0
accelerate>=0.25.0
scikit-image>=0.19.0
```

### Model Details
- **Name:** microsoft/Phi-3.5-mini-instruct
- **Size:** 3.8B parameters (~7.6GB download)
- **License:** MIT
- **Context:** 128K tokens
- **Quantization:** FP16 (GPU), FP32 (CPU)
