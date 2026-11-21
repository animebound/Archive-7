# Roblox UI

## Key points
- Size with scale (`UDim2.fromScale`) so layouts adapt to different screen sizes. Sources: https://create.roblox.com/docs/ui/size-modifiers and https://developer.roblox.com/articles/applying-strokes
- Use `UIScale` for zooming and tweened hover size. `UIAspectRatioConstraint` keeps a fixed aspect ratio. `UISizeConstraint` and `UITextSizeConstraint` limit how big things get. Sources: same as above.
- `ScreenGui` suits HUDs and menus. `SurfaceGui` puts UI on a world-space surface. Set `ResetOnSpawn` to false where the UI should persist across respawns. Sources: https://developer.roblox.com/articles/applying-strokes and https://devforum.roblox.com/t/topic/53461/1
- Keep important UI out of the corner zones that mobile devices cover. Source: https://create.roblox.com/docs/building-and-visuals/ui/cross-platform-design
- `ZIndexBehavior` decides render order. Source: https://create.roblox.com/docs/building-and-visuals/ui/cross-platform-design

## Still to research
- Layout objects: `UIListLayout`, `UIGridLayout`
- UI animation with TweenService
- Input handling
- Colour and typography systems for a horror UI
