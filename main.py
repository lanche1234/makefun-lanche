"""Fastest run-length encoder.

Reads the single input file in the input directory (one line of lowercase
letters, line end optional), run-length encodes it, and writes the answer to
the output directory with the same <id> and a .out extension.

Python 3.13, standard library only.  The hot loop is a tight byte loop over a
bytearray; a few C-level fast paths skip the loop for degenerate inputs
(a single run, or every run of length one) and for very long runs.
"""

import os

_CB = tuple(bytes([c]) for c in range(97, 123))  # letter byte objects, index c - 97
_TH = 512  # runs at least this long are lifted out of the Python loop


def _make_db():
    # decimal text for 0..999, the counts the loop sees almost always
    return tuple(str(n).encode() for n in range(1000))


def _loop(b, out, db):
    """Append the run-length encoding of b (non-empty) to the bytearray out."""
    ap = out.append
    it = iter(b)
    prev = next(it)
    n = 1
    for c in it:
        if c == prev:
            n += 1
        else:
            ap(prev)
            try:
                out += db[n]
            except IndexError:
                out += str(n).encode()
            prev = c
            n = 1
    ap(prev)
    try:
        out += db[n]
    except IndexError:
        out += str(n).encode()


def _run_end(b, s, c, th):
    """End of the run of byte c that starts at s and has length >= th."""
    cb = _CB[c - 97]
    lo = th
    step = th
    size = len(b)
    while s + lo + step <= size and b.startswith(cb * (lo + step), s):
        lo += step
        step <<= 1
    hi = lo + step
    if hi > size - s:
        hi = size - s
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if b.startswith(cb * mid, s):
            lo = mid
        else:
            hi = mid - 1
    return s + lo


def encode(b):
    n = len(b)
    if n == 0:
        return b''
    first = b[:1]
    if b[:64] == first * 64 and b.count(first) == n:
        # one run for the whole line
        return first + str(n).encode()
    sample = b[:4096]
    present = set(sample)
    doubled = False
    for c in range(97, 123):
        if c in present and b.find(_CB[c - 97] * 2) >= 0:
            doubled = True
            break
    if not doubled:
        for c in range(97, 123):
            if c not in present and b.find(_CB[c - 97] * 2) >= 0:
                doubled = True
                break
    if not doubled:
        # every run has length one: interleave the line with '1'
        out = bytearray(2 * n)
        out[0::2] = b
        out[1::2] = b'1' * n
        return bytes(out)

    # look for runs long enough to be worth lifting out of the Python loop
    th = _TH
    long_found = False
    for start in (0, n >> 1, n - 4096):
        if start < 0:
            start = 0
        window = b[start:start + 4096]
        for c in range(97, 123):
            if window.find(_CB[c - 97] * th) >= 0:
                long_found = True
                break
        if long_found:
            break

    db = _make_db()

    if long_found:
        longs = []
        for c in range(97, 123):
            pat = _CB[c - 97] * th
            p = b.find(pat)
            while p >= 0:
                e = _run_end(b, p, c, th)
                longs.append((p, e, c))
                p = b.find(pat, e)
        if longs:
            longs.sort()
            out = bytearray()
            pos = 0
            for s, e, c in longs:
                if s > pos:
                    _loop(b[pos:s], out, db)
                out.append(c)
                out += str(e - s).encode()
                pos = e
            if pos < n:
                _loop(b[pos:], out, db)
            return bytes(out)

    out = bytearray()
    _loop(b, out, db)
    return bytes(out)


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    names = os.listdir(indir)
    name = names[0]
    for x in names:
        if x.endswith('.in'):
            name = x
            break
    with open(indir + '/' + name, 'rb') as f:
        data = f.read()
    data = data.rstrip(b'\r\n')
    result = encode(data)
    if name.endswith('.in'):
        outname = name[:-3] + '.out'
    else:
        outname = os.path.splitext(name)[0] + '.out'
    outpath = outdir + '/' + outname
    try:
        f = open(outpath, 'wb')
    except FileNotFoundError:
        os.makedirs(outdir, exist_ok=True)
        f = open(outpath, 'wb')
    with f:
        f.write(result)
        f.write(b'\n')


main()
