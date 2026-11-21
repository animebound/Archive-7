# Roblox Cutscenes and Camera

## Key points
- Set `Camera.CameraType` to Scriptable before taking control, then tween `Camera.CFrame` with TweenService. Set `CameraType` back to Custom afterwards. Source: https://developer.roblox.com/api-reference/class/Camera
- Other options: set `CFrame` every frame in RunService with a lerp, or use `Camera:Interpolate`. Sources: https://developer.roblox.com/api-reference/class/Camera and https://devforum.roblox.com/t/how-to-tween-the-camera-from-a-character-to-a-different-position/449217
- Waypoint method: place invisible parts or attachments as camera points, then tween between them in order. Source: https://devforum.roblox.com/t/how-to-create-camera-cutscenes/1629318
- Wait for the tween's Completed event before starting the next shot. Source: https://developer.roblox.com/api-reference/class/Camera

## Still to research
- Time-stop effects
- Letterbox bars
- Camera shake
- Timing sheets
