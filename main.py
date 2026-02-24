from theory_derived import Notes, Scales, Scale
from dataclasses import dataclass
from progression_engine import ProgressionBrainz as PB
from strudel_interpreter import StrudelInterpreter

# The glorious command centre for Generation. You can change the key and lenght of the progression below


@dataclass
class Progression:

    scale: Scale
    length: int = 4  # be-lower

    @property
    def generate(self):
        prog = []

        brains = PB(self.scale)
        prev_chord = None

        while len(prog) != self.length:
            chord = brains.chord_choice(prev_chord)
            prog.append(chord)
            prev_chord = chord
        for c in prog:
            name = c.name
            # A call to print chord names
            print(name)
        print("")
        # Formatted progression. Paste this inside Strudel.cc and hear how it sounds
        print(StrudelInterpreter().progression(prog))


# Change the key and progression legth here :)
p = Progression(Scale(Notes.C, Scales.MAJOR), 6)
p.generate
