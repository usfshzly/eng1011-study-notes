"""Agent B helpers: a small statically-determinate beam engine and an SFD/BMD figure builder.

Sign convention (W8 Pre-Workshop slides, VIDEO 8.2 - Sign conventions for beams, slide "Positive Sign Convention
for Internal Beam Actions"): V is positive when the resultant of the forces LEFT of a cut acts upward
(a positive shear pair forms an anticlockwise moment), and M is positive when the beam sags.
Beam.V and Beam.M sum the loads to the left of x, so V = dM/dx holds and an applied clockwise couple
makes M jump up by its value.
"""
from common import *
from svg import Fig

SIGN = "Sign convention (W8 slides, VIDEO 8.2): V positive when the resultant to the left of the cut acts up; M positive = sagging."

# ======================================================================= beam engine
class Beam:
    """Loads in kN and m (or N and m). pts: (x, F) with F UPWARD positive (reactions included);
    udl: (a, b, w) with w DOWNWARD positive; cpl: (x, C) applied couple, CLOCKWISE positive."""

    def __init__(self, L, pts=(), udl=(), cpl=()):
        self.L, self.pts, self.udl, self.cpl = L, list(pts), list(udl), list(cpl)

    def V(self, x, right=True):
        inc = (lambda xi: xi <= x) if right else (lambda xi: xi < x)
        v = sum(F for xi, F in self.pts if inc(xi))
        for a, b, w in self.udl:
            v -= w * max(0.0, min(x, b) - a)
        return v

    def M(self, x, right=True):
        inc = (lambda xi: xi <= x) if right else (lambda xi: xi < x)
        m = sum(F * (x - xi) for xi, F in self.pts if inc(xi))
        m += sum(C for xi, C in self.cpl if inc(xi))
        for a, b, w in self.udl:
            l = max(0.0, min(x, b) - a)
            m -= w * l * (x - a - l / 2)
        return m

    def keys(self):
        k = {0.0, float(self.L)}
        k |= {float(x) for x, _ in self.pts} | {float(x) for x, _ in self.cpl}
        for a, b, _ in self.udl:
            k |= {float(a), float(b)}
        return sorted(k)

    def zeros_V(self):
        """Points inside UDL spans where V passes through zero (M local extremum)."""
        out = []
        ks = self.keys()
        for a, b in zip(ks, ks[1:]):
            va, vb = self.V(a, True), self.V(b, False)
            if abs(va) > 1e-9 and abs(vb) > 1e-9 and va * vb < 0:
                out.append(a + va / (va - vb) * (b - a))
        return out

    def zeros_M(self):
        out = []
        ks = self.keys()
        for a, b in zip(ks, ks[1:]):
            N = 400
            g = lambda t: self.M(t, False) if t >= b - 1e-12 else self.M(t, True)
            prev = self.M(a, True)
            for i in range(1, N + 1):
                x = a + (b - a) * i / N
                m = g(x)
                if abs(m) < 1e-9:            # lands exactly on a zero: keep it only if M changes sign there
                    if i < N and abs(prev) > 1e-9 and prev * g(a + (b - a) * (i + 1) / N) < 0:
                        out.append(x)
                    prev = m
                    continue
                if abs(prev) > 1e-9 and prev * m < 0:
                    lo, hi = x - (b - a) / N, x
                    for _ in range(60):
                        mid = (lo + hi) / 2
                        if g(lo) * g(mid) <= 0:
                            hi = mid
                        else:
                            lo = mid
                    out.append((lo + hi) / 2)
                prev = m
        return [z for z in out if 1e-6 < z < self.L - 1e-6]

    def series(self, f):
        xs, vs = [], []
        ks = self.keys()
        for a, b in zip(ks, ks[1:]):
            for i in range(25):
                x = a + (b - a) * i / 24
                xs.append(x)
                vs.append(f(x, True) if i == 0 else f(x, False))
        return xs, vs

    def extreme_M(self):
        cand = [self.M(k, r) for k in self.keys() for r in (True, False)] + [self.M(z) for z in self.zeros_V()]
        return max(cand), min(cand)


