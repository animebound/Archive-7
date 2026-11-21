---
name: LihFolk Hub
description: Entry point for the whole LihFolk pack (vault, skills, agents, commands, benchmark, asset pack status) and a reading order to learn from it.
sources: [chat]
aliases: [LihFolk, LihFolk Vault, lihfolk hub]
---

# LihFolk Hub

LihFolk is a Roblox knowledge pack: a 1,300+ note vault, 22 skills, agents, slash commands, a benchmark and an optional asset pack. Everything from the plugin is copied here so it can be searched from Obsidian.

## Where things are
- **Vault V2/**: the full knowledge vault. Start at `Vault V2/000 Home.md`, then `Vault V2/00 Start Here.md`. `Vault V2/INDEX.md` lists every note; `INDEX_SLIM.md` is one line per note; `Vault V2/Glossary.md` defines terms; `Vault V2/SYMPTOMS.md` maps problems to notes.
- **Skills/**: 22 skill folders (each has a `SKILL.md`). Start with `lihfolk` (the router).
- **Agents/**: council-chair, council-member and lihfolk-lookup agent definitions.
- **Commands/**: slash commands (assets, audit, council, learn, new-system, trend-game).
- **Hooks/**: hook scripts and README.
- **Benchmark/**: question sets, grading method and scored results across versions.
- **Asset-Pack/**: notes on the optional LihFolk Asset Pack.
- Root docs: README, AGENTS, CHANGELOG, REVIEWERS, LICENSE.

## Reading order
1. `Vault V2/00 Start Here.md` and `Vault V2/000 Home.md`
2. `Vault V2/Glossary.md` and `Vault V2/SYMPTOMS.md`
3. `Skills/lihfolk/SKILL.md` (how the router picks notes)
4. Topic hubs in `Vault V2/` for the area you are working on (Luau 02, Studio 01, Data 04, UI 05, Animation 08, Modelling 14, Economy 48, Security 22)
5. The skill for the task: `Skills/roblox-*`, `Skills/lihfolk-*`
6. `CHANGELOG.md` for what changed between versions

## Skills
lihfolk, lihfolk-assets, lihfolk-figma, lihfolk-sfx, lihfolk-systems, lihfolk-tutorial, lihfolk-ui, lihfolk-vfx, lihfolk-worldbuilding, quality-score, council-method, learn, new-system, trend-game, roblox-anti-exploit-review, roblox-asset-import, roblox-blender-modeling, roblox-datastore-safety, roblox-debugging, roblox-monetization-compliance, roblox-performance-audit, roblox-secure-remotes, roblox-system-builder, roblox-trend-game, roblox-ui-builder, plus the council and audit tooling.

## Asset Pack status
The asset pack is a separate download and is **not** included in this copy. The Asset-Pack note only says how it installs (`LIHFOLK_ASSETS` or `~/LihFolk-Assets`). Without it, skills fall back to making assets with the Blender pipeline. Nothing from Toolbox or the web is used in its place.

## Rules to remember
- Only ship assets marked pass or shipped in the catalogues.
- Never put `Dataset/` or benchmark runs into a game.
- Read a note's TL;DR block before the whole note.
