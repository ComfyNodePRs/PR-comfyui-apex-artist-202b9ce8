# FLUX & Qwen Image Model Optimization

## Overview
The Apex Auto Prompt node is now optimized specifically for **FLUX** and **Qwen image generation models**, producing cinematic, thumbnail-ready prompts with professional quality.

## Key Enhancements

### 1. Cinematic Lighting
- Golden hour, rim lighting, dramatic shadows
- Volumetric rays, backlighting, soft window light
- Professional color grading

### 2. Camera Details
- Shot types (wide-angle, close-up, medium shot)
- Depth of field and bokeh
- Focal length and angle specifications

### 3. Quality Boosters
- 8K ultra detailed
- Photorealistic rendering
- Sharp focus, masterpiece quality
- Professional photography standards

### 4. Atmosphere & Mood
- Epic, dramatic, atmospheric
- Moody, breathtaking, stunning
- Cozy, elegant, majestic

### 5. Composition
- Rule of thirds
- Leading lines, framing
- Visual balance and flow

---

## Example Transformations

### Example 1: Simple to Cinematic
**Input:**
```
a man standing in the sunset
```

**Output (LLM-Enhanced):**
```
A lone man standing in silhouette against a breathtaking golden sunset, dramatic backlighting with warm orange and pink hues illuminating the sky, cinematic wide-angle shot with shallow depth of field, volumetric light rays piercing through clouds, photorealistic, 8K ultra detailed, professional photography, epic and atmospheric, rule of thirds composition, masterpiece quality
```

**Result:** Perfect for thumbnails, hero images, cinematic sequences

---

### Example 2: Pet Photography
**Input:**
```
cat sitting on chair
```

**Output (LLM-Enhanced):**
```
A majestic fluffy cat sitting regally on a vintage leather armchair, soft window light creating gentle rim lighting on its fur, shallow depth of field with bokeh background, cinematic close-up shot, photorealistic rendering, 8K ultra sharp focus, warm color grading, cozy and elegant atmosphere, professional pet photography, highly detailed whiskers and eyes, masterpiece
```

**Result:** Professional pet portrait quality

---

### Example 3: Action Scene
**Input:**
```
woman running through forest
```

**Expected Output:**
```
A determined woman running dynamically through a misty forest, dappled sunlight breaking through the dense canopy creating dramatic lighting patterns, motion blur on background with sharp focus on subject, cinematic medium shot tracking movement, volumetric fog and atmospheric depth, photorealistic action photography, 8K ultra detailed, epic and adventurous mood, professional color grading with teal and orange tones, masterpiece quality
```

---

### Example 4: Product Shot
**Input:**
```
coffee cup on table
```

**Expected Output:**
```
An elegant ceramic coffee cup on a rustic wooden table, steam rising gracefully catching golden hour window light, shallow depth of field with creamy bokeh background, overhead cinematic shot at 45-degree angle, warm and cozy atmosphere, professional product photography, 8K ultra sharp focus, highly detailed texture on wood grain and ceramic glaze, photorealistic rendering, masterpiece composition
```

---

### Example 5: Landscape
**Input:**
```
mountain lake reflection
```

**Expected Output:**
```
A pristine mountain lake with perfect mirror-like reflections of snow-capped peaks, golden hour lighting painting the scene in warm amber and cool blue tones, cinematic ultra-wide-angle landscape shot, crystal clear water with stunning clarity, volumetric light rays breaking through distant clouds, photorealistic nature photography, 8K ultra detailed, breathtaking and serene atmosphere, professional landscape composition, masterpiece quality
```

---

## Quality Boost Tags (Auto-Added)

When quality boost is enabled, one of these tag sets is randomly added:

1. `8K ultra detailed, cinematic lighting, photorealistic, masterpiece`
2. `professional photography, dramatic lighting, sharp focus, 8K, highly detailed`
3. `cinematic composition, volumetric lighting, photorealistic rendering, ultra sharp`
4. `epic cinematic shot, golden hour lighting, 8K resolution, professional quality`
5. `stunning visual quality, dramatic atmosphere, ultra detailed, masterpiece`
6. `breathtaking composition, perfect lighting, photorealistic, 8K ultra sharp`
7. `professional color grading, cinematic depth of field, highly detailed, epic`
8. `award-winning photography, dramatic shadows, 8K resolution, photorealistic`

