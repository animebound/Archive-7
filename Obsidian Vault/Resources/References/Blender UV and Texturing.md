# Blender UV and Texturing

## Key points
- Apply modifiers before unwrapping. Blender can only unwrap geometry that exists in Edit Mode. Source: https://imeshh.com/blog/blender-beginner-course/part-6-unwrapping-materials
- Mark seams on edges where the surface can be cut, then select all and unwrap. Source: https://geturna.com/en/guides/uv-unwrapping-blender
- Check for stretching with a checker or UV grid texture in Material Preview. Source: https://normalmap.ai/learn/blender-texture-uv-mapping/
- Pack UV islands and leave gaps between them when texture painting. Source: https://artisticrender.com/the-definitive-tutorial-to-uv-mapping-in-blender/
- PBR needs more than colour. At minimum, use base colour, roughness and normal maps. Source: https://imeshh.com/blog/blender-beginner-course/part-6-unwrapping-materials
- Connect each PBR map to the Principled BSDF through its own Image Texture node. Source: https://cgaxis.com/how-to-apply-pbr-textures-in-blender-step-by-step-tutorial/
- Texture painting needs a UV map and an image texture on the material. Source: https://normalmap.ai/learn/blender-texture-painting/

## Still to research
- Baking
- Official Blender manual pages on Texture Paint and Shader Nodes
