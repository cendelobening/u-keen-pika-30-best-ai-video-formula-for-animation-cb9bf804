#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula for "Milo the Orange Cat and the Rain Lantern" to
/output/entry.txt. Pure standard library; no input files, no network.

The gate for this bounty requires /output/entry.txt to be UTF-8 text of
1 to 1000 characters, so the formula is written dense: every line earns
its place, and the character count is checked before writing.
"""

import os

ENTRY_TEXT = (
    "MILO FORMULA \u2014 lock character, sound, look.\n"
    "CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. "
    "Seed 4242 + ref milo_ref.png, first line of EVERY prompt, verbatim.\n"
    "SOUND: soft rain loop, gentle piano 72bpm, Milo's warm meow \u2014 one "
    "cloned voice, same ElevenLabs voice ID every scene.\n"
    "QUALITY: 1080x1920, 9:16, 24fps, Pixar-style 3D, soft warm light, "
    "motion 5/10, slow push-in only.\n"
    "TEMPLATE: [MILO]+[ACTION]+[RAIN SETTING]+[LIGHT]+[CAMERA]+seed 4242, "
    "9:16, 24fps, Pixar 3D.\n"
    "FLOW: 1) sheet+ref 2) stills 3) image-to-video 4) sound+voice 5) QC vs "
    "ref, redo drift.\n"
    "TOOLS: Midjourney > Runway Gen-4 > ElevenLabs > CapCut.\n"
    "S1: Milo (seed 4242) walks alone in gentle rain, lantern unlit, "
    "grey-blue light.\n"
    "S2: Milo (seed 4242) smiles as the lantern glows warm gold; rain turns "
    "to sparkles.\n"
    "S3: Milo (seed 4242) shares the light with friends under one big "
    "umbrella.\n"
    "NEGATIVE: no extra cats, no text.\n"
    "CARRY-OVER: last frame = first frame of next; same seed, ref, voice, "
    "grade.\n"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = ENTRY_TEXT
    n_chars = len(text)
    if not (MIN_CHARS <= n_chars <= MAX_CHARS):
        raise SystemExit(
            "entry is %d characters, gate needs %d-%d"
            % (n_chars, MIN_CHARS, MAX_CHARS)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print("wrote %s (%d characters, %d bytes, mode 0644)"
          % (OUTPUT_PATH, n_chars, len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()
