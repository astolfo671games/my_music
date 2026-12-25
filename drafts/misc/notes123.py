# Created @ 08.03.2026, 9:16:46 PM

def run():
    for i in range(1, 12):
        print(round(2 ** (i / 12), 3),
              2 ** (i / 12) - round(2 ** (i / 12), 3))

def run2():
    s: set = set()
    d: dict[tuple: tuple] = {}
    for i in range(1, 8):
        for j in range(1, 8):
            for k in range(1, 8):
                if sum([i, j, k]) == 10:
                    s.add(tuple(sorted([i, j, k])))
    for ord_tri in s:
        d[ord_tri] = tuple([ord_tri[0] * (i & 1) +
        ord_tri[1] * (i >> 1 & 1) +
        ord_tri[2] * (i >> 2 & 1) for i in range(8)])
    print("\n".join([str(i) + str(d[i]) for i in d]))

if __name__ == "__main__":
    run2()