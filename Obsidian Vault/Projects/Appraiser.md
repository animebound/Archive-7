# Appraiser (project hub)

Roblox shop game. Players run a pawn and appraisal shop in a British town, buying, appraising and reselling items.

## Hard rules
- Two Studio places: the lobby "APPRAISER! [NEW]" (placeId 82862532248057) and the main game "Game" (placeId 132492426733676). Keep them separate.
- Do not touch the Slime game's Studio window. Do not use anything from [[Shatterpoint]] or [[Reincarnated as a Slime - VOTW]].
- Some scripts and props are rigs for the promo skit and thumbnail. Ignore them in bug scans.
- Lobby UI must match the in-game UI style so nothing looks AI-generated. Describe changes, and wait for Kev's examples before any restyle.

## Structure (from the Studio scan, Sept 2026)
- Lobby: party pads with countdown and teleport to the shop, booth displays, leaderboards, rejoin service, gamepass service, leader stats. Shared catalogs and UI kit. Backups sit in ServerStorage.
- Main game: British town with houses, high street, museum, vehicle trading yard and the Appraiser shop.
- Core loop: customers bring items from about eight categories (Jewellery, Watch, Collectible, Antique, Electronics, Instrument, Sports, Oddity). Players ask about origin, provenance, damage and worth, inspect weight, spot fakes, stolen goods or delusional sellers, haggle, buy and resell.
- Systems: customer spawner, deals, vehicles, stock, restoration workshop, hireable staff (Cashier, Restorer, Security), upgrades, day and night cycle, shop power, shop rating, museum, missions, achievements and badges, tutorial, gamepasses, cosmetics, admin commands, profile saves, camera and security systems, run summary.

## Current state
- Earlier to-dos were marked done in late September 2026: broom and first-appraisal animations, lobby walls and camera clipping, leaderboards, platform SurfaceGuis, shop furniture swapped for new Blender models, "take a look" item viewer, E/F NPC camera fix.
- Blender assets still wanted: reviews sign remake, wooden bat (replacing foam), broom, mop with bucket, toilet, hand-wash station, spillage decal or model, front lanterns, "Open" door sign. Display tablets are too small to read.

## Ideas on the table (not built)
- Museum and gallery donations for reputation. Auction house for rare items at night.
- Night content: night market (8PM to 2AM, haggling), midnight auction, ghost hunting (EMF, spirit box, cursed items), night jobs (bakery, supermarket, hotel, taxi, security, pizza), night fishing, scavenger hunt, power outage, black market with police raids, cursed-item event.
- Night rewards idea: Moon Tokens or Night Rep, 1.5 to 2 times night pay, night-only rare items, optional hotel sleep to skip the night, rotating events.
- Kev's top five from the list: night market, midnight auction, ghost hunting, heists with security jobs, night jobs.

## Open items
- Promo: thumbnail and a short trailer skit. Characters are Kev, Cam and Ivan (Ivan plays the shop manager).
- Lobby GUIs: Kev will say which mismatched GUIs to change.

## Log
- 2026-11-16: Vault hub created from the Appraiser notes.
