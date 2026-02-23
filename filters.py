from dataclasses import dataclass
from theory_derived import (
    Notes,
    Scale,
    Scales,
    Chord,
    ChordTypes,
    Mode,
    Modes,
)

# Evaluating the chords to fit the progression. Each filter adds score to the chords


# Getting all the needed contex for the fillters in one place
@dataclass
class Context:
    scale: Scale
    chord: Chord
    prev_chord: Chord | None = None


# Checking if the chord is in key
def in_key_filt(ctx: Context) -> int:
    # All the notes of a chord must be in the key
    if set(ctx.chord.notes).issubset(ctx.scale.notes):
        return 10
    else:
        return 0


# Checking if the chord is from a parallel mode
def borrowed_filt(ctx: Context) -> int:
    # Iterating throught all the modes
    for mode in Modes:
        mode_notes = Mode(ctx.scale.tonic, mode).notes
        # All the notes of a chord must be in a mode.
        if set(ctx.chord.notes).issubset(mode_notes):
            return 1
    return 0


# Checking if the chord has notes in common with a previous chord
def common_notes_filt(ctx: Context) -> int:
    if ctx.prev_chord is None:
        return 0
    if bool(set(ctx.chord.notes) & set(ctx.prev_chord.notes)):
        return 5
    else:
        return 0


# Weights for the filters. How important are the rules.
filters = [(in_key_filt, 1), (borrowed_filt, 0.6), (common_notes_filt, 0.8)]


# Scoring a chord based on points * importance of a filter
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

    # print(score_chord(ctx))
    deg = ctx.diatonic_degree(Chord(Notes.Ds, ChordTypes.MAJ))
    print(deg)
