import re
import sys


def solve(data):
    n = len(data)
    if n < 2:
        return data + b"1" if n else b""
    if n > 24576:
        sample = data[:4096] + data[n // 2 - 2048:n // 2 + 2048] + data[-4096:]
    else:
        sample = data
    rep = sum(map(int.__eq__, sample, sample[1:])) / (len(sample) - 1)
    if rep < 0.40:
        # Mostly singletons: interleave a "1" after every letter at C speed
        # (bytearray slice assignment), then let one regex pass merge the
        # relatively few repeated runs via a callback.
        counts = [str(i).encode() for i in range(1025)]

        def repl(m):
            try:
                return m[1] + counts[len(m[0]) >> 1]
            except IndexError:
                return m[1] + str(len(m[0]) >> 1).encode()

        out = bytearray(2 * n)
        out[0::2] = data
        out[1::2] = b"1" * n
        return re.sub(rb"(?P<c>[a-z])1(?:(?P=c)1)+", repl, out)
    # Many/long runs: extract runs with one C regex pass, then format each
    # distinct run once; dict.__missing__ caches it and map+join stay in C.
    runs = re.findall(
        rb"a+|b+|c+|d+|e+|f+|g+|h+|i+|j+|k+|l+|m+|n+|o+|p+|q+|r+|s+|t+|u+|v+|w+|x+|y+|z+",
        data,
    )

    class RunTable(dict):
        def __missing__(self, run):
            value = run[:1] + str(len(run)).encode()
            self[run] = value
            return value

    return b"".join(map(RunTable().__getitem__, runs))


def main():
    argv = sys.argv
    if len(argv) > 1:
        arg = argv[1]
        if "/" in arg and arg.endswith(".in"):
            pairs = [(arg, arg[:-3].replace("/input/", "/output/", 1) + ".out")]
        else:
            ident = arg[:-3] if arg.endswith(".in") else arg
            pairs = [("/input/" + ident + ".in", "/output/" + ident + ".out")]
    else:
        import os

        pairs = [
            ("/input/" + name, "/output/" + name[:-3] + ".out")
            for name in sorted(os.listdir("/input"))
            if name.endswith(".in")
        ]
    for inp, outp in pairs:
        with open(inp, "rb") as f:
            data = f.read().rstrip(b"\r\n")
        with open(outp, "wb") as f:
            f.write(solve(data))


if __name__ == "__main__":
    main()
