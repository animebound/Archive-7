# Roblox Input Handling

## Summary
- Roblox recommends its Input Action System for defining actions such as jump or sprint, with bindings for several hardware inputs. Source: https://create.roblox.com/docs/en-us/input/input-action-system.md
- Roblox supplies default bindings for movement and camera, so override only where needed. Source: https://create.roblox.com/docs/input

## ContextActionService
- For most cases, BindAction is better than UserInputService.InputBegan, because InputBegan handlers must check the context themselves. Source: https://create.roblox.com/docs/reference/engine/classes/ContextActionService#BindAction
- Bind when the context starts and unbind when it ends, using the same action name. Source: https://create.roblox.com/docs/reference/engine/classes/ContextActionService.md
- Handlers receive the action name, input state and input object. Source: https://create.roblox.com/docs/en-us/tutorials/use-case-tutorials/input-and-camera/detect-user-input.md
- A handler that returns nothing lets the next bound handler run; returning Sink stops it. Source: https://create.roblox.com/docs/reference/engine/classes/ContextActionService.md

## Client only
- UserInputService is client-side only, so use it in LocalScripts. Source: https://create.roblox.com/docs/id-id/reference/engine/classes/UserInputService (Indonesian page, cite as official docs)

## Input Action System setup
- Create an Inputs folder in ReplicatedStorage, and add an InputContext there (for example PlayContext). Source: https://create.roblox.com/docs/en-us/input/input-action-system.md
- Enable PlayerScriptsUseInputActionSystem on Workspace. Source: https://create.roblox.com/docs/en-us/input/input-action-system.md
- Add an InputAction (for example CharacterSprint) under the context and set its type, such as Bool. Source: https://create.roblox.com/docs/en-us/input/input-action-system.md
- Add a binding per platform: a keyboard key, a gamepad button, and a touch binding linked to an on-screen button. Source: https://create.roblox.com/docs/en-us/input/input-action-system.md
- A client Script under the action connects to Pressed and Released. Source: https://create.roblox.com/docs/en-us/input/input-action-system.md
- Show the active key or button with InputActionLabel or the PreferredBinding property. Source: https://create.roblox.com/docs/en-us/input/input-action-system.md

## Mobile
- The mobile page says touch controls mainly go through the Input Action System, with virtual buttons bound to actions. Source: https://create.roblox.com/docs/en-us/input/mobile.md
- On a touch device with a gamepad, the gamepad can be primary and touch stays as on-screen backup. Source: https://create.roblox.com/docs/en-us/input/mobile.md
- The mobile page does not mention ContextActionService or createTouchButton. Source: https://create.roblox.com/docs/en-us/input/mobile.md

## Still to research
- Detecting the active input type for touch checks, using PreferredBinding for actions (not yet checked).

## Sources
- https://create.roblox.com/docs/en-us/input/input-action-system.md
- https://create.roblox.com/docs/input
- https://create.roblox.com/docs/reference/engine/classes/ContextActionService#BindAction
- https://create.roblox.com/docs/reference/engine/classes/ContextActionService.md
- https://create.roblox.com/docs/en-us/tutorials/use-case-tutorials/input-and-camera/detect-user-input.md
- https://create.roblox.com/docs/id-id/reference/engine/classes/UserInputService (official docs, Indonesian-language page)
