"""Best AI Video Formula entry — a compact repeatable formula for AI animation video."""
from os import environ
from pathlib import Path

# Cap is 1000 characters, counted on the str itself.

ENTRY = "FORMULA: lock one reference sheet (front, side, back) + fixed seed + one prompt prefix for every scene. TEMPLATE: 'Same character, {action}, {setting}, {lighting}, cinematic, 24fps, consistent style'. WORKFLOW: storyboard 6 shots, generate keyframes, interpolate, upscale, colour grade. SOUND: one voice model + one music bed, normalised to -14 LUFS. SETTINGS: 16:9, 24fps, CFG 7, 30 steps. Change only {action} and {setting}; never the prefix, the seed, or the voice."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 1000:
        raise ValueError(f"entry length {len(text)} is outside 1..1000")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
