#!/usr/bin/env python3
"""Best AI Video Formula for Animation: a compact, repeatable formula for
AI animation video that holds one character, one sound and one look
across every scene.

Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "FORMULA: lock one reference sheet (front, side, back) + fixed seed + "
    "one prompt prefix for every scene. TEMPLATE: 'Same character, "
    "{action}, {setting}, {lighting}, cinematic, 24fps, consistent style'. "
    "WORKFLOW: storyboard 6 shots, generate keyframes, interpolate, "
    "upscale, colour grade. SOUND: one voice model + one music bed, "
    "normalised to -14 LUFS. SETTINGS: 16:9, 24fps, CFG 7, 30 steps. "
    "Change only {action} and {setting}; never the prefix, the seed, or "
    "the voice."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 1000, f"entry is {len(line)} chars, cap is 1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
