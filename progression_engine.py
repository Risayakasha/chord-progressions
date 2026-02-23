from dataclasses import dataclass
from theory_derived import Chord, Scale, Notes, Scales, ChordTypes
import musical_filters
import random as r

# The Brain of the Generator.


# Collecting the pool of all possible chords
class ChordPool:
    chord_pool = [
        Chord(root, chord_type) for root in Notes for chord_type in ChordTypes
    ]

    @property
    def pool(self) -> list[Chord]:
        return self.chord_pool


@dataclass
class ProgressionBrainz:

    scale: Scale
    pool = ChordPool().pool

    # Picking the chord based on weighted probability
    def chord_choice(self, prev_chord: Chord) -> Chord:

        # Send each chord from the chord pool + context for filtering and evaluation. Collect chord-score pairs.
        scores = [
            (
                chord,
                musical_filters.score_chord(
                    musical_filters.Context(
                        scale=self.scale, chord=chord, prev_chord=prev_chord
                    )
                ),
            )
            for chord in self.pool
        ]

        # Assigning weights to all the chord based on their score.
        weights = [max(score, 0.1) for _, score in scores]

        # Randomly chosing a chord for the progression.
        chord = r.choices([(chord, p) for chord, p in scores], weights=weights, k=1)[0]

        # Bug checking print statement
        print(f"{chord[0].name} has {chord[1]}")
        return chord[0]


if __name__ == "__main__":
    p = ProgressionBrainz(Scale(Notes.C, Scales.MAJOR))
    p.chord_choice
    # p.pass_filters
    # p.degree(Chord(Notes.A, ChordTypes.MAJ))
    # p.chord_choice
    # print(p.comm_note(p.chord_choice))
    # print(p.filters[IN_KEY].)
