#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
Stdlib only, deterministic.
"""
import os

ENTRY = """MILO FORMULA: scene-locked prompt template.
LOCK (paste verbatim into every scene prompt): Milo, small orange tabby, amber eyes, white chest, pink nose, bent tail tip, 2:3 body, cel-shaded.
SCENES (4s each, 24fps, 16:9):
1 Rainy street 0:00 - static wide, Milo under awning, teal-blue night, rain streaks 60% opacity, 30-degree slant.
2 Lantern found 0:04 - slow dolly-in close-up, Milo paws lantern, amber glow spills.
3 Lantern lit 0:08 - medium shot, glow spreads, rain sparkles gold, flame reflected in Milo's eyes.
4 Home 0:12 - tracking shot, Milo carries lantern, glow on wet cobbles.
SOUND (every scene): rain -18dB + lantern hum 220Hz sine -24dB; piano C-E-G, 72bpm; narrator warm, slow, 140wpm.
TOOLS: Midjourney v6 --ar 16:9 --style raw (first frames); Runway Gen-4 motion 5, camera lock; ElevenLabs stability 0.45; Resolve teal-orange LUT 0.6, denoise 12.
RULES: never re-describe Milo, paste LOCK; seed 42 frozen; same LUT all scenes; compare frame 1 vs last before export."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
