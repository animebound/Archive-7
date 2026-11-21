# Roblox UI Layouts and Tweens

## Layouts
- UIListLayout places children in a row or column, with Padding and Wraps controlling spacing and wrapping.
- LayoutOrder sets the order children appear in.
- UIGridLayout places children in rows and fills the parent space.
- UIGridLayout takes a CellSize and CellPadding, and FillDirectionMaxCells limits how many cells fill in one direction.
- Not confirmed on the cited pages: UIListLayout SortOrder by Name, and UIGridLayout working with UIAspectRatioConstraint. Check these before relying on them.

## Tweens
- TweenService can tween GuiObject properties such as Size and Position.
- Hover growth can be tweened on either a UIScale or the Size.
- A UIStroke child can be tweened for colour, thickness and transparency.
- Put objects inside a CanvasGroup and tween its GroupTransparency to fade them together, rather than tweening each property.

## Community and mobile
- A third-party animated list layout module exists that animates position changes when LayoutOrder changes. Treat it as unvetted.
- On mobile, keep important buttons out of the bottom corners.

## Sources
- https://create.roblox.com/docs/en-us/reference/engine/classes/UIListLayout.md
- https://create.roblox.com/docs/reference/engine/classes/UIGridLayout.md
- https://create.roblox.com/docs/en-us/ui/size-modifiers.md
- https://create.roblox.com/docs/en-us/ui/animation.md
- https://devforum.roblox.com/t/animatedlistlayout-a-custom-animated-uilistlayout/3557318 (third-party)
- https://create.roblox.com/docs/building-and-visuals/ui/cross-platform-design
