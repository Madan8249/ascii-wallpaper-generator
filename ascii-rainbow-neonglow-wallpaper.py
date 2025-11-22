#!/usr/bin/env python3
"""
ASCII Wallpaper Generator — Multi-font (Linux + Windows)
Fonts supported: slant, block, banner3-D, starwars, doom, script, etc.
Manual wallpaper setting, generates PNG.
"""

import argparse
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pyfiglet

# ---------- Helper Functions ----------
def find_monospaced_font():
    """Return path to a common monospace font."""
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",   # Linux
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
        "C:\\Windows\\Fonts\\consola.ttf",                       # Windows
        "C:\\Windows\\Fonts\\lucon.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return None

def generate_ascii_art(text, font_name="slant"):
    try:
        return pyfiglet.figlet_format(text, font=font_name)
    except Exception:
        print(f"⚠️ Font '{font_name}' not found, falling back to 'slant'")
        return pyfiglet.figlet_format(text, font="slant")

def measure_text(draw, text, font):
    try:
        bbox = draw.textbbox((0,0), text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        return w, h
    except Exception:
        return draw.textsize(text, font=font)

def best_font_for_width(ascii_lines, target_width, padding, font_path):
    if not font_path:
        return ImageFont.load_default()
    max_size = 40
    min_size = 8
    test_img = Image.new("RGB", (100,100))
    draw = ImageDraw.Draw(test_img)
    for size in range(max_size, min_size-1, -1):
        try:
            f = ImageFont.truetype(font_path, size=size)
        except Exception:
            continue
        widest = max(measure_text(draw, line, f)[0] for line in ascii_lines)
        if widest <= (target_width - 2*padding):
            return f
    return ImageFont.truetype(font_path, size=min_size)

def get_rainbow_color(position, total_width):
    """Generate rainbow color based on diagonal position (x coordinate)."""
    import colorsys
    hue = position / total_width
    rgb = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
    return (int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255))

def create_image_from_ascii(ascii_art, width=1920, height=1080,
                            bg_color=(8,12,40), text_color=(54,172,255), padding=32):
    lines = ascii_art.splitlines()
    font_path = find_monospaced_font()
    font = best_font_for_width(lines, width, padding, font_path)

    # Create base image with dark cyberpunk background
    img = Image.new("RGB", (width, height), (5, 0, 15))
    
    # Create glow layers
    glow_layer1 = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    glow_layer2 = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    main_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    
    draw_glow1 = ImageDraw.Draw(glow_layer1)
    draw_glow2 = ImageDraw.Draw(glow_layer2)
    draw_main = ImageDraw.Draw(main_layer)

    _, line_height = measure_text(draw_main, "A", font)
    line_height += 2
    total_height = line_height * len(lines)
    y = max(padding, (height - total_height)//2)

    for line in lines:
        w, h = measure_text(draw_main, line, font)
        x = max(padding, (width - w)//2)
        
        # Draw each character with neon glow effect
        char_x = x
        for char in line:
            if char.strip():  # Only draw non-whitespace characters
                color = get_rainbow_color(char_x, width)
                
                # Outer glow (strongest, most blurred)
                glow_color1 = (*color, 80)
                draw_glow1.text((char_x, y), char, font=font, fill=glow_color1)
                
                # Inner glow (medium)
                glow_color2 = (*color, 150)
                draw_glow2.text((char_x, y), char, font=font, fill=glow_color2)
                
                # Main bright text
                bright_color = tuple(min(c + 80, 255) for c in color)
                draw_main.text((char_x, y), char, font=font, fill=(*bright_color, 255))
                
            char_w, _ = measure_text(draw_main, char, font)
            char_x += char_w
        
        y += line_height

    # Apply blur to glow layers for neon effect
    glow_layer1 = glow_layer1.filter(ImageFilter.GaussianBlur(radius=15))
    glow_layer2 = glow_layer2.filter(ImageFilter.GaussianBlur(radius=8))
    
    # Composite all layers
    img.paste(glow_layer1, (0, 0), glow_layer1)
    img.paste(glow_layer2, (0, 0), glow_layer2)
    img.paste(main_layer, (0, 0), main_layer)
    
    return img

# ---------- CLI ----------
def parse_args():
    parser = argparse.ArgumentParser(description="ASCII Wallpaper Generator — Multi-font")
    parser.add_argument("--text", "-t", type=str, default="WELCOME", help="Text to render")
    parser.add_argument("--font", "-f", type=str, default="slant", help="Font name (slant, block, banner3-D, starwars, doom, script, etc.)")
    parser.add_argument("--width", type=int, default=1920, help="Image width")
    parser.add_argument("--height", type=int, default=1080, help="Image height")
    parser.add_argument("--outfile", "-o", type=str, default="ascii_wallpaper.png", help="Output PNG filename")
    return parser.parse_args()

def main():
    args = parse_args()
    ascii_art = generate_ascii_art(args.text, font_name=args.font)
    print(ascii_art)  # optional: preview in terminal
    img = create_image_from_ascii(ascii_art, width=args.width, height=args.height)
    out_path = os.path.abspath(args.outfile)
    img.save(out_path)
    print(f"✅ Wallpaper image generated at: {out_path}")
    print("Manually set this image as your wallpaper in Linux or Windows.")

if __name__ == "__main__":
    main()
