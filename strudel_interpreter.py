from enum import Enum
from theory_derived import Chord, Notes, ChordTypes

# Interpreter for Strudel.cc can be found here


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

    def progression(self, progression: list[Chord]) -> list[str]:
        prog = []
        for chord in progression:
            prog.append(self.chord(chord))
        return self.format_progression(prog, False)

    def chord(self, chord: Chord) -> str:
        notes = []
        for i in chord.intervals:
            octave = "4" if i >= 12 else "3"
            note = Notes((chord.root.value + i) % 12)
            notes.append(strud[Vocab[note.name]] + octave)
        return notes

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
