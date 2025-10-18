# AI Agent Instructions for ComfyUI Apex Artist Nodes

## Project Architecture

This is a **ComfyUI custom node pack** for professional VFX and image processing. All nodes run within ComfyUI's execution graph - they are NOT standalone scripts.

### Core Structure
- `__init__.py` - Central node registry with `NODE_CLASS_MAPPINGS` and `NODE_DISPLAY_NAME_MAPPINGS`
- `apex_*.py` - Individual node implementations (one class per file)
- `web/` - JavaScript UI extensions for interactive widgets (RGB curves, prompt presets)
- `apex_prompt_preset_api.py` - aiohttp API server integrated with ComfyUI's PromptServer

### Data Flow Pattern
**Images**: ComfyUI uses `[batch, height, width, channels]` tensor format (NOT standard PyTorch BCHW). Always permute before/after operations:
```python
# Before PyTorch ops: BHWC → BCHW
image_bchw = image.permute(0, 3, 1, 2)
# After PyTorch ops: BCHW → BHWC  
result = processed.permute(0, 2, 3, 1)
```

**VIDEO type**: Not a tensor! It's a `VideoInput` object with `.get_components().images` method (see `apex_last_frame.py` lines 35-40).

## Critical ComfyUI Node Conventions

### Required Class Structure
```python
class ApexNodeName:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {"image": ("IMAGE",)},
            "optional": {"mask": ("MASK",)}
        }
    
    RETURN_TYPES = ("IMAGE", "STRING")  # Tuple of type names
    RETURN_NAMES = ("output_image", "info")  # Optional display names
    FUNCTION = "process_image"  # Method name to execute
    CATEGORY = "Apex Artist/Effects"
    
    def process_image(self, image, mask=None):
        # Function signature MUST match INPUT_TYPES keys
        return (result_image, info_string)  # Tuple matching RETURN_TYPES
```

### Common Input Types
- `IMAGE`, `MASK`, `LATENT`, `CONDITIONING`, `CLIP`, `VAE`, `MODEL`
- `STRING`, `INT`, `FLOAT`, `BOOLEAN`
- Custom widgets: Use tuple format like `(["option1", "option2"], {"default": "option1"})`

## Project-Specific Patterns

### 1. Random Selection in Prompts (`apex_prompt.py`)
Bracket syntax for random choice: `[option1, option2, option3]` 
- Uses `time.time()` + counter seeding for independent randomization per bracket
- Re-seeds on EACH bracket to avoid same-seed issues within single execution

### 2. Web UI Integration
JavaScript widgets register via `app.registerExtension()` and implement custom rendering:
- `apex_rgb_curve.js` - Interactive curve editor with Hermite interpolation
- Must export via `WEB_DIRECTORY = "./web"` in `__init__.py`

### 3. Separable Convolution Pattern
All blur operations use 1D kernel separation for performance (see `apex_blur.py` lines 160-195):
```python
# Apply 1D kernel horizontally then vertically (10x faster than 2D)
horizontal = F.conv2d(image, kernel_h, padding=(0, padding))
vertical = F.conv2d(horizontal, kernel_v, padding=(padding, 0))
```

### 4. Performance Optimizations
- Limit blur samples: `samples = min(max(int(radius // 3), 3), 6)` (zoom/radial blur)
- Use `F.grid_sample()` for geometric transforms (radial, zoom, spin blur)
- Avoid CPU loops - vectorize with `torch.meshgrid()` and batch operations

## Development Workflows

### Adding New Nodes
1. Create `apex_nodename.py` with class following conventions above
2. Import in `__init__.py`: `from .apex_nodename import ApexNodeName`
3. Add to both `NODE_CLASS_MAPPINGS` and `NODE_DISPLAY_NAME_MAPPINGS`
4. If needs UI, create `web/apex_nodename.js` with widget registration

### Testing
- No unit tests in codebase - manual testing in ComfyUI workflow required
- Test tensor shapes: Always verify `image.shape` is `[B, H, W, C]` before/after ops
- VIDEO inputs: Test with Load Video node output, verify `.get_components()` works

### Version Updates
Run `update_version.py` to bump version in `comfyui.yaml` and `manifest.json`

## Common Pitfalls

❌ **Wrong tensor format**: ComfyUI uses BHWC, not BCHW
❌ **Treating VIDEO as tensor**: Must use `.get_components().images` 
❌ **Function signature mismatch**: Method parameters must exactly match `INPUT_TYPES` keys
❌ **Returning wrong tuple length**: Must match `RETURN_TYPES` count
❌ **CPU-intensive loops**: Use vectorized PyTorch operations instead
❌ **Not clamping outputs**: Always `torch.clamp(result, 0, 1)` for IMAGE outputs

## Key Examples
- **Tensor manipulation**: `apex_smart_resize.py` lines 368-390 (interpolation modes)
- **VIDEO handling**: `apex_last_frame.py` lines 30-48 (VideoInput components)
- **Custom widget**: `web/apex_rgb_curve.js` (interactive curve editor)
- **API integration**: `apex_prompt_preset_api.py` (aiohttp routes with PromptServer)
- **Separable convolution**: `apex_blur.py` lines 160-195 (Gaussian blur optimization)
