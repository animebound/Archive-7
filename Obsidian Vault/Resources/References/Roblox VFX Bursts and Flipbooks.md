# Roblox VFX Bursts and Flipbooks

## Emitting
- Emit(count) fires a one-time burst.
- An emitter with a non-zero Rate and Enabled on keeps emitting continuously.
- Clear() empties active particles. Clear then Emit gives a repeating burst.

## Flipbooks
- Texture can be a sprite sheet, with the layout set to None, Grid2x2, Grid4x4 or Grid8x8.
- The flipbook type can be Loop, OneShot, PingPong or Random.
- FlipbookFramerate sets playback speed in frames per second.
- Preload flipbook textures with ContentProvider:PreloadAsync.

## Look and cost
- A short lifetime, high speed and drag give an explosion burst that fades out.
- Color uses a ColorSequence over the particle's life. Size and Transparency use NumberSequences and should usually fade in or out so they do not pop.
- Large particles cost GPU fill rate, so set a budget for them.
- ParticleEmitters do not render inside a ViewportFrame.

## Networking
- For one-shot bursts, a common approach is for the server to send a signal and for each client to spawn its own burst. This avoids replicating the timing of every burst.

## Sources
- https://developer.roblox.com/api-reference/class/ParticleEmitter
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#FlipbookLayout
- https://create.roblox.com/docs/en-us/tutorials/use-case-tutorials/vfx/use-particles-for-explosions.md
- https://skillselion.com/skills/nonlooped/roblox-suite/roblox-vfx (community skill)
- https://www.skills.sh/nonlooped/roblox-suite/roblox-vfx (community skill)
