# Roblox Animation Editor Tools

- The Animation Editor has a timeline unit and frame rate setting. Animations play at 30 frames per second by default.
- Keyframe Optimization removes the least important keyframes first, so the clip stays close to the original. Use it after animating or on captured clips.
- Keyframe Optimization has an on-demand tool, opened from the ⋯ button in the playback controls, with a slider for how many keyframes remain.
- Automatic optimisation removes runs of constant keyframes. It also runs when a Keyframe clip is promoted to a Curve clip.
- The timeline can switch between Dope Sheet and Curve Editor views.
- Opening the Curve Editor converts a KeyframeSequence clip to a CurveAnimation clip. Quaternions turn into Euler angles unless the rotation type is already set to quaternions. Check the rotation type first, because the conversion cannot be undone.
- The rotation type is set from the settings icon in the top-right of the Curve Editor, and that choice becomes the default for later projects.
- Each Euler keyframe has a tangent before and after it. Dragging a tangent reshapes the curve. Tangents only apply to Cubic interpolation.
- Animation events are markers placed across the timeline. Show them from the timeline settings menu, then add them with the Edit Animation Events button. Detect them in a LocalScript with AnimationTrack:GetMarkerReachedSignal(name).
- Inverse kinematics lets rigged models move procedurally, for example a head tracking a target.
- Animated rigs need their moving parts joined with Motor6D.

## Sources
- https://create.roblox.com/docs/en-us/animation/editor.md
- https://create.roblox.com/docs/animation/editor
- https://create.roblox.com/docs/animation
- https://create.roblox.com/docs/en-us/animation/events
- https://create.roblox.com/docs/animation/curve-editor
- https://create.roblox.com/docs/en-us/animation/curve-editor
- https://create.roblox.com/docs/building-and-visuals/animation/animation-editor
- https://devforum.roblox.com/t/studio-animation-editor-now-supports-keyframe-optimization/1999048
- https://skillselion.com/skills/nonlooped/roblox-suite/roblox-animation (community skill)
