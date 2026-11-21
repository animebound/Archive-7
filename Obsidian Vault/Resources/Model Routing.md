# Model Routing

How work is split between models for Archive 7. Read this before starting a task that is large or mixed.

## The rule
- **Modelling tasks** (Blender modelling, building or changing 3D assets, Studio builds) run on **Opus**.
  - If the current chat is Opus, do the modelling directly.
  - If the current chat is not Opus, start an agent with the model set to `opus` for the modelling part, and give it a complete brief.
- **Vault tidying and notes** (editing or creating notes in the Obsidian vault, filing, cross-linking, updating logs) run on **Haiku 5.5** through a Haiku agent (model `haiku`).
- **Planning and talking to Kev** stay in the main chat.

## How to brief an agent
Give the agent everything it needs in one message, because it starts with no context:
1. The goal and what "done" looks like.
2. The exact file or note paths (absolute paths).
3. The standing rules that apply, pointing at [[Standing Rules]] and, for Blender, [[Blender Export and Import]].
4. What it must not change (existing notes, live Studio scripts, other projects).
5. What to return: a short summary and the list of files written.

## After an agent finishes
- Check the files it produced before reporting them to Kev.
- For Blender work, confirm the texture list and which model uses which texture (see [[Standing Rules]]).
- Add a dated line to the Log in [[Archive 7 Project]].

## Limits
- Only the main chat can switch its own model. An agent's model is set when it is started.
- Each agent has its own context and does not see this chat, so the brief must carry it.

## GPT (Codex bridge) facts (2026-11-17)
- GPT has the Roblox Studio MCP on Kev's PC but can only READ Studio (its approval policy blocks edits). So GPT writes exact old->new diffs / apply scripts into its job folder and Claude applies them.
- GPT has no internet on the PC (Roblox asset downloads fail). For visual references, Claude screen-captures Studio and saves the image under C:\Users\Kevin\Documents\Codex\2026-11-16\cha\outputs\claude-codex-bridge\references.
- Only one GPT job runs at a time.
- Group uploads: Claude can upload images/models to group 910030041 through Studio Open Cloud (asset:write is granted), but files must be in a folder Kev approved in Studio: Assistant Settings -> MCP Permissions. Uploads must be type Image (not Decal) and owned by the group, or the group game can't load them.
