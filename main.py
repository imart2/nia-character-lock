"""Lock the Character, Lock the Look.

Writes one reusable AI-video formula (993 characters) to
/output/entry.txt. The formula locks an original character (Nia),
one voice, and a polished finish across every shot.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "1 LOCK Nia10: round face,amber eyes,black bob/red clip,teal hoodie,"
    "mustard shorts,3-head proportions,flat cel. Sheet:front/side/back/3-4,"
    "6 expressions,4 poses. Paste ID BLOCK every prompt.\n"
    "2 CONTINUITY:fixed model/version/seed;char-ref.8,style.35;"
    "LoRA/adapter(20 frames)if supported. Lock outfit/props/set palette. "
    "Keyframes;first-to-last-frame clips;last frame starts next shot;"
    "keep direction.\n"
    "3 SHOT:[ID]+[action/emotion]+[set]+[size/lens]+[camera]+[light],"
    "flat cel;negative:new face/hair/outfit,extra fingers,morphing,text. "
    "1 action,4-6s.\n"
    "4 SOUND:dialogue first;1 voice ID(bright girl10,pitch+2,speed.95,"
    "fixed seed),<=2.2 words/s,.25s pauses;lip-sync final WAV. "
    "Ambience;music -18dB under voice;SFX on contact.\n"
    "5 QC:reject drift(face/clip/outfit/proportions),bad hands,flicker;"
    "reroll seed+-1,inpaint,deflicker/stabilize. Edit>2x upscale>24fps "
    "interpolation(pans);export1080x1920,H.26416Mbps,AAC48kHz.\n"
    "FIX drift:raise ref/LoRA;outfit:restore ID;lips:shift80ms;"
    "flicker:lower motion/deflicker."
)


def main():
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip()
    # Judge criteria guards: character, sound, finish, template, fixes.
    for needle in (
        "LOCK Nia10",
        "Sheet:front/side/back/3-4",
        "LoRA/adapter",
        "last frame starts next shot",
        "SHOT:[ID]+[action/emotion]+[set]+[size/lens]+[camera]+[light]",
        "negative:",
        "1 voice ID",
        "lip-sync final WAV",
        "music -18dB under voice",
        "deflicker/stabilize",
        "export1080x1920",
        "FIX drift:",
    ):
        assert needle in ENTRY, needle
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
