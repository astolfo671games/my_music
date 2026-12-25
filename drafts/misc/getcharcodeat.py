# Created @ 08.03.2026, 4:34:30 PM

def run() -> str:
    f = open("header.wav", "r+b")
    f.seek(44)
    b: bytes = f.read()
    s: str = "\""
    for byte in b:
        if not chr(byte).isprintable():
            s += "\\x%02x" % byte
        else:
            s += chr(byte)
    return s + f"\".charCodeAt(t % {len(b)})"

if __name__ == "__main__":
    open("out.txt", "w+t").write(run())

'''
test file:
open("header.wav", "w+b").write(bytes([*[i for i in [0] * 44], *[i for i in range(32)], 48, 65, 97, 128, 132, 240, 239, 255]))
'''