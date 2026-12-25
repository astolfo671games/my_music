#!/bin/python3

from func import *

def compiler(f: TextIO):
    open("out.txt", "w+t").write(get_c_code(f.readlines()))

if __name__ == "__main__":
    compiler(open("in.txt"))