#!/usr/bin/env python3
"""
Generate toolbar.png for the Midnight Green Chrome theme.

The image has:
- A green accent line at the top (active tab highlight)
- A green line at the bottom of the toolbar area (separator line)

Adjust these values to customize:
- ACCENT: The green color (R, G, B). Try (57, 255, 20) for neon or (16, 185, 129) for emerald.
- TOP_SOLID_ROWS: Solid green rows at top (active tab line thickness).
- TOP_GLOW_ROWS: Rows for the top glow fade effect.
- BOTTOM_LINE_ROW: Row where the bottom separator line appears.
- BOTTOM_LINE_THICKNESS: Thickness of the bottom separator line.
"""

import struct
import zlib
from pathlib import Path

# ============ CUSTOMIZATION ============
ACCENT = (34, 197, 94)       # Vivid green - change this to adjust the shade

# Active tab highlight line (matches reference theme positioning)
TAB_LINE_START = 22          # Row where the tab line starts
TAB_LINE_THICKNESS = 3       # 3px like the reference

# Bottom separator line (toolbar to page)
BOTTOM_LINE_ROW = 56         # Where the bottom line starts (moved up to accommodate thickness)
BOTTOM_LINE_THICKNESS = 3    # 3px to match the top line
# =======================================

WIDTH = 25
HEIGHT = 123
BLACK = (0, 0, 0)


def lerp_color(c1: tuple, c2: tuple, t: float) -> tuple:
    """Linear interpolation between two colors."""
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))


def create_png(width: int, height: int, pixels: list[tuple]) -> bytes:
    """Create a PNG file from a list of (R, G, B) pixel tuples, row by row."""
    
    def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
        chunk = chunk_type + data
        crc = zlib.crc32(chunk) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + chunk + struct.pack(">I", crc)
    
    # PNG signature
    signature = b'\x89PNG\r\n\x1a\n'
    
    # IHDR chunk
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr = png_chunk(b'IHDR', ihdr_data)
    
    # IDAT chunk (image data)
    raw_data = b''
    for y in range(height):
        raw_data += b'\x00'  # Filter type: None
        for x in range(width):
            r, g, b = pixels[y * width + x]
            raw_data += bytes([r, g, b])
    
    compressed = zlib.compress(raw_data, 9)
    idat = png_chunk(b'IDAT', compressed)
    
    # IEND chunk
    iend = png_chunk(b'IEND', b'')
    
    return signature + ihdr + idat + iend


def generate_toolbar_image() -> bytes:
    """Generate the toolbar image with green accent lines."""
    pixels = []
    
    tab_line_end = TAB_LINE_START + TAB_LINE_THICKNESS
    bottom_line_end = BOTTOM_LINE_ROW + BOTTOM_LINE_THICKNESS
    
    for y in range(HEIGHT):
        # Active tab highlight line
        if TAB_LINE_START <= y < tab_line_end:
            color = ACCENT
        # Bottom separator line
        elif BOTTOM_LINE_ROW <= y < bottom_line_end:
            color = ACCENT
        # Everything else is black
        else:
            color = BLACK
        
        for _ in range(WIDTH):
            pixels.append(color)
    
    return create_png(WIDTH, HEIGHT, pixels)


def generate_frame_image() -> bytes:
    """Generate the frame image with a thin green line at the very top."""
    frame_width = 38
    frame_height = 44
    frame_line_thickness = 1  # Just 1px line at top
    frame_glow_rows = 2       # Very subtle glow
    
    pixels = []
    
    for y in range(frame_height):
        if y < frame_line_thickness:
            color = ACCENT
        elif y < frame_line_thickness + frame_glow_rows:
            t = (y - frame_line_thickness) / frame_glow_rows
            t = t * t
            color = lerp_color(ACCENT, BLACK, t)
        else:
            color = BLACK
        
        for _ in range(frame_width):
            pixels.append(color)
    
    return create_png(frame_width, frame_height, pixels)


def main():
    output_dir = Path(__file__).parent / "images"
    output_dir.mkdir(exist_ok=True)
    
    # Generate toolbar image
    toolbar_path = output_dir / "toolbar.png"
    png_data = generate_toolbar_image()
    toolbar_path.write_bytes(png_data)
    
    print(f"Generated {toolbar_path}")
    print(f"  Size: {WIDTH}x{HEIGHT}")
    print(f"  Accent color: RGB{ACCENT}")
    print(f"  Tab line: {TAB_LINE_THICKNESS}px at row {TAB_LINE_START}")
    print(f"  Bottom line: {BOTTOM_LINE_THICKNESS}px at row {BOTTOM_LINE_ROW}")


if __name__ == "__main__":
    main()
