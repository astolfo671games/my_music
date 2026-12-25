#!/bin/python3

g = [
[0, 8, 16, 24, 7, 19, 30],
[0, 8, 15, 23, 7, 18, 29],
[1, 9, 16, 24, 8, 19, 30],
[0, 3, 8, 14, 22, 29, 30]
]
o = 0
l_start = 1
c_start = 0
range_ = 16
prec = 1
c_range = 64
c_prec = 1
mod_range = 0, 32
hrange = 0, 64

for h in range(*hrange):
    for i in range(range_ * prec):
        for j in range(c_range * c_prec):
            for k in range(*mod_range):
                a = []
                #lin, const = l_start + i / prec, c_start + j / c_prec
                lin, const = l_start, c_start
                for x in range(10):
                    a.append(x * lin + const & h ^ k)
                for arr in g:
                    f = True
                    for el in arr:
                        if el not in a:
                            f = False
                    if f:
                        o += 1
                        print(a, lin, const, k)
                if o >= 100:
                    raise Exception("Stop!")
