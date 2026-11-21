# Blender Decimate and Triangles

- Decimate lowers the face count while keeping the shape close to the original.
- It suits meshes made by subdivision or sculpting, which carry more faces than they need.
- Carefully modelled, economical meshes usually do not need it.
- Collapse merges vertices step by step, guided by shape, to reduce face count. It is the main mode.
- Un-Subdivide reverses subdivision by removing edges a subdivide created. Best on grid-like meshes. Use an even number of iterations, because two iterations equal one subdivide step.
- Planar dissolves geometry on mostly flat forms where the Angle Limit is met.
- Ratio sets the share of faces kept: 1.0 leaves the mesh unchanged, 0.0 removes all. The calculation uses triangles, not faces. With quads present and Triangulate disabled, the final face count can be higher than expected.
- Delimit protects edges from being dissolved: Normal, Material, Seam, Sharp and UVs. All Boundaries dissolves boundary vertices too.
- Decimate works as a modifier, so the original mesh stays intact until the modifier is applied.
- The modifier panel shows the remaining face count, which is the number to compare with the budget.
- Third-party, not verified against the manual: Blender's remeshing guidance is to use Decimate rather than voxel or quad remesh when the goal is only fewer faces.

## Sources
- https://docs.blender.org/manual/en/4.3/modeling/modifiers/generate/decimate.html
- https://www.blender.org/manual/en/modeling/modifiers/generate/decimate.html
- https://docs.blender.org/manual/en/2.82/modeling/modifiers/generate/decimate.html
- https://docs.blender.org/manual/fi/dev/modeling/modifiers/generate/decimate.html
- https://www.blender.org/manual/de/modeling/modifiers/generate/decimate.html
- https://docs.blender.org/manual/ja/2.79/modeling/modifiers/generate/decimate.html
- https://docs.blender.org/manual/id/3.6/modeling/modifiers/generate/decimate.html
- https://www.strayspark.studio/blog/reduce-polycount-ai-3d-model-blender-decimate-vs-remesh (third-party)

## Remeshing vs Decimate
- Blender's manual says that for a mesh with no geometry problems, reducing face count is better done with Decimate than with the voxel or quad remesher. Source: https://docs.blender.org/manual/en/4.4/modeling/meshes/retopology.html
- Voxel remesh rebuilds the surface on a grid, giving uniform topology with no self-intersecting geometry. Source: https://www.strayspark.studio/blog/reduce-polycount-ai-3d-model-blender-decimate-vs-remesh (third-party blog, not checked against the manual)
- Quad remesh is not a replacement for voxel remesh, because it does not clean up intersecting geometry. Source: https://docs.blender.org/manual/nb/dev/modeling/meshes/retopology.html
- Retopology by hand gives the best deformation topology; automatic remesh tools generally do not. Source: https://docs.blender.org/manual/id/dev/modeling/meshes/retopology.html
- Remeshing ignores modifiers, shape keys and rigging, and does not work on objects with a Multiresolution modifier. Source: https://docs.blender.org/manual/en/dev/modeling/meshes/retopology.html

## Texture Paint basics
- Texture Paint paints directly onto the mesh's UV texture in the 3D Viewport, or on a flat canvas in the Image Editor. The mesh must be unwrapped first. Source: https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/introduction.html and https://www.blender.org/manual/ru/sculpt_paint/texture_paint/introduction.html
- Paint changes are not saved automatically; save the image with Save Image. Source: https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/introduction.html
- Square power-of-two images (256, 512, 1024) paint fastest in the 3D Viewport. Source: https://www.blender.org/manual/ru/sculpt_paint/texture_paint/introduction.html
- Each UV texture holds one image; a mesh can have several UV textures. Source: https://docs.blender.org/manual/zh-hans/2.80/sculpt_paint/texture_paint/introduction.html (Chinese page, official docs)
- Overlapping UVs are not generally supported for painting. Source: https://www.blender.org/manual/ru/sculpt_paint/texture_paint/introduction.html