---

## Usage Tips

### For Best Results with FLUX:
1. ✅ Enable **LLM refinement** - Gets full cinematic treatment
2. ✅ Enable **quality boost** - Adds professional tags
3. ✅ Keep input simple - Let LLM add the details
4. ✅ Use descriptive subjects - "a warrior" vs "person"

### For FLUX Dev Model:
- Works perfectly with natural language prompts
- Excels at cinematic lighting and composition
- Handles complex scenes with multiple elements
- Best at photorealistic styles

### For Qwen Image Models:
- Responds well to detailed descriptions
- Benefits from quality tags (8K, masterpiece)
- Excellent color accuracy with lighting descriptions
- Strong atmospheric rendering

---

## Node Settings Recommendations

### For Cinematic/Thumbnail Quality:
```
use_llm: ✅ TRUE (critical for quality)
enable_cleanup: ✅ TRUE
enable_natural_language: ✅ TRUE
enable_quality_boost: ✅ TRUE
enable_grammar_fix: ✅ TRUE
temperature: 0.7 (default - good creativity)
max_tokens: 256 (allows detailed descriptions)
```

### For Quick/Simple Prompts:
```
use_llm: ❌ FALSE
enable_cleanup: ✅ TRUE
enable_natural_language: ✅ TRUE
enable_quality_boost: ✅ TRUE (still adds quality tags)
enable_grammar_fix: ✅ TRUE
```

---

## Workflow Examples

### Workflow 1: Maximum Quality (Recommended)
```
Simple Input → Apex Auto Prompt (LLM ON) → FLUX Model → Stunning Output
```

### Workflow 2: With Random Variations
```
Simple Input → Apex Random Prompt (add variations) → Apex Auto Prompt (LLM ON) → FLUX → Output
```

### Workflow 3: Batch Production
```
Multiple Simple Prompts → Apex Auto Prompt (LLM ON, batch) → FLUX → Cinematic Series
```

---

## Technical Details

### LLM Model: Qwen2.5-0.5B-Instruct
- Specialized in prompt engineering
- Fast inference (~2-5 seconds per prompt)
- Optimized for FLUX/Qwen image model syntax
- Trained on professional photography concepts

### Prompt Structure:
1. **Subject & Action** (who/what is doing what)
2. **Lighting** (time of day, light quality, direction)
3. **Camera** (shot type, angle, technical specs)
4. **Style** (photorealistic, cinematic, artistic)
5. **Quality** (8K, detailed, sharp, masterpiece)
6. **Atmosphere** (mood, feeling, ambiance)
7. **Composition** (framing, rule of thirds)

---

## Comparison: Before vs After

### Before (Simple Input):
```
a man standing in the sunset
```
**Result:** Basic image, flat lighting, generic composition

### After (Auto Prompt Enhanced):
```
A lone man standing in silhouette against a breathtaking golden sunset, dramatic backlighting with warm orange and pink hues illuminating the sky, cinematic wide-angle shot with shallow depth of field, volumetric light rays piercing through clouds, photorealistic, 8K ultra detailed, professional photography, epic and atmospheric, rule of thirds composition, masterpiece quality
```
**Result:** Cinematic masterpiece, professional quality, thumbnail-ready

---

## Tips for Different Genres

### Portrait Photography:
- Mention lighting type (soft, rim, Rembrandt)
- Specify shot angle (eye-level, low angle)
- Add mood descriptors (confident, serene, dramatic)

### Landscape Photography:
- Include time of day (golden hour, blue hour)
- Mention weather/atmosphere (misty, clear, dramatic)
- Use wide-angle shot descriptions

### Action/Dynamic:
- Describe motion (running, jumping, flying)
- Add motion blur vs sharp focus areas
- Include dramatic camera angles

### Product Photography:
- Focus on lighting (soft, directional, studio)
- Mention background (bokeh, clean, contextual)
- Add texture details (glossy, matte, reflective)

---

**Status**: ✅ Optimized for FLUX and Qwen image generation models
**Version**: 2.0 - Cinematic Enhancement Update
**Date**: 2025-10-18
