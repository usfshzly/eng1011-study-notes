"""Small helpers for the Week 10 and 11 modules (frames and machines). Agent C."""
import math


def mom(r, F):
    """Moment (CCW +) of force F = (Fx, Fy) applied at r = (x, y) relative to the moment centre."""
    return r[0] * F[1] - r[1] * F[0]


def rel(p, o):
    return (p[0] - o[0], p[1] - o[1])


def unit(a, b):
    """Unit vector from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    return (dx / L, dy / L)


def bars(f, *segs):
    """Draw members (accent) between consecutive points of each polyline in segs."""
    for s in segs:
        for a, b in zip(s, s[1:]):
            f.line(a, b, "mem")
    return f


def pins(f, *pts):
    for p in pts:
        f.hinge(p)
    return f


def harrows(f, x0, y0, y1, w, n=6, label=None, dy=0, side="left"):
    """Horizontal distributed load pointing +x onto the vertical line x = x0 from y0 to y1 (arrow length w world units)."""
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        f.arrow((x0 - w, y), (x0, y))
    f.line((x0 - w, y0), (x0 - w, y1), "load")
    if label:
        f.text((x0 - w, (y0 + y1) / 2), label, dx=-8, dy=dy, anchor="end")
    return f
