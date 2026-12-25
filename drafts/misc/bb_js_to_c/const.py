from typing import TextIO
from re import match, split, findall

NAME: int = 0
ARGS: int = 1
EXPR: int = -1

RE_EXPR: str = r"^\w+\s*=\s*.+$"
RE_FUNC: str = r"^\w+\s*=\s*[(](\w+,\s*)*\w+[)]\s*=>\s*.+$"
RE_SPLIT: str = r"\s*=>?\s*"
RE_ARGS: str = r",\s*"
RE_ID: str = r"[a-zA-Z_]\w*"
RE_ARG: str = r"[(),]"
RE_FID: str = r"[(].+?[)]"