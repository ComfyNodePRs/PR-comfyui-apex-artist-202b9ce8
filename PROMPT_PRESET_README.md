# Apex Prompt Preset Selector

The **Apex Prompt Preset Selector** is an elaborate and professional prompt management system for ComfyUI that provides hierarchical categorization, advanced search capabilities, and dynamic preset management.

## Features

### 🎯 Core Features
- **Hierarchical Categories**: Organize prompts by categories (General, Photography, Art Styles, Atmosphere, Technical, Apex Lighting, Apex Environment, Negative)
- **Advanced Search**: Real-time search across categories, names, descriptions, and tags
- **Multiple Output Modes**: Replace, Prepend, or Append to existing text
- **Weight Management**: Individual preset weights with multiplier support
- **Custom Text Integration**: Add custom prefix/suffix text to any preset

### 🔧 Management Features
- **Visual Preset Manager**: Intuitive UI for browsing, editing, and organizing presets
- **Real-time Preview**: See preset content and description before applying
- **Import/Export**: Backup and share preset collections via JSON files
- **Tag System**: Organize and filter presets using custom tags
- **Dynamic Categories**: Create and manage custom categories on-the-fly

### 📚 Default Preset Categories

#### General
- **High Quality**: Professional photography enhancement
- **Cinematic**: Movie-like dramatic composition
- **Artistic**: Creative and expressive styling

#### Photography
- **Portrait Professional**: Studio portrait setup
- **Landscape Epic**: Epic landscape photography
- **Street Photography**: Documentary-style street shots

#### Art Styles
- **Oil Painting**: Traditional oil painting technique
- **Watercolor**: Soft watercolor painting style
- **Digital Art**: Modern digital artwork aesthetic

#### Atmosphere
- **Moody Dark**: Dark and mysterious atmosphere
- **Bright Cheerful**: Positive and vibrant mood
- **Dreamy Ethereal**: Fantasy-like ethereal feeling

#### Technical
- **Ultra High Detail**: Maximum technical quality
- **HDR Enhanced**: High dynamic range processing
- **Film Grain**: Analog film aesthetic

#### Apex Lighting
- **Cinematic Key Light**: Professional film lighting setup
- **Soft Portrait Light**: Flattering portrait illumination
- **Moody Rim Light**: Dramatic edge lighting effects
- **Natural Window Light**: Organic window lighting
- **Neon Glow Effect**: Cyberpunk neon lighting
- **Apex Studio**: Professional studio with neutral key, soft fill, and orange rim lighting
- **Golden Portrait**: Warm sunlight creating golden portraits with classical beauty

#### Apex Environment
- **Urban Cityscape**: Modern metropolitan settings
- **Natural Landscape**: Outdoor scenic environments
- **Industrial Setting**: Mechanical factory aesthetics
- **Minimalist Space**: Clean uncluttered backgrounds
- **Fantasy Realm**: Magical otherworldly landscapes
- **Vintage Interior**: Classic retro interior spaces

#### Negative
- **Quality Issues**: Common problems to avoid
- **Anatomical Issues**: Anatomical problems to avoid
- **Artistic Issues**: Artistic problems to avoid

## Usage

### Basic Usage
1. Add the **Apex Prompt Preset Selector** node to your workflow
2. Select a **Category** from the dropdown
3. Choose a **Preset Name** (formatted as Category/Name)
4. Set **Output Mode**:
   - **Replace**: Use only the preset
   - **Prepend**: Add preset before input text
   - **Append**: Add preset after input text

### Advanced Usage
- **Custom Prefix/Suffix**: Add custom text before/after the preset
- **Weight Multiplier**: Adjust the strength of preset weights (0.1-2.0)
- **Input Text**: Combine preset with existing prompt text

### Preset Management
1. Click **"Manage Presets"** button on the node
2. Use the **Search** field to find specific presets
3. **Filter by Category** using the dropdown
4. **Add New** presets with custom categories
5. **Edit** existing presets with full metadata
6. **Import/Export** preset collections

## Node Outputs

1. **prompt** (STRING): The final processed prompt text
2. **category_info** (STRING): Information about the selected category
3. **preset_info** (STRING): Details about the selected preset including description and tags

## File Structure

```
comfyui-apex-artist/
├── apex_prompt_preset.py          # Main node implementation
├── apex_prompt_preset_api.py      # Server API for preset management
├── web/
│   └── apex_prompt_preset.js      # Web UI extension
└── prompt_presets.json            # Preset storage (auto-created)
```

## Preset Format

```json
{
  "Category Name": {
    "Preset Name": {
      "prompt": "The actual prompt text",
      "description": "Human-readable description",
      "tags": ["tag1", "tag2", "tag3"],
      "weight": 1.2
    }
  }
}
```

## API Endpoints

- `GET /apex/prompt_presets` - Get all presets
- `POST /apex/prompt_presets` - Save all presets
- `GET /apex/prompt_presets/{category}` - Get category presets
- `POST /apex/prompt_presets/{category}/{name}` - Save specific preset
- `DELETE /apex/prompt_presets/{category}/{name}` - Delete preset

## Tips & Best Practices

### Creating Effective Presets
1. **Use Descriptive Names**: Make preset names clear and searchable
2. **Add Meaningful Tags**: Use tags for cross-category organization
3. **Write Good Descriptions**: Help users understand when to use each preset
4. **Set Appropriate Weights**: Use weights to control preset strength

### Organization
1. **Logical Categories**: Group related presets together
2. **Consistent Naming**: Use consistent naming conventions
3. **Regular Maintenance**: Remove outdated presets and update descriptions
4. **Backup Regularly**: Export your presets for backup

### Workflow Integration
1. **Chain Multiple Nodes**: Use multiple preset nodes for complex prompts
2. **Combine with Other Nodes**: Integrate with other text processing nodes
3. **Use Output Modes**: Leverage different output modes for flexibility
4. **Monitor Results**: Use the info outputs to track what's being applied

## Troubleshooting

### Common Issues
- **Presets Not Loading**: Check file permissions and ComfyUI logs
- **Search Not Working**: Clear browser cache and restart ComfyUI
- **Import Failed**: Verify JSON format and file encoding
- **UI Not Appearing**: Ensure web directory is properly configured

### Performance
- Large preset collections (1000+) may slow down the UI
- Consider organizing into more specific categories
- Use search and filters to navigate large collections efficiently

## Contributing

To add new default presets or improve the system:
1. Edit the `get_default_presets()` method in `apex_prompt_preset.py`
2. Follow the existing JSON structure
3. Include proper descriptions and tags
4. Test with various workflows before submitting

## License

This preset system is part of the Apex Artist ComfyUI node collection and follows the same MIT license terms.