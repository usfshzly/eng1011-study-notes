"""Shared helpers for the weekly data modules."""
import math

g = 9.8
sin = lambda d: math.sin(math.radians(d))
cos = lambda d: math.cos(math.radians(d))
tan = lambda d: math.tan(math.radians(d))
atan = lambda v: math.degrees(math.atan(v))
atan2 = lambda y, x: math.degrees(math.atan2(y, x))
sqrt = math.sqrt
pi = math.pi


def close(a, b, rel=5e-4, abs_=1e-6):
    """True when a and b agree to the sheet's printed precision."""
    return abs(a - b) <= max(abs_, rel * max(abs(a), abs(b)))


def same(a, b, rel=5e-4, abs_=1e-6, what=""):
    assert close(a, b, rel, abs_), f"{what}: {a} vs {b}"


def solve(A, b):
    """Gaussian elimination for a small dense system A x = b."""
    n = len(A)
    M = [list(map(float, A[i])) + [float(b[i])] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        assert abs(M[c][c]) > 1e-12, "singular system"
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def n(v, d=2):
    """Format a number with d decimals, using a true minus sign."""
    s = f"{v:,.{d}f}".replace(",", " ")
    return s.replace("-", "−")


def s(v, sig=4):
    """Format to `sig` significant figures (no trailing exponent for normal ranges)."""
    if v == 0:
        return "0"
    d = max(0, sig - 1 - int(math.floor(math.log10(abs(v)))))
    return n(v, d)
