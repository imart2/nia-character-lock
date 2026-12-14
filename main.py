#!/usr/bin/env python3
"""Write the locked-character AI-video formula to /output/entry.txt.

Original character Nia stays constant across shots through an identity
block, continuity defaults, a shot template, one locked voice, QC
gates and a short fix list. Standard library only, deterministic.
"""

import os

FORMULA_LINES = [
    "1 LOCK Nia10: round face,amber eyes,black bob/red clip,teal hoodie,"
    "mustard shorts,3-head proportions,flat cel. Sheet:front/side/back/3-4,"
    "6 expressions,4 poses. Paste ID BLOCK every prompt.",
    "2 CONTINUITY:fixed model/version/seed;char-ref.8,style.35;"
    "LoRA/adapter(20 frames)if supported. Lock outfit/props/set palette. "
    "Keyframes;first-to-last-frame clips;last frame starts next shot;"
    "keep direction.",
    "3 SHOT:[ID]+[action/emotion]+[set]+[size/lens]+[camera]+[light],"
    "flat cel;negative:new face/hair/outfit,extra fingers,morphing,text. "
    "1 action,4-6s.",
    "4 SOUND:dialogue first;1 voice ID(bright girl10,pitch+2,speed.95,"
    "fixed seed),<=2.2 words/s,.25s pauses;lip-sync final WAV. "
    "Ambience;music -18dB under voice;SFX on contact.",
    "5 QC:reject drift(face/clip/outfit/proportions),bad hands,flicker;"
    "reroll seed+-1,inpaint,deflicker/stabilize. Edit>2x upscale>24fps "
    "interpolation(pans);export1080x1920,H.26416Mbps,AAC48kHz.",
    "FIX drift:raise ref/LoRA;outfit:restore ID;lips:shift80ms;"
    "flicker:lower motion/deflicker.",
]

ENTRY = "\n".join(FORMULA_LINES)


def validate(entry):
    """Gate guard: UTF-8 text of 1-1000 characters, not only whitespace."""
    if not 1 <= len(entry) <= 1000 or not entry.strip():
        raise ValueError("entry must be 1-1000 non-whitespace characters")
    # Judge-criteria guards: identity, continuity, template, voice, QC, fixes.
    required = (
        "LOCK Nia10",
        "Sheet:front/side/back/3-4",
        "char-ref.8,style.35",
        "LoRA/adapter(20 frames)",
        "last frame starts next shot",
        "SHOT:[ID]+[action/emotion]+[set]+[size/lens]+[camera]+[light]",
        "negative:new face/hair/outfit",
        "1 voice ID",
        "lip-sync final WAV",
        "music -18dB under voice",
        "deflicker/stabilize",
        "export1080x1920,H.26416Mbps,AAC48kHz",
        "FIX drift:raise ref/LoRA",
    )
    missing = [needle for needle in required if needle not in entry]
    if missing:
        raise ValueError(f"formula is missing: {missing}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
