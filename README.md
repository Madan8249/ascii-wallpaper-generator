# ASCII Wallpaper Generator (Slant font, Cyber Blue theme)

## Overview
This package generates a desktop wallpaper image with large ASCII-art text using the *slant* pyfiglet font and a **Cyber Blue** theme (dark-blue background with electric-blue text).

## Contents
- `ascii_wallpaper.py` — Main script. Uses `pyfiglet` and `Pillow`.
- `requirements.txt` — Required Python packages.
- `run_generate.bat` — Example Windows batch to run and auto-set wallpaper.
- `LICENSE` — MIT License.

## Quick start (Windows)

1. Install Python 3.8+ and ensure `python` is in PATH.
2. From a Command Prompt, install dependencies:

   ```
   pip install -r requirements.txt
   ```
3. Generate wallpaper and set it as desktop background:
   ```
   python3 ascii_wallpaper.py --text "YOUR CUSTOM TEXT BACKGROUND" --font banner3-D --width 1920 --height 1080 --outfile madan_banner3-D.png
   
   ```
   ```
   python3 ascii-rainbow-neonglow-wallpaper.py --text "WELCOME" --font banner3-D --width 1920 --height 1080 --outfile welcome02_banner3-D.png
   ```
   ```
   python3 ascii_rainbow_wallpaper.py --text "WELCOME" --font banner3-D --width 1920 --height 1080 --outfile welcome03_banner3-D.png
   ```
   
   
4. If auto-set fails, open the generated PNG and right-click -> *Set as desktop background*.

## Customization
- Change font style by editing the `font` parameter in `ascii_wallpaper.py` (default: `slant`).
- Change colors by editing `bg_color` and `text_color` variables (RGB tuples).

## Notes
- For best visual results, use a monospaced TrueType font installed in Windows. The script attempts to use Consolas / Lucida Console if available.
- The script is written to be simple and dependency-light.
- Install all dependencies inside the python Virtual Environment
- Run python code inside the virtual environment(venv) create virtual environment inside the project using `python3 -m venv venv`command.
- Active the Virtual Environment in your machine using `source venv/bin/activate` command.
- Deactivate simple type `deactivate` command in running environment.
