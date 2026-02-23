from theory_derived import Notes, Scales, Scale
from dataclasses import dataclass
from progression_brains import ProgressionBrainz as PB
from strudel_interpreter import StrudelInterpreter

# The glorious command centre for Generation


@dataclass
class Progression:

    scale: Scale

    @property
    def generate(self):
        prog = []

        brains = PB(self.scale)
        prev_chord = None

        while len(prog) != 4:
            chord = brains.chord_choice(prev_chord)
            prev_chord = chord
            prog.append(chord)
        for c in prog:
            name = c.name
            print(name)
        print(StrudelInterpreter().progression(prog))


p = Progression(Scale(Notes.C, Scales.MAJOR))
p.generate
# print(ChordPool().pool)
