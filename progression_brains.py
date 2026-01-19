from dataclasses import dataclass
from theory_derived import Chord, Scale, Notes, Scales, ChordTypes, ScaleDegrees
import musical_filters as mf
import random as r

# Da BRAIZ 4 da Generator \m/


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

    def chord_choice(self, prev_chord: Chord) -> Chord:
        scores = [
            (
                chord,
                mf.score_chord(
                    mf.Context(scale=self.scale, chord=chord, prev_chord=prev_chord)
                ),
            )
            for chord in self.pool
        ]
        weights = [max(score, 0.1) for _, score in scores]
        c = r.choices([(c, points) for c, points in scores], weights=weights, k=1)[0]
        print(f"{c[0].name} has {c[1]}")
        return c[0]

    def diatonic_degree(self, chord: Chord) -> str:
        scale = Scale(self.tonic, self.scale).notes
        deg = ScaleDegrees(scale.index(chord.root)).name
        try:
            deg
        except ValueError:
            print(f"{chord.name} is borrowed chord")
        else:
            return deg


if __name__ == "__main__":
    p = ProgressionBrainz(Scale(Notes.C, Scales.MAJOR))
    p.chord_choice
    p.pass_filters
    # p.degree(Chord(Notes.A, ChordTypes.MAJ))
    # p.chord_choice
    # print(p.comm_note(p.chord_choice))
    # print(p.filters[IN_KEY].)
