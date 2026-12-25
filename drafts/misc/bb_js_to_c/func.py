from classes import *

def parse_args(fcall: str, f: Func) -> str:
    fcall = fcall.replace(" ", "")
    exp: str = f.expr.replace("(", "þ").replace(")", "ÿ")
    sub_args: list[str] = split(RE_ARG, fcall)[1: -1]
    for i, arg in enumerate(f.args):
        exp = exp.replace(arg, sub_args[i])
    return exp

def get_c_code(data: list[str]) -> str:
    data = [line.rstrip(",\n") for line in data if line != "\n"]
    lastline: str = data[-1]
    for line in reversed(data[:-1]):
        if match(RE_EXPR, line) and not match(RE_FUNC, line):
            e: Expr = Expr(line)
            lastline = lastline.replace(e.name, e.expr)
        elif match(RE_FUNC, line):
            f: Func = Func(line)
            fcalls: list[str] = findall(f.name + RE_FID, lastline)
            for fcall in fcalls:
                lastline = lastline.replace(fcall, parse_args(fcall, f))
    return lastline.replace("þ", "(").replace("ÿ", ")")