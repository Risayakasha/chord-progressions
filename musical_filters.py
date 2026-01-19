from enum import Enum
from dataclasses import dataclass
from theory_derived import Notes, Scale, Scales, Chord, ChordTypes, Mode, Modes

# BEaUtiFull pL@yS for building Beutiful musical taste of da BRAINZ


@dataclass
class Context:
    scale: Scale
    chord: Chord
    prev_chord: Chord

    def __str__(self):
        pass


def in_key_filt(ctx: Context) -> bool:
    if set(ctx.chord.notes).issubset(ctx.scale.notes):
        return 10
    else:
        return 0


def borrowed_filt(ctx: Context) -> bool:
    for mode in Modes:
        mode_notes = Mode(ctx.scale.tonic, mode).notes
        if set(ctx.chord.notes).issubset(mode_notes):
            return 1
        else:
            return 0


def common_notes_filt(ctx: Context) -> bool:
    if ctx.prev_chord == None:
        return 0
    if bool(set(ctx.chord.notes) & set(ctx.prev_chord.notes)):
        return 5
    else:
        return 0


filters = [(in_key_filt, 1), (borrowed_filt, 0.6), (common_notes_filt, 0.8)]


def score_chord(ctx: Context) -> float:
    score = 0
    for filter, weight in filters:
        score += filter(ctx) * weight
    return score


if __name__ == "__main__":
    ctx = Context(
        Scale(Notes.C, Scales.MAJOR),
        Chord(Notes.C, ChordTypes.MAJ),
        Chord(Notes.C, ChordTypes.MAJ),
    )

    print(score_chord(ctx))
