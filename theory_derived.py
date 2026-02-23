from dataclasses import dataclass

from theory_const import (
    Scales,
    Notes,
    notation,
    scales_names,
    ScaleDegrees,
    Modes,
    mode_names,
    ChordTypes,
)

# Getting a particular Chord | Scale | Mode notes. Name formatting


@dataclass
class Scale:
    tonic: Notes
    scale: Scales

    @property
    def intervals(self) -> list[int]:
        return self.scale.value

    @property
    def notes(self) -> list[Notes]:
        notes = []
        for interval in self.intervals:
            note = (self.tonic.value + interval) % 12
            notes.append(Notes(note))
        return notes

    @property
    def name(self) -> str:
        return f"{notation[self.tonic]} {scales_names[self.scale]}"

    @property
    def degree(self):
        i = 0
        d = ScaleDegrees
        for n in self.notes:
            print(f"The note {notation[n]} is the {d(i)}")
            i += 1

    def __str__(self):
        notes = ", ".join(notation[n] for n in self.notes)
        return f"{self.name}: [{notes}]"


@dataclass
class Mode:

    tonic: Notes
    mode: Modes

    @property
    def intervals(self) -> list[int]:
        return self.mode.value

    @property
    def notes(self) -> list[Notes]:
        notes = []
        for interval in self.intervals:
            note = (self.tonic.value + interval) % 12
            notes.append(Notes(note))
        return notes

    @property
    def name(self) -> str:
        return f"{notation[self.tonic]} {mode_names[self.mode]}"

    def __str__(self):
        notes = ", ".join(notation[n] for n in self.notes)
        return f"{self.name}: [{notes}]"


@dataclass
class Chord:
    root: Notes
    chord_type: ChordTypes

    @property
    def intervals(self) -> list[int]:
        return self.chord_type.value

    @property
    def notes(self) -> list[Notes]:
        notes = []
        root_value = self.root.value
        for interval in self.intervals:
            note = (root_value + interval) % 12
            notes.append(Notes(note))
        return notes

    @property
    def name(self) -> str:
        return f"{notation[self.root]} {self.chord_type.name}"

    def __str__(self):
        notes = ", ".join(notation[n] for n in self.notes)
        return f"{self.name}: [{notes}]"


if __name__ == "__main__":
    test = Chord(Notes.A, ChordTypes.AUG)
    print(test.notes)
    print(test)
