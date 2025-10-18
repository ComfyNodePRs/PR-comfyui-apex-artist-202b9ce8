"""
Apex Auto Prompt Node
Automatically refines and enhances prompts with intelligent processing
"""

import os
import json
import torch
import random
import re
from typing import Dict, List, Optional, Any

class ApexAutoPrompt:
    """
    Auto prompt enhancement node with intelligent refinement.
    Features:
    - Clean up whitespace and punctuation
    - Convert tags to natural language
    - Add quality enhancements
    - Grammar fixes
    - Random bracket selection
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_text": ("STRING", {"multiline": True, "default": ""}),
                "enable_cleanup": ("BOOLEAN", {"default": True}),
                "enable_natural_language": ("BOOLEAN", {"default": True}),
                "enable_quality_boost": ("BOOLEAN", {"default": True}),
                "enable_grammar_fix": ("BOOLEAN", {"default": True}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("refined_prompt",)
    FUNCTION = "refine_prompt"
    CATEGORY = "Apex Artist/Text"

    def refine_prompt(self, input_text: str, enable_cleanup: bool = True, 
                     enable_natural_language: bool = True, enable_quality_boost: bool = True,
                     enable_grammar_fix: bool = True) -> tuple:
        """Automatically refine and enhance the prompt."""
        
        if not input_text.strip():
            return ("",)
        
        refined = input_text
        
        # Step 1: Process random brackets first
        refined = self.process_random_brackets(refined)
        
        # Step 2: Clean up whitespace and punctuation
        if enable_cleanup:
            refined = self.cleanup_text(refined)
        
        # Step 3: Convert tag-style to natural language
        if enable_natural_language:
            refined = self.convert_to_natural_language(refined)
        
        # Step 4: Add quality enhancements
        if enable_quality_boost:
            refined = self.add_quality_boost(refined)
        
        # Step 5: Grammar fixes
        if enable_grammar_fix:
            refined = self.fix_grammar(refined)
        
        # Final cleanup
        refined = re.sub(r'\s+', ' ', refined).strip()
        
        return (refined,)
    
    def process_random_brackets(self, text: str) -> str:
        """
        Process brackets with random selection.
        Example: "woman in a [flower field, alien landscape, new york street]"
        Will randomly pick one option from the bracketed list.
        """
        import time
        
        # Pattern to match [option1, option2, option3]
        pattern = r'\[([^\]]+)\]'
        
        # Find all brackets in the text
        all_matches = list(re.finditer(pattern, text))
        total_brackets = len(all_matches)
        
        if total_brackets == 0:
            return text
        
        # Generate random integers for each bracket
        base_time = int(time.time() * 1000000)
        counter = [0]
        
        def replace_bracket(match):
            bracket_index = counter[0]
            counter[0] += 1
            
            content = match.group(1)
            options = [opt.strip() for opt in content.split(',') if opt.strip()]
            
            if not options:
                return ""
            
            # Generate random index
            random_factor = (base_time + bracket_index * 7919) % 1000000
            selected_index = random_factor % len(options)
            
            return options[selected_index]
        
        return re.sub(pattern, replace_bracket, text)
    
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
        """Add quality enhancement tags."""
        quality_tags = [
            "highly detailed",
            "professional photography",
            "sharp focus",
            "cinematic composition",
            "perfect lighting",
            "masterpiece quality",
            "8k resolution",
            "photorealistic"
        ]
        
        # Check if already has quality descriptors
        has_quality = any(q in text.lower() for q in [
            "detailed", "professional", "quality", "sharp", "cinematic", 
            "perfect", "masterpiece", "8k", "photorealistic"
        ])
        
        # Only add if prompt doesn't already have quality and isn't too long
        if not has_quality and len(text.split()) < 30:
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
