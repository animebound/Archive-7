# Blender Modelling

## Key points
- Booleans are quick, but they can cause shading errors and make edges hard to bevel. Sources: https://richardyot.gumroad.com/l/blenderboolean (commercial course) and https://en.fmyly.com/article/what-is-a-boolean-modifier-in-blender/ (low-quality source; check against the Blender manual).
- Practical order: block out with booleans if fast, add a Bevel modifier after the Boolean, then clean up topology by hand where it will show. Source: https://blenderartists.org/t/applying-bevel-modifier-after-using-boolean-modifier/1191954 (community forum)
- Use subdivision sparingly on hard-surface work. Source: https://blenderartists.org/t/applying-bevel-modifier-after-using-boolean-modifier/1191954 (community forum)
- Manual edge loops guide subdivision and give control over topology. Source: https://en.fmyly.com/article/what-is-a-boolean-modifier-in-blender/ (low-quality source)
- Clean topology reference (paid book, link only): https://www.oreilly.com/library/view/squeaky-clean-topology/9781803244082/

## Still to research
- Official Blender manual pages on modifiers and topology
- Modifier stack order
- Decimate and triangle counts
