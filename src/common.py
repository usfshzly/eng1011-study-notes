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


EXACT = True  # write surds, fractions and π multiples exactly (3√2, 490/3, 1024π)


def _primes(q):
    p, out = 2, set()
    while q > 1:
        while q % p == 0:
            out.add(p)
            q //= p
        p += 1
    return out


def exact(v):
    """Exact form of v as a√r·π^k / q with small q, or None if v is not one.
    Only used when v has no short decimal, so 2.25 stays 2.25 but 4.2426… becomes 3√2."""
    if v == 0 or abs(v) > 1e7:
        return None
    for k in (0, 1):  # without π first, then with π
        for r in (1, 2, 3, 5, 6, 7, 10, 13):  # square-free roots
            for q in range(1, 101):
                a = v * q / (sqrt(r) * pi ** k)
                A = round(a)
                if A == 0 or abs(a - A) > 1e-10 * max(1, abs(a)) or abs(A) > 100000:
                    continue
                if r == 1 and k == 0 and q == 1:
                    return None  # a whole number: no exact form needed
                gcd = math.gcd(A, q)
                A, q = A // gcd, q // gcd
                if r == 1 and not k and _primes(q) <= {2, 5}:
                    return None  # a decimal that ends (493.75): keep it as a decimal
                if q > (4 if k else 12 if r > 1 else 60) or len(str(abs(A))) + len(str(q)) * (q > 1) > 6:
                    return None  # an exact form longer than the decimal is no help
                num = ("−" if A < 0 else "") + (str(abs(A)) if abs(A) != 1 or (r == 1 and not k) else "")
                num += (f"√{r}" if r > 1 else "") + ("π" if k else "")
                return num + (f"/{q}" if q > 1 else "")
    return None


def n(v, d=2):
    """Format a number with d decimals, using a true minus sign.
    If rounding to d decimals would lose digits and v is a surd, fraction or π multiple, write it exactly."""
    if EXACT and abs(v - round(v, d)) > 1e-9 * max(1, abs(v)):
        e = exact(v)
        if e:
            return f"\ue000{e}\ue001"  # marked so the build can bracket it next to other symbols
    if abs(v) < 1e-9:
        v = 0.0
    if EXACT:
        for k in range(0, 7):  # a decimal that ends: print all of it, no trailing zeros (123.00 -> 123)
            if abs(v - round(v, k)) < 1e-9:
                d = k
                break
    s = f"{v:,.{d}f}".replace(",", " ")
    return s.replace("-", "−")


def dec(v, d=2):
    """Always a decimal, never an exact form (for prices, masses and other measured quantities)."""
    return f"{v:,.{d}f}".replace(",", " ").replace("-", "−")


def s(v, sig=4):
    """Format to `sig` significant figures (no trailing exponent for normal ranges)."""
    if v == 0:
        return "0"
    d = max(0, sig - 1 - int(math.floor(math.log10(abs(v)))))
    return n(v, d)
