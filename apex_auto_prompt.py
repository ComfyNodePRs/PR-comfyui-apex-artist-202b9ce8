"""
Apex Auto Prompt Node
Automatically refines and enhances prompts with intelligent processing using Phi-3.5-mini LLM
"""

import os
import json
import torch
import random
import re
from typing import Dict, List, Optional, Any
from transformers import AutoModelForCausalLM, AutoTokenizer
import folder_paths

class ApexAutoPrompt:
    """
    Auto prompt enhancement node with Qwen2.5-0.5B LLM integration.
    Features:
    - LLM-powered prompt refinement
    - Clean up whitespace and punctuation
    - Convert tags to natural language
    - Add quality enhancements
    - Grammar fixes
    - Random bracket selection
    """
    
    # Class-level cache for model and tokenizer
    _model = None
    _tokenizer = None
    _model_name = "Qwen/Qwen2.5-0.5B-Instruct"  # ~500MB, fast and efficient
    _device = None
    
    @classmethod
    def load_model(cls):
        """Lazy load the model only when needed."""
        if cls._model is None:
            print(f"[Apex Auto Prompt] Loading {cls._model_name}...")
            # Enable HuggingFace download progress and info
            os.environ["TRANSFORMERS_VERBOSITY"] = "info"
            import logging
            logging.basicConfig(level=logging.INFO)
            
            # Determine device
            cls._device = "cuda" if torch.cuda.is_available() else "cpu"
            
            # Set cache directory to custom_node's models folder (keeps everything self-contained)
            current_dir = os.path.dirname(os.path.abspath(__file__))
            models_cache = os.path.join(current_dir, "models")
            os.makedirs(models_cache, exist_ok=True)
            os.environ["HF_HOME"] = models_cache
            print(f"[Apex Auto Prompt] Models will be cached in: {models_cache}")
            
            # Quiet a noisy HF warning about symlinks on Windows (non-critical)
            # Users who prefer to see the warning can remove this line.
            os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

            # Load tokenizer
            cls._tokenizer = AutoTokenizer.from_pretrained(
                cls._model_name,
                trust_remote_code=True
            )

            # Choose dtype (newer transformers use `dtype` instead of `torch_dtype`)
            dtype = torch.float16 if cls._device == "cuda" else torch.float32

            # Prefer device_map='auto' on CUDA for best distribution and memory handling.
            # On CPU we load to CPU directly.
            device_map = "auto" if cls._device == "cuda" else None

            try:
                # Primary: use modern `dtype` parameter and device_map
                if device_map is not None:
                    cls._model = AutoModelForCausalLM.from_pretrained(
                        cls._model_name,
                        dtype=dtype,
                        device_map=device_map,
                        trust_remote_code=True,
                        low_cpu_mem_usage=True
                    )
                else:
                    # CPU path: load without device_map and move to CPU
                    cls._model = AutoModelForCausalLM.from_pretrained(
                        cls._model_name,
                        dtype=dtype,
                        trust_remote_code=True,
                        low_cpu_mem_usage=True
                    )
                    cls._model.to("cpu")

            except TypeError:
                # Fallback for older transformers versions that expect torch_dtype
                print("[Apex Auto Prompt] Falling back to older from_pretrained args (torch_dtype/device_map)")
                torch_dtype = torch.float16 if cls._device == "cuda" else torch.float32
                try:
                    cls._model = AutoModelForCausalLM.from_pretrained(
                        cls._model_name,
                        torch_dtype=torch_dtype,
                        device_map=device_map if device_map is not None else None,
                        trust_remote_code=True,
                        low_cpu_mem_usage=True
                    )
                except Exception as e:
                    # Last-resort: load to CPU without fancy options
                    print(f"[Apex Auto Prompt] Model load with device_map failed: {e}\nLoading model to CPU as a fallback...")
                    cls._model = AutoModelForCausalLM.from_pretrained(
                        cls._model_name,
                        trust_remote_code=True,
                        low_cpu_mem_usage=True
                    )
                    cls._model.to("cpu")
            
            cls._model.eval()
            print(f"[Apex Auto Prompt] Model loaded on {cls._device}")
        
        return cls._model, cls._tokenizer, cls._device
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_text": ("STRING", {"multiline": True, "default": ""}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),
                "enable_cleanup": ("BOOLEAN", {"default": True}),
                "enable_natural_language": ("BOOLEAN", {"default": True}),
                "enable_quality_boost": ("BOOLEAN", {"default": True}),
                "enable_grammar_fix": ("BOOLEAN", {"default": True}),
                "temperature": ("FLOAT", {"default": 0.7, "min": 0.1, "max": 2.0, "step": 0.1}),
                "max_tokens": ("INT", {"default": 256, "min": 64, "max": 512, "step": 32}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("refined_prompt",)
    FUNCTION = "refine_prompt"
    CATEGORY = "Apex Artist/Text"

    def refine_prompt(self, input_text: str, seed: int = 0,
                     enable_cleanup: bool = True, enable_natural_language: bool = True, 
                     enable_quality_boost: bool = True, enable_grammar_fix: bool = True,
                     temperature: float = 0.7, max_tokens: int = 256) -> tuple:
        """Automatically refine and enhance the prompt."""
        
        if not input_text.strip():
            return ("",)
        
        refined = input_text
        
        # Always use LLM for intelligent refinement
        try:
            refined = self.refine_with_llm(refined, temperature, max_tokens, seed)
        except ImportError as e:
            print(f"[Apex Auto Prompt] LLM refinement failed - missing dependency: {e}")
            print("[Apex Auto Prompt] Install transformers and accelerate: pip install transformers accelerate")
            print("[Apex Auto Prompt] Falling back to rule-based processing...")
        except RuntimeError as e:
            error_msg = str(e).lower()
            if "out of memory" in error_msg or "cuda" in error_msg:
                print(f"[Apex Auto Prompt] LLM refinement failed - GPU memory issue: {e}")
                print("[Apex Auto Prompt] Try: (1) Lower max_tokens, or (2) Close other GPU apps")
            else:
                print(f"[Apex Auto Prompt] LLM refinement failed (runtime error): {e}")
            print("[Apex Auto Prompt] Falling back to rule-based processing...")
        except Exception as e:
            print(f"[Apex Auto Prompt] LLM refinement failed: {e}")
            print("[Apex Auto Prompt] Falling back to rule-based processing...")
        
        # Step 3: Clean up whitespace and punctuation
        if enable_cleanup:
            refined = self.cleanup_text(refined)
        
        # Step 4: Convert tag-style to natural language
        # (LLM always does this, so skip)
        
        # Step 5: Add quality enhancements
        # (LLM always does this, so skip)
        
        # Step 6: Grammar fixes
        if enable_grammar_fix:
            refined = self.fix_grammar(refined)
        
        # Final cleanup
        refined = re.sub(r'\s+', ' ', refined).strip()
        
        return (refined,)
    
    def refine_with_llm(self, text: str, temperature: float = 0.7, max_tokens: int = 256, seed: int = 0) -> str:
        """Refine prompt using Qwen2.5-0.5B LLM with seed for reproducibility."""
        if not text or not text.strip():
            print("[Apex Auto Prompt] Warning: Empty input text provided to LLM refinement")
            return text
        
        try:
            model, tokenizer, device = self.load_model()
        except Exception as e:
            print(f"[Apex Auto Prompt] Failed to load LLM model: {e}")
            print("[Apex Auto Prompt] Check that transformers and accelerate are installed")
            raise
        
        # Create system prompt optimized for FLUX and Qwen image models (cinematic, high-quality)
        system_prompt = """You are an expert prompt engineer for FLUX and Qwen image generation models. Transform simple prompts into cinematic, professional-quality descriptions perfect for thumbnails and high-end visuals.

CRITICAL REQUIREMENTS:
- START with main subject and action
- ADD cinematic lighting (golden hour, rim lighting, dramatic shadows, volumetric rays)
- INCLUDE camera details (shot type, angle, focal length, depth of field)
- SPECIFY art style (photorealistic, cinematic, professional photography)
- ADD quality boosters (8K, ultra detailed, sharp focus, masterpiece)
- DESCRIBE atmosphere and mood (epic, moody, atmospheric, dramatic)
- MENTION composition (rule of thirds, leading lines, framing)
- IF the prompt contains quoted text (e.g. "Title song"), add a cinematic bold title font overlay in the image, positioned for maximum impact
- Keep core subject intact, enhance with professional details
- Output ONLY the enhanced prompt, no explanations

EXAMPLE TRANSFORMATIONS:
Input: "a man standing in the sunset"
Output: A lone man standing in silhouette against a breathtaking golden sunset, dramatic backlighting with warm orange and pink hues illuminating the sky, cinematic wide-angle shot with shallow depth of field, volumetric light rays piercing through clouds, photorealistic, 8K ultra detailed, professional photography, epic and atmospheric, rule of thirds composition, masterpiece quality

Input: "cat sitting on chair"
Output: "A majestic fluffy cat sitting regally on a vintage leather armchair, soft window light creating gentle rim lighting on its fur, shallow depth of field with bokeh background, cinematic close-up shot, photorealistic rendering, 8K ultra sharp focus, warm color grading, cozy and elegant atmosphere, professional pet photography, highly detailed whiskers and eyes, masterpiece"

Input: "a car in highway"
Output: "A sleek sports car driving along a winding highway, glistening wet road reflecting the morning light, surrounded by lush greenery and dramatic rocky outcrops, cinematic wide-angle shot with dynamic motion blur, professional photography, 8K ultra detailed, sharp focus on the car, atmospheric lighting, modern cityscape in the background, masterpiece quality, rule of thirds composition, epic and vibrant mood"

Input: '"Title song"'
Output: 'Cinematic bold title font overlay reading "Title song" positioned for maximum visual impact (top, center, or bottom as best fits the composition), high contrast, elegant and impactful, perfect for a thumbnail or poster, photorealistic, 8K ultra detailed, masterpiece quality'

Now transform the user's prompt following these principles:"""

        user_prompt = f"{text}"
        
        # Format for chat template (works with Qwen, Phi, and most instruction models)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        # Set seed for reproducible generation
        import random
        import torch
        random.seed(seed)
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        
        # Generate
        try:
            inputs = tokenizer.apply_chat_template(
                messages,
                add_generation_prompt=True,
                return_tensors="pt"
            ).to(device)
            # Explicit attention mask for reliable generation
            attention_mask = torch.ones_like(inputs)
        except Exception as e:
            print(f"[Apex Auto Prompt] Failed to prepare LLM inputs: {e}")
            raise
        try:
            with torch.no_grad():
                outputs = model.generate(
                    inputs,
                    attention_mask=attention_mask,
                    max_new_tokens=max_tokens,
                    temperature=temperature,
                    do_sample=True,
                    top_p=0.9,
                    pad_token_id=tokenizer.eos_token_id
                )
        except RuntimeError as e:
            if "out of memory" in str(e).lower():
                print(f"[Apex Auto Prompt] GPU out of memory during generation")
                print(f"[Apex Auto Prompt] Try reducing max_tokens (current: {max_tokens}) or use CPU")
            raise
        
        # Decode only the generated part
        generated_text = tokenizer.decode(outputs[0][inputs.shape[1]:], skip_special_tokens=True)
        
        # Clean up the output
        refined = generated_text.strip()
        # Remove outer quotes if present
        if (refined.startswith('"') and refined.endswith('"')) or (refined.startswith("'") and refined.endswith("'")):
            refined = refined[1:-1].strip()
        # Remove common LLM artifacts
        if refined.startswith(("Here", "Sure", "Refined prompt:")):
            # Extract just the prompt part
            lines = refined.split('\n')
            for line in lines:
                if line and not line.startswith(("Here", "Sure", "Refined", "Prompt:")):
                    refined = line.strip()
                    break
        return refined if refined else text
    
    def cleanup_text(self, text: str) -> str:
        """Clean up whitespace and punctuation."""
        cleaned = text
        
        # Multiple spaces to single
        cleaned = re.sub(r'\s+', ' ', cleaned)
        # Normalize comma spacing
        cleaned = re.sub(r'\s*,\s*', ', ', cleaned)
        # Remove duplicate commas
        cleaned = re.sub(r',+', ',', cleaned)
        # Normalize period spacing
        cleaned = re.sub(r'\s*\.\s*', '. ', cleaned)
        # Remove trailing punctuation
        cleaned = cleaned.strip().rstrip(',. ')
        
        return cleaned
    
    def convert_to_natural_language(self, text: str) -> str:
        """Convert tag-style prompts to natural language."""
        # Split by commas to get individual elements
        elements = [e.strip() for e in text.split(',') if e.strip()]
        
        # Check if it looks like tags (short phrases)
        if len(elements) < 2:
            return text
        
        is_tag_style = all(len(e.split()) <= 4 for e in elements[:5]) if len(elements) >= 3 else False
        
        if not is_tag_style:
            return text
        
        # Convert tags to natural sentence
        main_subject = elements[0]
        
        # Add article if missing
        if not main_subject.lower().startswith(('a ', 'an ', 'the ')):
            if main_subject[0].lower() in 'aeiou':
                main_subject = f"An {main_subject}"
            else:
                main_subject = f"A {main_subject}"
        
        # Connect remaining elements naturally
        if len(elements) > 1:
            descriptors = elements[1:]
            natural_text = main_subject
            
            for i, desc in enumerate(descriptors):
                if i == 0:
                    natural_text += f" {desc}"
                elif any(word in desc.lower() for word in ['with', 'in', 'on', 'at', 'by', 'wearing', 'holding']):
                    natural_text += f", {desc}"
                else:
                    natural_text += f", with {desc}"
            
            return natural_text
        
        return text
    
    def add_quality_boost(self, text: str) -> str:
        """Add quality enhancement tags optimized for FLUX and Qwen models."""
        quality_tags = [
            "8K ultra detailed, cinematic lighting, photorealistic, masterpiece",
            "professional photography, dramatic lighting, sharp focus, 8K, highly detailed",
            "cinematic composition, volumetric lighting, photorealistic rendering, ultra sharp",
            "epic cinematic shot, golden hour lighting, 8K resolution, professional quality",
            "stunning visual quality, dramatic atmosphere, ultra detailed, masterpiece",
            "breathtaking composition, perfect lighting, photorealistic, 8K ultra sharp",
            "professional color grading, cinematic depth of field, highly detailed, epic",
            "award-winning photography, dramatic shadows, 8K resolution, photorealistic"
        ]
        
        # Check if already has quality descriptors
        has_quality = any(q in text.lower() for q in [
            "8k", "detailed", "professional", "quality", "sharp", "cinematic", 
            "perfect", "masterpiece", "photorealistic", "ultra", "epic"
        ])
        
        # Add quality boost if not present (FLUX/Qwen models benefit from quality tags)
        if not has_quality:
            import time
            random_factor = int(time.time() * 1000) % len(quality_tags)
            selected_quality = quality_tags[random_factor % len(quality_tags)]
            text = f"{text}, {selected_quality}"
        
        return text
    
    def fix_grammar(self, text: str) -> str:
        """Fix common grammar issues."""
        fixed = text
        
        # Capitalize first letter
        if fixed:
            fixed = fixed[0].upper() + fixed[1:] if len(fixed) > 1 else fixed.upper()
        
        # Fix a/an usage
        fixed = re.sub(r'\ba\s+([aeiouAEIOU])', r'an \1', fixed)
        fixed = re.sub(r'\ban\s+([^aeiouAEIOU])', r'a \1', fixed)
        
        # Remove redundant words
        fixed = re.sub(r'\b(very very|really really)\b', lambda m: m.group(0).split()[0], fixed)
        
        # Remove double commas
        fixed = re.sub(r',\s*,', ',', fixed)
        
        # Add period to longer sentences
        if fixed and not fixed[-1] in '.!?':
            if len(fixed.split()) > 5:
                fixed += "."
        
        return fixed

# Node registration
NODE_CLASS_MAPPINGS = {
    "ApexAutoPrompt": ApexAutoPrompt
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ApexAutoPrompt": "Apex Auto Prompt"
}
