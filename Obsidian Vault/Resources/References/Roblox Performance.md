# Roblox Performance

## Key points
- The official guide lists common performance problems and their fixes, such as script computation and collision fidelity. Source: https://create.roblox.com/docs/en-us/performance-optimization/improve.md
- For MeshParts, use simpler collision fidelity modes where precise collision is not needed. Source: same page as above.
- Keep textures at 512x512 or smaller where possible, because uncompressed texture memory adds up. Source: https://devforum.roblox.com/t/a-small-guide-to-optimizing-your-maps-and-builds/2487901
- Turn off shadows on parts that nobody can see. Source: https://devforum.roblox.com/t/a-small-guide-to-optimizing-your-maps-and-builds/2487901
- Measure with the triangle count shown in Blender and Studio tools rather than guessing. Source: https://devforum.roblox.com/t/help-with-mesh-lag/450987

## Open question: unions (not decided)
Community sources disagree on unions.
- One says unions do not reduce lag and often raise the triangle count. Source: https://rentry.co/rbxperformance
- Another says not to use unions to cut part count, because they add memory. Source: https://devforum.roblox.com/t/a-small-guide-to-optimizing-your-maps-and-builds/2487901

Kev needs to decide how to handle this. Test both on a real build before choosing.
