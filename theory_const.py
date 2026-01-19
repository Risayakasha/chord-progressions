from enum import Enum

# Musical truths live here


class Notes(Enum):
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


notation = {
    Notes.C: "C",
    Notes.Cs: "C#",
    Notes.D: "D",
    Notes.Ds: "D#",
    Notes.E: "E",
    Notes.F: "F",
    Notes.Fs: "F#",
    Notes.G: "G",
    Notes.Gs: "G#",
    Notes.A: "A",
    Notes.As: "A#",
    Notes.B: "B",
}


class Intervals(Enum):
    UNISON = 0
    MINOR_SECOND = 1
    MAJOR_SECOND = 2
    MINOR_THIRD = 3
    MAJOR_THIRD = 4
    FOURTH = 5
    TRITONE = 6
    FIFTH = 7
    MINOR_SIXTH = 8
    MAJOR_SIXTH = 9
    MINOR_SEVENTH = 10
    MAJOR_SEVENTH = 11
    OCTAVE = 12
    NINTH = 14
    ELEVENTH = 17


class ChordTypes(Enum):
    # TRIADS
    MAJ = [0, 4, 7]
    MIN = [0, 3, 7]
    AUG = [0, 4, 8]
    DIM = [0, 3, 6]
    SUS2 = [0, 2, 7]
    SUS4 = [0, 5, 7]
    # EXTENDED
    DOM7 = [0, 4, 7, 10]
    MAJ7 = [0, 4, 7, 11]
    MIN7 = [0, 3, 7, 10]
    MINMAJ7 = [0, 3, 7, 11]
    MIN9 = [0, 3, 7, 10, 14]
    MAJ9 = [0, 4, 7, 11, 14]
    MAJ11 = [0, 4, 7, 11, 14, 17]
    MIN11 = [0, 3, 7, 10, 14, 17]


class Scales(Enum):
    # MAJOR
    MAJOR = [0, 2, 4, 5, 7, 9, 11]
    PENTATONIC_MAJOR = [0, 2, 4, 7, 9]
    BLUES_MAJOR = [0, 2, 3, 4, 7, 9]
    # MINOR
    MINOR = [0, 2, 3, 5, 7, 8, 10]
    HARMONIC_MINOR = [0, 2, 3, 5, 7, 8, 11]
    MELODIC_MINOR = [0, 2, 3, 5, 7, 9, 11]
    PENTATONIC_MINOR = [0, 3, 5, 7, 10]
    BLUES_MINOR = [0, 3, 5, 6, 7, 10]
    # DIMINISHED
    DIMINISHED_W_H = [0, 2, 3, 5, 6, 8, 9, 11]
    DIMINISHED_H_W = [0, 1, 3, 4, 6, 7, 9, 10]
    # SPECIAL
    WHOLETONE = [0, 2, 4, 6, 8, 10]
    CHROMATIC = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

    # IONIAN = [0, 2, 4, 5, 7, 9, 11]
    # DORIAN = [0, 2, 3, 5, 7, 9, 10]
    # PHRYGIAN = [0, 1, 3, 5, 7, 8, 10]
    # LYDIAN = [0, 2, 4, 6, 7, 9, 11]
    # MYXOLYDIAN = [0, 2, 4, 5, 7, 9, 10]
    # AEOLIAN = [0, 2, 3, 5, 7, 8, 10]
    # LOCRIAN = [0, 1, 3, 5, 6, 8, 10]


scales_names = {
    Scales.MAJOR: "Major Scale",
    Scales.PENTATONIC_MAJOR: "Minor Scale",
    Scales.BLUES_MAJOR: "Major Blues Scale",
    Scales.MINOR: "Minor Scale",
    Scales.HARMONIC_MINOR: "Harmonic Minor Scale",
    Scales.MELODIC_MINOR: "Melodic Minor Scale",
    Scales.PENTATONIC_MINOR: "Minor Pentatonic Scale",
    Scales.BLUES_MINOR: "Minor Blues Scale",
    Scales.DIMINISHED_W_H: "Diminnished W/H Scale ",
    Scales.DIMINISHED_H_W: "Diminished H/W Scale",
    Scales.WHOLETONE: "Wholetone Scale",
    Scales.CHROMATIC: "Chromatic Scale",
    # Scales.IONIAN: "Ionian",
    # Scales.DORIAN: "Dorian",
    # Scales.PHRYGIAN: "Phrygian",
    # Scales.LYDIAN: "Lydian",
    # Scales.MYXOLYDIAN: "Myxolydian",
    # Scales.AEOLIAN: "Aeloian",
    # Scales.LOCRIAN: "Locrian",
}


class Modes(Enum):
    IONIAN = [0, 2, 4, 5, 7, 9, 11]
    DORIAN = [0, 2, 3, 5, 7, 9, 10]
    PHRYGIAN = [0, 1, 3, 5, 7, 8, 10]
    LYDIAN = [0, 2, 4, 6, 7, 9, 11]
    MYXOLYDIAN = [0, 2, 4, 5, 7, 9, 10]
    AEOLIAN = [0, 2, 3, 5, 7, 8, 10]
    LOCRIAN = [0, 1, 3, 5, 6, 8, 10]


mode_names = {
    Modes.IONIAN: "Ionian",
    Modes.DORIAN: "Dorian",
    Modes.PHRYGIAN: "Phrygian",
    Modes.LYDIAN: "Lydian",
    Modes.MYXOLYDIAN: "Myxolydian",
    Modes.AEOLIAN: "Aeloian",
    Modes.LOCRIAN: "Locrian",
}


class ScaleDegrees(Enum):
    I = 0
    II = 1
    III = 2
    IV = 3
    V = 4
    VI = 5
    VII = 6


# for intervals in Intervals:
#     print(intervals.name)
