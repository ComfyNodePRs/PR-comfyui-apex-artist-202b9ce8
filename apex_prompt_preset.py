"""
Apex Prompt Preset Selector Node
Professional prompt preset system with hierarchical categories, search, and dynamic management.
"""

import os
import json
import torch
from typing import Dict, List, Optional, Any

class ApexPromptPreset:
    """
    Advanced prompt preset selector with categorization, search, and management features.
    """
    
    def __init__(self):
        self.presets_file = os.path.join(os.path.dirname(__file__), "prompt_presets.json")
        self.presets = self.load_presets()
    
    @classmethod
    def INPUT_TYPES(cls):
        instance = cls()
        categories = instance.get_categories()
        preset_options = instance.get_all_preset_names()
        
        return {
            "required": {
                "category": (categories, {"default": "General"}),
                "preset_name": (preset_options, {"default": preset_options[0] if preset_options else "None"}),
                "output_mode": (["Replace", "Prepend", "Append"], {"default": "Replace"}),
            },
            "optional": {
                "input_text": ("STRING", {"multiline": True, "default": ""}),
                "custom_prefix": ("STRING", {"default": ""}),
                "custom_suffix": ("STRING", {"default": ""}),
                "weight_multiplier": ("FLOAT", {"default": 1.0, "min": 0.1, "max": 2.0, "step": 0.1}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("prompt", "category_info", "preset_info")
    FUNCTION = "apply_preset"
    CATEGORY = "Apex Artist/Text"

    def load_presets(self) -> Dict[str, Any]:
        """Load presets from JSON file, create default if not exists."""
        if os.path.exists(self.presets_file):
            try:
                with open(self.presets_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading presets: {e}")
                return self.get_default_presets()
        else:
            presets = self.get_default_presets()
            self.save_presets(presets)
            return presets

    def save_presets(self, presets: Dict[str, Any]) -> None:
        """Save presets to JSON file."""
        try:
            with open(self.presets_file, 'w', encoding='utf-8') as f:
                json.dump(presets, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving presets: {e}")

    def get_default_presets(self) -> Dict[str, Any]:
        """Get comprehensive default preset collection."""
        return {
            "General": {
                "High Quality": {
                    "prompt": "masterpiece, best quality, ultra-detailed, 8k resolution, professional photography",
                    "description": "General high-quality enhancement prompt",
                    "tags": ["quality", "detail", "professional"],
                    "weight": 1.2
                },
                "Cinematic": {
                    "prompt": "cinematic lighting, dramatic composition, film grain, depth of field, bokeh",
                    "description": "Cinematic movie-like aesthetic",
                    "tags": ["cinematic", "dramatic", "film"],
                    "weight": 1.1
                },
                "Artistic": {
                    "prompt": "artistic, stylized, creative composition, vibrant colors, expressive",
                    "description": "General artistic enhancement",
                    "tags": ["artistic", "creative", "vibrant"],
                    "weight": 1.0
                }
            },
            "Photography": {
                "Portrait Professional": {
                    "prompt": "professional portrait, studio lighting, sharp focus, 85mm lens, natural skin texture, high resolution",
                    "description": "Professional portrait photography setup",
                    "tags": ["portrait", "professional", "studio"],
                    "weight": 1.2
                },
                "Landscape Epic": {
                    "prompt": "epic landscape, golden hour lighting, wide angle, HDR, dramatic sky, natural colors",
                    "description": "Epic landscape photography",
                    "tags": ["landscape", "nature", "epic"],
                    "weight": 1.1
                },
                "Street Photography": {
                    "prompt": "street photography, candid moment, urban environment, natural lighting, documentary style",
                    "description": "Authentic street photography aesthetic",
                    "tags": ["street", "urban", "documentary"],
                    "weight": 1.0
                }
            },
            "Art Styles": {
                "Oil Painting": {
                    "prompt": "oil painting, thick brushstrokes, rich textures, classical technique, fine art",
                    "description": "Traditional oil painting style",
                    "tags": ["oil", "painting", "classical"],
                    "weight": 1.3
                },
                "Watercolor": {
                    "prompt": "watercolor painting, soft washes, flowing colors, paper texture, delicate details",
                    "description": "Watercolor painting technique",
                    "tags": ["watercolor", "soft", "flowing"],
                    "weight": 1.2
                },
                "Digital Art": {
                    "prompt": "digital art, clean lines, vibrant colors, modern aesthetic, detailed rendering",
                    "description": "Modern digital artwork style",
                    "tags": ["digital", "modern", "clean"],
                    "weight": 1.1
                }
            },
            "Atmosphere": {
                "Moody Dark": {
                    "prompt": "moody atmosphere, dark lighting, shadows, mysterious, atmospheric depth",
                    "description": "Dark and mysterious mood",
                    "tags": ["dark", "moody", "mysterious"],
                    "weight": 1.2
                },
                "Bright Cheerful": {
                    "prompt": "bright lighting, cheerful atmosphere, vibrant colors, positive mood, sunny",
                    "description": "Bright and positive atmosphere",
                    "tags": ["bright", "cheerful", "positive"],
                    "weight": 1.1
                },
                "Dreamy Ethereal": {
                    "prompt": "dreamy atmosphere, soft lighting, ethereal mood, gentle colors, fantasy-like",
                    "description": "Dreamy and ethereal feeling",
                    "tags": ["dreamy", "ethereal", "fantasy"],
                    "weight": 1.0
                }
            },
            "Technical": {
                "Ultra High Detail": {
                    "prompt": "ultra high resolution, extreme detail, sharp focus, crystal clear, pixel perfect",
                    "description": "Maximum technical quality",
                    "tags": ["detail", "sharp", "technical"],
                    "weight": 1.4
                },
                "HDR Enhanced": {
                    "prompt": "HDR, high dynamic range, enhanced contrast, rich colors, balanced exposure",
                    "description": "HDR processing enhancement",
                    "tags": ["HDR", "contrast", "enhanced"],
                    "weight": 1.2
                },
                "Film Grain": {
                    "prompt": "film grain, analog aesthetic, vintage feel, natural texture, organic look",
                    "description": "Film grain and analog feeling",
                    "tags": ["film", "analog", "vintage"],
                    "weight": 1.1
                }
            },
            "Negative": {
                "Quality Issues": {
                    "prompt": "worst quality, low quality, blurry, out of focus, pixelated, low resolution, jpeg artifacts",
                    "description": "Common quality issues to avoid",
                    "tags": ["negative", "quality", "avoid"],
                    "weight": 1.0
                },
                "Anatomical Issues": {
                    "prompt": "bad anatomy, malformed, distorted, extra limbs, missing limbs, deformed hands, bad proportions",
                    "description": "Anatomical problems to avoid",
                    "tags": ["negative", "anatomy", "avoid"],
                    "weight": 1.0
                },
                "Artistic Issues": {
                    "prompt": "bad art, amateur, poorly drawn, ugly, disfigured, gross proportions, bad composition",
                    "description": "Artistic problems to avoid",
                    "tags": ["negative", "artistic", "avoid"],
                    "weight": 1.0
                }
            }
        }

    def get_categories(self) -> List[str]:
        """Get list of all categories."""
        return list(self.presets.keys())

    def get_presets_in_category(self, category: str) -> List[str]:
        """Get preset names in a specific category."""
        if category in self.presets:
            return list(self.presets[category].keys())
        return []

    def get_all_preset_names(self) -> List[str]:
        """Get all preset names with category prefixes."""
        all_presets = []
        for category, presets in self.presets.items():
            for preset_name in presets.keys():
                all_presets.append(f"{category}/{preset_name}")
        return all_presets if all_presets else ["None"]

    def parse_preset_name(self, preset_name: str) -> tuple:
        """Parse category/preset format."""
        if "/" in preset_name:
            category, name = preset_name.split("/", 1)
            return category, name
        return "General", preset_name

    def get_preset_data(self, category: str, preset_name: str) -> Optional[Dict[str, Any]]:
        """Get specific preset data."""
        if category in self.presets and preset_name in self.presets[category]:
            return self.presets[category][preset_name]
        return None

    def apply_weight_multiplier(self, prompt: str, multiplier: float) -> str:
        """Apply weight multiplier to prompt elements."""
        if multiplier == 1.0:
            return prompt
        
        # Simple weight adjustment - wrap in parentheses with multiplier
        if multiplier > 1.0:
            return f"({prompt}:{multiplier:.1f})"
        else:
            return f"[{prompt}:{multiplier:.1f}]"

    def apply_preset(self, category: str, preset_name: str, output_mode: str = "Replace", 
                    input_text: str = "", custom_prefix: str = "", custom_suffix: str = "",
                    weight_multiplier: float = 1.0) -> tuple:
        """
        Apply the selected preset to generate the final prompt.
        
        Args:
            category: Preset category
            preset_name: Name of the preset (may include category prefix)
            output_mode: How to combine with input_text
            input_text: Optional input text
            custom_prefix: Custom text to prepend
            custom_suffix: Custom text to append  
            weight_multiplier: Multiplier for prompt weights
            
        Returns:
            Tuple of (final_prompt, category_info, preset_info)
        """
        
        # Parse preset name if it includes category
        if "/" in preset_name:
            parsed_category, parsed_name = self.parse_preset_name(preset_name)
            category = parsed_category
            preset_name = parsed_name
        
        # Get preset data
        preset_data = self.get_preset_data(category, preset_name)
        if not preset_data:
            return "Error: Preset not found", f"Category: {category}", "Preset not found"
        
        # Extract preset prompt
        preset_prompt = preset_data.get("prompt", "")
        preset_description = preset_data.get("description", "")
        preset_tags = preset_data.get("tags", [])
        preset_weight = preset_data.get("weight", 1.0)
        
        # Apply weight multiplier
        if weight_multiplier != 1.0:
            effective_weight = preset_weight * weight_multiplier
            preset_prompt = self.apply_weight_multiplier(preset_prompt, effective_weight)
        elif preset_weight != 1.0:
            preset_prompt = self.apply_weight_multiplier(preset_prompt, preset_weight)
        
        # Build final prompt based on output mode
        final_prompt = ""
        
        if custom_prefix:
            final_prompt += custom_prefix + ", "
            
        if output_mode == "Replace":
            final_prompt += preset_prompt
        elif output_mode == "Prepend":
            if input_text:
                final_prompt += preset_prompt + ", " + input_text
            else:
                final_prompt += preset_prompt
        elif output_mode == "Append":
            if input_text:
                final_prompt += input_text + ", " + preset_prompt
            else:
                final_prompt += preset_prompt
        else:
            final_prompt += preset_prompt
            
        if custom_suffix:
            final_prompt += ", " + custom_suffix
        
        # Clean up final prompt
        final_prompt = self.clean_prompt(final_prompt)
        
        # Build info strings
        category_info = f"Category: {category} | Presets: {len(self.presets.get(category, {}))}"
        preset_info = f"Name: {preset_name} | Description: {preset_description} | Tags: {', '.join(preset_tags)}"
        
        return final_prompt, category_info, preset_info

    def clean_prompt(self, prompt: str) -> str:
        """Clean and format the final prompt."""
        # Remove extra commas and spaces
        prompt = ", ".join([part.strip() for part in prompt.split(",") if part.strip()])
        return prompt

# Node registration
NODE_CLASS_MAPPINGS = {
    "ApexPromptPreset": ApexPromptPreset
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ApexPromptPreset": "Apex Prompt Preset Selector"
}