def react2(L, xa, xb, pts=(), udl=(), cpl=()):
    """Vertical reactions at supports xa, xb (upward positive)."""
    # ΣM about xa (counter-clockwise positive): Rb (xb − xa) + Σ F (x − xa) − Σ w l (xc − xa) − Σ C = 0
    s = sum(F * (x - xa) for x, F in pts) - sum(w * (b - a) * ((a + b) / 2 - xa) for a, b, w in udl) - sum(C for _, C in cpl)
    Rb = -s / (xb - xa)
    Ra = -(sum(F for _, F in pts) - sum(w * (b - a) for a, b, w in udl)) - Rb
    return Ra, Rb


def cantilever(L, pts=(), udl=(), cpl=()):
    """Fixed at x = 0. Returns Beam with the wall reaction R and wall moment included."""
    R = -(sum(F for _, F in pts) - sum(w * (b - a) for a, b, w in udl))
    b0 = Beam(L, list(pts) + [(0.0, R)], udl, cpl)
    M0 = -b0.M(L, True)
    return Beam(L, list(pts) + [(0.0, R)], udl, list(cpl) + [(0.0, M0)]), R, M0


# ======================================================================= drawing
PAD, WD = 34, 340


FALLBACK = []  # labels that could only be placed touching the curve (printed by the build)


def beam_fig(L, caption, sup=(), loads=(), udl=(), cpl=(), names=(), dims=(), fixed=False, extra=None):
    """Beam drawn at exactly the x scale used by plot(): x = 0 at PAD px, x = L at WD − PAD px.
    sup: (x, 'pin'|'roller'); loads: (x, dir, label) dir 'down'|'up'|'right'; udl: (a, b, label);
    cpl: (x, cw, label); names: (x, letter); dims: list of breakpoints for the dimension chain."""
    h = 0.06 * L
    up = any(d == "up" for _, d, _ in loads)
    f = Fig(0, L, -0.29 * L if up else -0.165 * L, 0.26 * L, W=WD, pad=PAD, maxH=2000)
    assert abs(f.P((L, 0))[0] - (WD - PAD)) < 0.01 and abs(f.P((0, 0))[0] - PAD) < 0.01, "beam not on the plot scale"
    if fixed:
        f.wall((0, 0), "left", h=38)
    f.line((0, 0), (L, 0))
    sx = {x for x, _ in sup}
    for x, kind in sup:
        (f.pin if kind == "pin" else f.roller)((x, 0))
    sc = (WD - 2 * PAD) / L
    for a, b, lab in udl:
        m, half = (a + b) / 2, (_w(lab) / 2 + 6) / sc
        hits = [x for x, d, _ in loads if d == "down" and a <= x <= b and abs(x - m) < half]
        if hits:                                   # a point load arrow would cut the label: centre it on the longer free part
            xh = hits[0]
            m = (a + xh) / 2 if xh - a >= b - xh else (xh + b) / 2
        f.udl((a, 0.012 * L), (b, 0.012 * L), h, None)
        f.text((m, 0.012 * L + h), lab, dy=-12)
    for x, d, lab in loads:
        side = -1 if x > 0.6 * L else 1
        anc = "end" if side < 0 else "start"
        if d == "down":
            f.arrow((x, 0.21 * L), (x, 0.015 * L), None)
            f.text((x, 0.21 * L), lab, dx=6 * side, dy=-2, anchor=anc)
        elif d == "up":
            f.arrow((x, -0.15 * L), (x, -0.015 * L), None)
            f.text((x, -0.12 * L), lab, dx=6 * side, anchor=anc)
        else:
            f.arrow((x, 0), (x + 0.11 * L, 0), None)
            f.text((x + 0.11 * L, 0), lab, dx=0, dy=-24, anchor="end")  # above any load at x, ending at the arrowhead; the beam keeps the plot scale so there is no room to the right
    for x, cw, lab in cpl:
        busy = any(abs(px - x) < 1e-9 for px, _, _ in loads)
        if busy and x >= L:                        # a point load shares this x: label the couple off to the side
            f.moment((x, 0), None, ccw=not cw, r=14)
            f.text((x, 0), lab, dx=-18, dy=-15, anchor="end")
        else:
            f.moment((x, 0), lab, ccw=not cw, r=14, dy=-22)
    for x, lab in names:
        dx, dy, anc = (-20 if x in sx else 0), 13, "middle"
        if x == L and x not in sx:
            dx, dy, anc = 8, 0, "start"          # free right end: name just past the tip
        elif x == L:
            dx = 16
        elif x == 0 and fixed:
            dx = 10
        f.text((x, 0), lab, dx=dx, dy=dy, anchor=anc)
    if dims:
        y = (-0.26 if up else -0.15) * L
        for a, b in zip(dims, dims[1:]):
            f.dim((a, y), (b, y), f"{s(b-a,3)} m", off=0, dy=-2)
    if extra:
        extra(f)
    return f


