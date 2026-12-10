# Midnight Green

A dark Chrome theme with vivid green accent lines on the active tab and toolbar separator.

## Installation

1. Open `chrome://extensions`
2. Enable **Developer mode** (toggle in top-right)
3. Click **Load unpacked**
4. Select this folder

Note: Themes don't apply in Incognito mode.

## Customization

Edit `make_toolbar.py` to adjust:
- `ACCENT` - Green color RGB. Try `(57, 255, 20)` for neon or `(16, 185, 129)` for emerald.
- `TAB_LINE_THICKNESS` - Active tab line thickness (default: 3px)
- `BOTTOM_LINE_THICKNESS` - Toolbar separator thickness (default: 1px)

Then run `python make_toolbar.py` to regenerate the image.
