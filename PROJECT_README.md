# ComfyUI Apex Artist Node Pack

## Overview
Professional VFX and image processing custom nodes for ComfyUI, including:
- Cinematic prompt refinement (LLM-powered)
- Random/preset prompt generation
- Advanced image effects and blending

## Key Features
- Qwen2.5-0.5B-Instruct LLM for prompt engineering
- Seed-based randomization for reproducible results
- Web UI widgets for interactive editing
- Optimized tensor/image handling for ComfyUI

## Node Details

### Apex Auto Prompt
- Refines and expands prompts using a small, fast LLM (Qwen2.5-0.5B-Instruct)
- Always uses LLM for cinematic, professional output
- Accepts a `seed` parameter for reproducible randomization
- Cleans up output (removes quotes, markdown, and artifacts)
- Designed for thumbnail-ready, high-impact prompt engineering
- Temperature and max_tokens options for creative control

### Apex Random Prompt
- Generates prompts using bracket syntax for random selection
- Supports seed parameter for reproducible random choices
- Handles prompt presets and bracket expansion
- Fixes seed=None bug for reliable INT conversion
- Output is suitable for further refinement or direct use

## Usage
- Place nodes in ComfyUI's custom_nodes directory
- Use the UI to configure prompt, seed, and quality options
- For reproducible results, set the seed value in both nodes
- For cinematic output, use short scene descriptions or tag lists

## Documentation
All technical and troubleshooting info from previous .md files is consolidated here. For migration details, see below.

## Migration Notes
- All test_*.py files removed for production
- All .md files consolidated into this README
- For legacy details, refer to git history

## Contact
ApexArtist (GitHub)
