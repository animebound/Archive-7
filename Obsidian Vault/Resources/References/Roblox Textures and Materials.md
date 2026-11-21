# Roblox Textures and Materials

## Key points
- Texture size guide: 512x512 for 10x10 stud objects, 1024x1024 for 20x20 stud objects. Source: https://create.roblox.com/docs/en-us/art/modeling/texture-specifications.md
- SurfaceAppearance applies PBR maps and replaces the old TextureID. The maps change how a surface looks, not its geometry. Sources: https://create.roblox.com/docs/art/modeling/surface-appearance and https://www.nilo.io/articles/roblox-prop-textures-guide
- Studio supports colour, normal, roughness and metalness maps. Newer docs also mention emissive. Sources: https://developer.roblox.com/en-us/articles/surface-appearances and https://create.roblox.com/docs/en-us/art/modeling/surface-appearance.md
- Roughness may need a small adjustment to match the lighting. Source: https://developer.roblox.com/en-us/articles/surface-appearances
- A colour tint on one shared colour map saves memory compared with separate maps. Source: https://create.roblox.com/docs/art/modeling/surface-appearance
- The Texture object tiles an image across a surface. A Decal stretches one image across one face. Source: https://www.nilo.io/articles/roblox-prop-textures-guide
