# Models Directory

## Overview
LLM models for Apex Auto Prompt are automatically downloaded to this custom node's local directory, making everything self-contained and portable.

## Download Location
```
comfyui-apex-artist/
├── models/                           ← Models cache here (auto-created)
│   ├── hub/
│   │   └── models--Qwen--Qwen2.5-0.5B-Instruct/
│   │       ├── blobs/               ← Actual model files (~500MB)
│   │       ├── refs/
│   │       └── snapshots/
│   └── ...
├── apex_auto_prompt.py
└── ...
```

## Benefits
- ✅ **Self-contained**: Model stays with the custom node
- ✅ **Portable**: Move the whole folder, model comes with it
- ✅ **Easy cleanup**: Delete custom node = delete models
- ✅ **No system pollution**: Doesn't clutter your home directory
- ✅ **Pre-bundled**: Model included in repo (~500MB), works immediately
- ✅ **No download wait**: Users can start using the node right away

## Current Model
**Qwen/Qwen2.5-0.5B-Instruct** (~1GB total)
- **Format**: SafeTensors (safe, fast, modern)
- **Main file**: model.safetensors (988 MB)
- **Additional files**: tokenizer.json, vocab.json, configs (~12 MB)
- Downloads on first use
- Cached for future runs
- Fast and efficient

## Disk Space
The `models/` folder will contain:
- **Current**: ~1GB (Qwen2.5-0.5B in SafeTensors format)
  - model.safetensors: 988 MB
  - Tokenizer files: ~12 MB
- **If you switch models**: Each additional model adds its size

## Manual Management

### To delete cached models (free up space):
```powershell
# Delete the entire models cache
Remove-Item -Recurse -Force "f:\AI\Python Sandbox\ComfyUI-Sandbox\ComfyUI\custom_nodes\comfyui-apex-artist\models"

# Model will re-download on next use
```

### To check cache size:
```powershell
Get-ChildItem "f:\AI\Python Sandbox\ComfyUI-Sandbox\ComfyUI\custom_nodes\comfyui-apex-artist\models" -Recurse | Measure-Object -Property Length -Sum | Select-Object @{Name="Size (MB)";Expression={[math]::Round($_.Sum / 1MB, 2)}}
```

### To pre-download model:
```powershell
# Activate ComfyUI environment
& "F:/AI/Python Sandbox/ComfyUI-Sandbox/ComfyUI/.venv/Scripts/Activate.ps1"

# Run the download script
python download_model.py

# Then commit to git
git add models/
git commit -m "Add Qwen2.5-0.5B model (~500MB)"
git push
```

Or manually:
```powershell
# Set cache location and download
$env:HF_HOME = "f:\AI\Python Sandbox\ComfyUI-Sandbox\ComfyUI\custom_nodes\comfyui-apex-artist\models"
python -c "from transformers import AutoModelForCausalLM; AutoModelForCausalLM.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct')"
```

## Changing Models
See `MODEL_OPTIONS.md` for alternative models. When you change the model in `apex_auto_prompt.py`, the new model will download to the same `models/` folder.

## Technical Details
- Uses HuggingFace `transformers` library
- Sets `HF_HOME` environment variable to this directory
- Models are stored in standard HuggingFace cache structure
- Symlinks are disabled on Windows (prevents warning)

---

**Note**: This folder is automatically created and managed by the node. You don't need to do anything manually unless you want to clean up old models.
