# Created @ 27.03.2026, 12:28:08 PM

from math import log, exp2
from random import shuffle

C: float = log(2) / 12
C_SD2: float = (log(2) / 12) ** 2 / 2
"""0.99, 22, 0.07, 0.05"""
START_P: float = 0.04
PREC: int = 40000
DIV: int | float = 50
START_P2: float = 0
PREC2: int = 4000000
DIV2: int | float = 200
TERMS: int = 12

def transpose(note: int, interval: int) -> int:
    return (note + interval) % TERMS

MAJOR_SCALE: list[int] = [0, 2, 4, 5, 7, 9, 11]
C_SHARP_MAJOR: list[int] = [transpose(_, 1) for _ in MAJOR_SCALE]

def asdf():
    notes: int = [7, 8, 10, 12, 15, 17, 19, 20, 22]
    base_mult: float =  (220 * pow(2, notes[0] / 12)) / 750
    print(base_mult)
    for note in [_ / 12 for _ in notes]:
        freq: float = 220 * pow(2, note)
        freq_mult: float =  (220 * pow(2, note)) / 750
        print(notes.index(note * 12), freq, round(freq_mult, 6))

"""
0 329.6275569128699 0.439503
1 349.2282314330039 0.465638
2 391.99543598174927 0.522661
3 440.0 0.586667
4 523.2511306011972 0.697668
5 587.3295358348151 0.783106
6 659.2551138257398 0.879007
7 698.4564628660078 0.931275
8 783.9908719634985 1.045321
"""

def f(x: float, a: float) -> float:
    return abs((a + C * x + (C * x) ** 2 / 2 + (C * x) ** 3 / 6) / a - exp2(x / 12))

def f2(x: float, a: float) -> float:
    return abs(1 / (1 - x / a) - exp2(x / 12))

def f_better_than_taylor_l(x: float, a: float) -> float:
    return abs((1 + a * x) - exp2(x / 12))

def f_better_than_taylor_q(x: float, a: float) -> float:
    return abs((1 + 0.073425 * x + a * x ** 2) - exp2(x / 12))

def f_better_than_taylor_lq(x: int | float, b: float, a: float) -> float:
    return abs((1 + b * x + a * x ** 2) - exp2(x / 12))

def sdfg():
    a_val: dict[float: float] = {START_P + 1 / PREC * _: 0.0 for _ in range(int(PREC // DIV))}
    for a in [*a_val]:
        a_val[a] = sum([f_better_than_taylor_l(x, a) for x in range(TERMS)])
    s_val: dict[float: float] = {a_val[_]: _ for _ in [*a_val]}
    print(f"Minimum value:\na = {s_val[min(s_val)]}\nx = {min(s_val)}")

def sdfg2(arr: list[int]):
    b_val: dict[float: float] = {START_P + 1 / PREC * _: 0.0 for _ in range(int(PREC // DIV))}
    a_val: dict[float: float] = {START_P2 + 1 / PREC2 * _: 0.0 for _ in range(int(PREC2 // DIV2))}
    s_val: dict[float: tuple[float, float]] = {}
    for b in [*b_val]:
        for a in [*a_val]:
            s: float = sum([f_better_than_taylor_lq(x, b, a) for x in arr])
            if s < .007:
                s_val[s] = (b, a)
    print(f"Minimum value:\nb, a = {s_val[min(s_val)]}\nx = {min(s_val)}")
    # print(sum([f_better_than_taylor_lq(x, .05575, .002243) for x in range(TERMS)]))

def bits(*args: int):
    for i in range(16):
        a = [_ ^ i for _ in args]
        print(i, a, max(a) - min(a))

if __name__ == "__main__":
    sdfg2(C_SHARP_MAJOR)

"""
(0, 1, 3, 5, 8, 9) ^ 2 = (3, 2, 0, 6, 11, 10)
for mult in [1, 3, 7, 9]:
    for i in range(16):
        print(i)
        for j in range(16):
            for k in range(16, 32):
                for x0 in range(5):
                    orig: list[int] = [(_ * mult + x0) % 10 for _ in range(6)]
                    for sh in range(50):
                        shuffle(orig)
                        a: list[int] = [(_ << i) ^ j % k for _ in orig]
                        if a == [*args]:
                            print(i, j, k, orig, a)]
2 [2, 6, 5, 9] 7
base_deviation = 0.068
"""