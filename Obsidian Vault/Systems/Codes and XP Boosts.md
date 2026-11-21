# Codes and XP Boosts

## Codes and XP Boosts (2026-11-21)
- Store has a 5th tab, CODES: type a code, press REDEEM (or Enter). Card matches the store rows.
- Codes list: ServerStorage.A7CodeList (server only, not case sensitive, once per account, optional `expires`/`off`). Starter codes: RELEASE (+25% XP, 3 runs), ECHOES (+10% XP, 5 runs), ARCHIVE7 (1 Extra Respawn, pays once ever).
- Server: ServerScriptService.A7_Codes, DataStore A7Codes_v1 (key u_<userId>): used codes, queued code boosts, boosted run receipts, lastAt. 10 s cooldown between tries, saved so rejoining can't skip it; used codes stay used after rejoining or switching servers.
- XP Boost game passes (Open Cloud, GPT icons): +5% 25 R$ (2092505269), +10% 45 R$ (2094977381), +25% 99 R$ (2096779258), +50% 179 R$ (2094113339). Only the highest owned counts (max +50%); pass + code boost capped at +75% (A7Store.XPTotalCap).
- Bonus XP is paid in the lobby when a run receipt is credited (toast "+N bonus XP"); chapter end-of-run XP bar still shows base XP. Runs before Nov 21 get no bonus.
- Code reward tokens use A7RespawnTokens.GrantCode (key "code:NAME").
