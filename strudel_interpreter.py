from enum import Enum
from theory_derived import Chord, Notes, ChordTypes

# Interpreter for Strudel.cc can be found here


# Just some vocabulary for the formatter
class Vocab(str, Enum):
    C = 0
    Cs = 1
    D = 2
    Ds = 3
    E = 4
    F = 5
    Fs = 6
    G = 7
    Gs = 8
    A = 9
    As = 10
    B = 11


strud = {
    Vocab.C: "c",
    Vocab.Cs: "c#",
    Vocab.D: "d",
    Vocab.Ds: "d#",
    Vocab.E: "e",
    Vocab.F: "f",
    Vocab.Fs: "f#",
    Vocab.G: "g",
    Vocab.Gs: "g#",
    Vocab.A: "a",
    Vocab.As: "a#",
    Vocab.B: "b",
}


class StrudelInterpreter:

    # This assigns the octaves to the notes. Necessary no escape unpleasant mush of sound with extended chords :)
    def chord(self, chord: Chord) -> list[Notes]:
        notes = []
        for i in chord.intervals:
            octave = "4" if i >= 12 else "3"
            note = Notes((chord.root.value + i) % 12)
            notes.append(strud[Vocab[note.name]] + octave)
        return notes

    # This builds Strudel notation from the progression, there's an option below to make the chords be strumed
    def format_progression(self, progression: list, strum: bool):
        prog = []

        for c in progression:
            if strum is True:
                chord = " ".join(c)
                str = f"[{chord}]"
                prog.append(str)
            else:
                chord = ", ".join(c)
                str = f"[{chord}]"
                prog.append(str)

        strud_prog = " ".join(prog)
        return f'note("<{strud_prog}>").sound("piano")'

    def progression(self, progression: list[Chord]) -> str:
        prog = []
        for chord in progression:
            prog.append(self.chord(chord))
        # You can set strum to True if want
        return self.format_progression(prog, False)


if __name__ == "__main__":
    i = StrudelInterpreter()
    # print(i)
    p = i.progression(
        [
            Chord(Notes.A, ChordTypes.MAJ),
            Chord(Notes.E, ChordTypes.MAJ),
            Chord(Notes.A, ChordTypes.MAJ11),
        ]
    )
    c = i.chord(Chord(Notes.A, ChordTypes.MAJ))
    print(p)
    # print(c)
