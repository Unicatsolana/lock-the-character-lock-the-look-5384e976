"""Lock the character, lock the look: one reusable video formula.

Deterministic, standard library only. Writes the formula to
/output/entry.txt, or to the path given as first argument.
"""

import os
import sys

ENTRY = '1 Reference sheet:views/expressions/poses 4/7/4.Anchors:[Pip,round face,amber eyes,teal bob+star clip L,freckles L,mustard top,red scarf,head:body1:3.5].Lock face/hair/outfit/palette/proportions;LoRA/adapter:25 crops;char-ref .8.\n2 Shot:"[ANCHORS],[action+expression],[place+props],[WS/MS/CU,lens,move],[lighting],style:flat2D" Negative:changed face/hair/outfit,6 fingers,text,morph,flicker.Seed+shot#;ref/shot;keyframe first.\n3 Continuity:same seed/ref/LoRA wt;lock wardrobe/props/bg;open wide;transition:cut on action,match eyeline/direction,last frame seeds next;1 change/re-roll.\n4 Sound:1 voice profile/clone[bright,fast,lisp];dialogue once,-14LUFS,lip-sync phonemes,.3s pauses;ambience-28/music-22dB ducked,SFX on contact.\n5 QC:shot vs sheet face/clip/outfit/palette/proportions;voice A/B sample.Fail=re-roll seed+1/ref up.Deflicker,inpaint artifacts,12>24fps interpolate,2x upscale last;export 1080p H264 CRF16 AAC320k.\nFix:drift=ref up;flicker=motion down;lips=retime audio;muddy=music-3dB.'


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