def _w(t):
    return 7.9 * len(t) + 2


def plot(beam, which, unit, title, label_x=(), nd=1, H=150):
    """SFD (which='V') or BMD (which='M') from computed values, same x scale as beam_fig.
    The BMD is drawn on the tension side (sagging, M > 0, below the axis), as in the W8 sheet rules."""
    f = beam.V if which == "V" else beam.M
    xs, vs = beam.series(f)
    sg = -1 if which == "M" else 1
    up_ = max([0.0] + [sg * v for v in vs])
    dn_ = max([0.0] + [-sg * v for v in vs])
    top, bot = 24 + 16, H - 8 - 16
    k = (bot - top) / ((up_ + dn_) or 1)
    mid = top + up_ * k
    sc = (WD - 2 * PAD) / beam.L
    X = lambda x: PAD + x * sc
    Y = lambda v: mid - sg * v * k
    pts = [(X(xs[0]), mid)] + [(X(x), Y(v)) for x, v in zip(xs, vs)] + [(X(xs[-1]), mid)]
    o = [f'<polygon class="fill" points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}"/>',
         f'<line class="aux" x1="{X(0):.1f}" y1="{mid:.1f}" x2="{X(beam.L):.1f}" y2="{mid:.1f}"/>',
         f'<polyline class="mem" fill="none" points="{" ".join(f"{X(x):.1f},{Y(v):.1f}" for x, v in zip(xs, vs))}"/>',
         f'<text x="6" y="15" text-anchor="start">{title} ({unit})</text>']
    boxes = [(0, 0, _w(title) + 70, 18)]  # the title's text ends at y ≈ 18
    P = [(X(x), Y(v)) for x, v in zip(xs, vs)]
    curve = []
    for (a, b), (c, d) in zip(P, P[1:]):
        m = max(1, int(max(abs(c - a), abs(d - b)) / 2))
        curve += [(a + (c - a) * t / m, b + (d - b) * t / m) for t in range(m + 1)]
    curve += [(X(0) + i * 2, mid) for i in range(int((X(beam.L) - X(0)) / 2) + 1)]   # keep labels off the axis too

    def free(x0, y0, w):
        return (all(x0 + w < a or x0 > c or y0 < b or y0 - 14 > d for a, b, c, d in boxes) and 2 < x0 and x0 + w < WD - 2
                and 0 <= y0 - 14 and y0 < H - 2
                and not any(x0 - 1 < a < x0 + w + 1 and y0 - 14 < b < y0 + 2 for a, b in curve))

    def put(px, cands, txt, anchor):
        w = _w(txt)
        base = px - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
        # Move up or down before sideways, and never sideways by a full label width:
        # a label pushed that far can land beside a different part of the diagram and read as its value.
        more = cands + [c + d for c in cands[:2] for d in (-14, 14, -28, 28)]
        for sh, y in [(0, y) for y in more] + [(sh, y) for sh in (-w / 2 - 4, w / 2 + 4) for y in more]:
            x0 = base + sh
            if free(x0, y, w):
                px += sh
                boxes.append((x0, y - 14, x0 + w, y))
                o.append(f'<text x="{px:.1f}" y="{y:.1f}" text-anchor="{anchor}">{txt}</text>')
                return True
        for y in cands:                            # fall back: may touch the curve, never another label
            if all(base + w < a or base > c or y < b or y - 14 > d for a, b, c, d in boxes):
                FALLBACK.append(f"{title}: {txt}")
                boxes.append((base, y - 14, base + w, y))
                o.append(f'<text x="{px:.1f}" y="{y:.1f}" text-anchor="{anchor}">{txt}</text>')
                return True
        return False

    if max(abs(v) for v in vs) < 1e-9:
        o.append(f'<text x="{WD/2:.1f}" y="{mid-6:.1f}" text-anchor="middle">{which} = 0 everywhere</text>')
    zs = beam.zeros_M() if which == "M" else beam.zeros_V()
    for z in zs:                                   # zero crossings first: they always get a label
        o.append(f'<circle class="node" cx="{X(z):.1f}" cy="{mid:.1f}" r="2.5"/>')
        r = f(min(z + 1e-3 * beam.L, beam.L))
        ys = [mid - 5, mid + 15] if sg * r < 0 else [mid + 15, mid - 5]
        put(X(z) + 4, ys + [mid - 18, mid + 28], f"x={n(z,2)}", "start")
    marks = sorted(set(list(beam.keys()) + list(label_x) + (beam.zeros_V() if which == "M" else [])))
    last = None
    for x in marks:
        vals = [f(x, False), f(x, True)] if 0 < x < beam.L else [f(x, True) if x == 0 else f(x, False)]
        if len(vals) == 2 and abs(vals[0] - vals[1]) < 1e-6:
            vals = [vals[0]]
        for i, v in enumerate(vals):
            if abs(v) < 0.5 * 10 ** -nd:
                last = (x, v)
                continue
            if last and abs(last[1] - v) < 1e-6 and abs(f((last[0] + x) / 2) - v) < 1e-6:
                last = (x, v)
                continue                           # same value along a flat run: label once
            anchor, dx = "middle", 0
            if len(vals) == 2:
                anchor, dx = ("end", -3) if i == 0 else ("start", 3)
            if x <= 0:
                anchor, dx = "start", 2
            if x >= beam.L:
                anchor, dx = "end", -2
            yv = Y(v)
            ys = [yv - 7, yv + 17] if sg * v > 0 else [yv + 17, yv - 7]
            ys += [ys[0] - 13 if sg * v > 0 else ys[0] + 13]
            put(X(x) + dx, ys, n(v, nd), anchor)
            last = (x, v)
    return f'<svg viewBox="0 0 {WD} {H}" role="img" aria-label="{title}">' + "".join(o) + "</svg>"


