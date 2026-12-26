#python3 ccom12tet.py C0 1234 0,1,2,3,4,5

from os import system
from argparse import *
from re import match

FREQ_1: float = 44100 / 256
note_dict: dict = {"C": -9, "C#": -8, "Db": -8, "D": -7, "D#": -6, "Eb": -6,
"E": -5, "F": -4, "F#": -3, "Gb": -3, "G": -2, "G#": -1, "Ab": -1, "A": 0,
"A#": 1, "Bb": 1, "B": 2, "0": 0}

def print_err(msg: str):
    raise Exception(f"[Error] {msg}")

def argument_parser(arg_list: dict) -> Namespace:
    parser = ArgumentParser()
    for arg in arg_list:
        parser.add_argument(arg, type = arg_list[arg])
    return parser.parse_args()

def get_str(root_note: str, accuracy: int, notes: str) -> str:
    A0: float = 27.5
    if (not match(r"^(\d+,)*\d+$|^\d+?-\d+$", notes) or not
    match(r"^[A-G][#b]?\d$|^00$", root_note)):
        print_err("error")

    if "-" in notes:
        r = notes.split("-")
        notes = ",".join([str(n) for n in range(int(r[0]), int(r[1]) + 1)])
        print(notes)

    if root_note == "00":
        A0 = FREQ_1

    n_list: list[float] = [round(A0 * 2 ** int(root_note[-1]) * 2 **
    ((note_dict[root_note[:-1]] + int(note)) / 12) / FREQ_1 * accuracy)
    for note in notes.split(",")]
    b: int = n_list[0]
    n_list = [note - b for note in n_list]
    a: int = max(n_list) + n_list[1] + 1
    return f"*{a}%" + "%".join([str(a * i - n_list[i])
           for i in range(len(n_list) - 1, 0, -1)]) + f"+{b}"

if __name__ == "__main__":
    system("clear")
    args: Namespace = argument_parser({
        "root_note": str,
        "accuracy": int,
        "notes": str,
    })
    s: str = get_str(args.root_note, args.accuracy, args.notes)
    print(s)
    print([eval(f"n{s}") for n in range(len(s.split("%")))])
