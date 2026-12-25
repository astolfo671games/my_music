from const import *

class Expr:
    name: str
    expr: str

    def __init__(self, s: str):
        tokens: list[int] = split(RE_SPLIT, s, maxsplit = 1)
        self.name = tokens[NAME]
        self.expr = tokens[EXPR]

class Func(Expr):
    args: list[int]

    def __init__(self, s: str):
        tokens: list[int] = split(RE_SPLIT, s, maxsplit = 2)
        super().__init__(tokens[NAME] + "=" + tokens[EXPR])
        self.args = split(RE_ARGS, tokens[ARGS][1: -1])