def diagrams(fig, beam, caption, unit="kN", mu="kN·m", nd=1, label_x=()):
    head = fig.svg("").replace("<figcaption></figcaption></figure>", "").replace("<figure>", "<figure>")
    return (head + plot(beam, "V", unit, "Shear force V", label_x, nd) + plot(beam, "M", mu, "Bending moment M, tension side", label_x, nd)
            + f"<figcaption>{caption} {SIGN} As in the unit, the BMD is drawn on the tension side, so sagging (+) plots below the axis. Dots mark zero crossings.</figcaption></figure>")




def verify(beam, ends=()):
    """Asserts used by check(): the diagram closes (V and M return to 0 past the right end), M = 0 just inside
    every listed free or pinned end, and dM/dx = V (central difference) on a fine grid inside every segment."""
    big = max(1.0, *(abs(v) for v in beam.extreme_M()))
    assert abs(beam.V(beam.L, True)) < 1e-6 * big and abs(beam.M(beam.L, True)) < 1e-6 * big, "beam does not close"
    e = 1e-9 * beam.L
    for x in ends:
        m = beam.M(min(max(x, e), beam.L - e), True)
        assert abs(m) < 1e-6 * big, f"M = {m} at end x = {x}"
    ks = beam.keys()
    h = 1e-5 * beam.L
    for a, b in zip(ks, ks[1:]):
        for i in range(1, 20):
            x = a + (b - a) * i / 20
            dm = (beam.M(x + h) - beam.M(x - h)) / (2 * h)
            assert abs(dm - beam.V(x)) < 1e-5 * big, f"dM/dx {dm} vs V {beam.V(x)} at x = {x}"
    return True
