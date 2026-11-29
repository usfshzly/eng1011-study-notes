"""Tiny SVG builder for the study page.

World coordinates are in metres (or any unit) with y pointing UP.
Classes match the page CSS: mem (members, accent), load (forces), head (arrowheads),
aux (dashed construction), node, arc, sup (supports), spr (springs), pul (pulleys),
blk (blocks), dimc (dimension lines), fill (SFD/BMD area).
"""
import math

def _f(v):
    return f"{v:.1f}"

class Fig:
    def __init__(self, xmin, xmax, ymin, ymax, W=340, pad=34, maxH=300):
        self.x0, self.y1 = xmin, ymax
        if W >= 300:
            # Labels are a fixed size, so a height limit that shrinks the drawing crowds them together.
            # Let it grow to fill the width, up to 330 px tall. (Small multiples with W < 300 keep theirs.)
            maxH = max(maxH, 330)
        sx = (W - 2 * pad) / (xmax - xmin)
        sy = (maxH - 2 * pad) / (ymax - ymin) if ymax > ymin else sx
        self.s = min(sx, sy)
        self.W = W
        self.H = (ymax - ymin) * self.s + 2 * pad
        self.ox = pad + ((W - 2 * pad) - (xmax - xmin) * self.s) / 2
        self.oy = pad
        self.parts = []

    # -- coordinates --------------------------------------------------------
    def P(self, p):
        x, y = p
        return (self.ox + (x - self.x0) * self.s, self.oy + (self.y1 - y) * self.s)

    def add(self, s):
        self.parts.append(s)
        return self

    # -- primitives ---------------------------------------------------------
    def line(self, a, b, cls="mem"):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        return self.add(f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}"/>')

    def poly(self, pts, cls="mem", closed=False):
        tag = "polygon" if closed else "polyline"
        ps = " ".join(f"{_f(x)},{_f(y)}" for x, y in (self.P(p) for p in pts))
        return self.add(f'<{tag} class="{cls}" points="{ps}"/>')

    def dash(self, a, b):
        return self.line(a, b, "aux")

    def head_px(self, x2, y2, ux, uy, size=10):
        # ux,uy unit vector in pixel space pointing along the arrow
        bx, by = x2 - ux * size, y2 - uy * size
        nx, ny = -uy * size * 0.43, ux * size * 0.43
        return f'<polygon class="head" points="{_f(x2)},{_f(y2)} {_f(bx+nx)},{_f(by+ny)} {_f(bx-nx)},{_f(by-ny)}"/>'

    def arrow(self, a, b, label=None, dx=0, dy=0, anchor="middle", cls="load"):
        """Force arrow from a to b (head at b). label placed near the tail/middle with pixel offset."""
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        L = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        self.add(f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2-ux*4)}" y2="{_f(y2-uy*4)}"/>')
        self.add(self.head_px(x2, y2, ux, uy))
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            self.add(self._t(mx + dx, my + dy, label, anchor))
        return self

    def arrow_to(self, p, angle_deg, length, label=None, dx=0, dy=0, anchor="middle", away=False):
        """Arrow pointing AT point p, coming from direction angle (deg, CCW from +x) — i.e. tail at p + length*dir.
        away=True draws it leaving p in that direction (a pull)."""
        d = (math.cos(math.radians(angle_deg)) * length, math.sin(math.radians(angle_deg)) * length)
        q = (p[0] + d[0], p[1] + d[1])
        return self.arrow(p, q, label, dx, dy, anchor) if away else self.arrow(q, p, label, dx, dy, anchor)

    def _t(self, x, y, s, anchor="middle", cls=None):
        c = f' class="{cls}"' if cls else ""
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        return f'<text{c} x="{_f(x)}" y="{_f(y)}" text-anchor="{anchor}">{s}</text>'

    def text(self, p, s, dx=0, dy=0, anchor="middle", cls=None):
        x, y = self.P(p)
        return self.add(self._t(x + dx, y + dy + 4, s, anchor, cls))

    def node(self, p, r=4, label=None, dx=10, dy=-8, anchor="middle"):
        x, y = self.P(p)
        self.add(f'<circle class="node" cx="{_f(x)}" cy="{_f(y)}" r="{r}"/>')
        if label:
            self.add(self._t(x + dx, y + dy + 4, label, anchor))
        return self

    def hinge(self, p):
        x, y = self.P(p)
        return self.add(f'<circle class="hinge" cx="{_f(x)}" cy="{_f(y)}" r="4"/>')

    # -- supports -----------------------------------------------------------
    def _hatch(self, x1, y1, x2, y2, side):
        """Ground line from (x1,y1) to (x2,y2) in px with short hatch marks on `side` (1 or -1 normal)."""
        out = [f'<line class="sup" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}"/>']
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = -uy * side, ux * side
        n = max(3, int(L / 7))
        for i in range(n + 1):
            px, py = x1 + ux * L * i / n, y1 + uy * L * i / n
            out.append(f'<line class="sup thin" x1="{_f(px)}" y1="{_f(py)}" x2="{_f(px+nx*6-ux*5)}" y2="{_f(py+ny*6-uy*5)}"/>')
        return "".join(out)

    def pin(self, p, down=True):
        x, y = self.P(p)
        s = 1 if down else -1
        self.add(f'<polygon class="sup" points="{_f(x)},{_f(y)} {_f(x-9)},{_f(y+15*s)} {_f(x+9)},{_f(y+15*s)}"/>')
        self.add(self._hatch(x - 13, y + 15 * s, x + 13, y + 15 * s, s))
        return self.hinge(p)

    def roller(self, p, down=True):
        x, y = self.P(p)
        s = 1 if down else -1
        self.add(f'<polygon class="sup" points="{_f(x)},{_f(y)} {_f(x-9)},{_f(y+11*s)} {_f(x+9)},{_f(y+11*s)}"/>')
        for cx in (x - 5, x + 5):
            self.add(f'<circle class="sup" cx="{_f(cx)}" cy="{_f(y+14*s)}" r="3"/>')
        self.add(self._hatch(x - 13, y + 17 * s, x + 13, y + 17 * s, s))
        return self.hinge(p)

    def wall(self, p, side="left", h=34):
        """Fixed wall at p. side='left' means the wall is to the left of p."""
        x, y = self.P(p)
        if side in ("left", "right"):
            sg = -1 if side == "left" else 1
            self.add(self._hatch(x, y - h / 2, x, y + h / 2, -sg))
        else:
            sg = -1 if side == "top" else 1
            self.add(self._hatch(x - h / 2, y, x + h / 2, y, sg if side == "bottom" else -1))
        return self

    def ceiling(self, a, b):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        return self.add(self._hatch(x1, y1, x2, y2, -1))

    def ground(self, a, b):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        return self.add(self._hatch(x1, y1, x2, y2, 1))

    # -- springs, pulleys, blocks -------------------------------------------
    def spring(self, a, b, coils=6, amp=6, lead=0.18):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = -uy, ux
        pts = [(x1, y1), (x1 + ux * L * lead, y1 + uy * L * lead)]
        n = coils * 2
        for i in range(1, n + 1):
            t = lead + (1 - 2 * lead) * (i - 0.5) / n
            sgn = 1 if i % 2 else -1
            pts.append((x1 + ux * L * t + nx * amp * sgn, y1 + uy * L * t + ny * amp * sgn))
        pts += [(x1 + ux * L * (1 - lead), y1 + uy * L * (1 - lead)), (x2, y2)]
        ps = " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        return self.add(f'<polyline class="spr" points="{ps}"/>')

    def pulley(self, c, r_world, label=None, dx=0, dy=0):
        x, y = self.P(c)
        r = r_world * self.s
        self.add(f'<circle class="pul" cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}"/>')
        self.add(f'<circle class="node" cx="{_f(x)}" cy="{_f(y)}" r="2.5"/>')
        if label:
            self.add(self._t(x + dx, y + dy + 4, label))
        return self

    def block(self, c, w, h, label=None):
        x, y = self.P(c)
        W, H = w * self.s, h * self.s
        if label:
            W = max(W, 7.9 * len(label) + 10)   # never narrower than its label (monospace, ~7.9 px a character)
        self.add(f'<rect class="blk" x="{_f(x-W/2)}" y="{_f(y-H/2)}" width="{_f(W)}" height="{_f(H)}"/>')
        if label:
            self.add(self._t(x, y + 4, label))
        return self

    def circle(self, c, r_world, cls="blk"):
        x, y = self.P(c)
        return self.add(f'<circle class="{cls}" cx="{_f(x)}" cy="{_f(y)}" r="{_f(r_world*self.s)}"/>')

    def rect(self, a, b, cls="blk"):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        return self.add(f'<rect class="{cls}" x="{_f(min(x1,x2))}" y="{_f(min(y1,y2))}" width="{_f(abs(x2-x1))}" height="{_f(abs(y2-y1))}"/>')

    # -- annotation ---------------------------------------------------------
    def dim(self, a, b, label, off=14, dx=0, dy=0):
        """Dimension line between a and b, offset `off` px to the left of a→b."""
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = uy, -ux  # left normal in screen space (y down)
        ax, ay, bx, by = x1 + nx * off, y1 + ny * off, x2 + nx * off, y2 + ny * off
        o = [f'<line class="dimc" x1="{_f(ax)}" y1="{_f(ay)}" x2="{_f(bx)}" y2="{_f(by)}"/>']
        for (px, py), (qx, qy) in (((x1, y1), (ax, ay)), ((x2, y2), (bx, by))):
            o.append(f'<line class="dimc" x1="{_f(px+nx*3)}" y1="{_f(py+ny*3)}" x2="{_f(qx+nx*4)}" y2="{_f(qy+ny*4)}"/>')
        o.append(self.head_px(ax, ay, -ux, -uy, 6).replace('class="head"', 'class="dimh"'))
        o.append(self.head_px(bx, by, ux, uy, 6).replace('class="head"', 'class="dimh"'))
        # Keep the whole label off its own line: it needs half its size, measured along the line's normal, plus 3 px.
        d = 9 + dx * nx + dy * ny
        need = abs(nx) * 3.95 * len(label) + abs(ny) * 6 + 3
        push = math.copysign(max(need - abs(d), 0), d)
        o.append(self._t((ax + bx) / 2 + nx * (9 + push) + dx, (ay + by) / 2 + ny * (9 + push) + 4 + dy, label))
        self.parts.append("".join(o))
        return self

    def angle(self, c, a0, a1, r=26, label=None, lr=None, dx=0, dy=0):
        """Arc at c from angle a0 to a1 (deg CCW from +x, world), radius r px."""
        x, y = self.P(c)
        pts = []
        n = 18
        for i in range(n + 1):
            t = math.radians(a0 + (a1 - a0) * i / n)
            pts.append((x + r * math.cos(t), y - r * math.sin(t)))
        self.add('<polyline class="arc" points="' + " ".join(f"{_f(px)},{_f(py)}" for px, py in pts) + '"/>')
        if label:
            t = math.radians((a0 + a1) / 2)
            R = lr or r + 12
            self.add(self._t(x + R * math.cos(t) + dx, y - R * math.sin(t) + 4 + dy, label))
        return self

    def moment(self, c, label=None, ccw=True, r=16, dx=0, dy=-24):
        x, y = self.P(c)
        a0, a1 = (-60, 200) if ccw else (240, -20)
        pts = []
        for i in range(19):
            t = math.radians(a0 + (a1 - a0) * i / 18)
            pts.append((x + r * math.cos(t), y - r * math.sin(t)))
        self.add('<polyline class="load" fill="none" points="' + " ".join(f"{_f(px)},{_f(py)}" for px, py in pts) + '"/>')
        (px, py), (qx, qy) = pts[-2], pts[-1]
        L = math.hypot(qx - px, qy - py)
        self.add(self.head_px(qx, qy, (qx - px) / L, (qy - py) / L, 9))
        if label:
            self.add(self._t(x + dx, y + dy, label))
        return self

    def udl(self, a, b, h, label=None, n=None, h2=None, dy=-6):
        """Distributed load acting DOWN on the line a→b (horizontal), arrows of world height h (h2 for trapezoid/triangle)."""
        h2 = h if h2 is None else h2
        span = b[0] - a[0]
        n = n or max(3, int(abs(span * self.s) / 22))
        top = []
        for i in range(n + 1):
            t = i / n
            x = a[0] + span * t
            hh = h + (h2 - h) * t
            yb = a[1] + (b[1] - a[1]) * t
            top.append((x, yb + hh))
            if hh > 1e-9:
                self.arrow((x, yb + hh), (x, yb))
        self.poly(top, "load")
        if label:
            m = top[len(top) // 2]
            self.text((m[0], max(p[1] for p in top)), label, dy=dy - 6)
        return self

    def slope(self, p, run, rise, lr, lh, size=22, dx=0, dy=0):
        """Small slope triangle at world point p (px offset dx,dy): `run` across and `rise` up (signs give direction)."""
        x, y = self.P(p)
        x += dx; y += dy
        L = max(abs(run), abs(rise))
        a = (x, y); b = (x + run / L * size, y); c = (x + run / L * size, y - rise / L * size)
        self.add(f'<polygon class="arc" points="{_f(a[0])},{_f(a[1])} {_f(b[0])},{_f(b[1])} {_f(c[0])},{_f(c[1])}"/>')
        self.add(self._t((a[0] + b[0]) / 2, b[1] + (14 if rise > 0 else -5), lr))
        self.add(self._t(b[0] + (8 if run > 0 else -8), (b[1] + c[1]) / 2 + 4, lh, "start" if run > 0 else "end"))
        return self

    def raw(self, s):
        return self.add(s)

    def svg(self, caption, aria=None):
        aria = aria or caption
        body = "".join(self.parts)
        cls = ' class="wide"' if self.W >= 440 else ""   # big canvases get the wider column so their text isn't shrunk
        return (f'<figure{cls}><svg viewBox="0 0 {self.W} {_f(self.H)}" role="img" aria-label="{aria}">'
                f"{body}</svg><figcaption>{caption}</figcaption></figure>")


def diagram_pair(beam_fig_html, xs, V, M, L, caption, vlabels=None, mlabels=None, W=340, vu="kN", mu="kN·m"):
    """Shear force and bending moment diagrams aligned under a beam drawn with the same x scale.

    xs: list of x stations (m); V, M: values at those stations (jumps given as repeated x).
    Returns an HTML string with two SVGs.
    """
    def plot(vals, unit, labels, name):
        vmax = max(abs(v) for v in vals) or 1
        pad = 34
        s = (W - 2 * pad) / L
        H = 150
        mid = H / 2 + 5                       # leaves room above the peak for its label, clear of the title
        k = (H / 2 - 30) / vmax
        X = lambda x: pad + x * s
        Y = lambda v: mid - v * k
        pts = [(X(xs[0]), mid)] + [(X(x), Y(v)) for x, v in zip(xs, vals)] + [(X(xs[-1]), mid)]
        o = [f'<polygon class="fill" points="{" ".join(f"{_f(a)},{_f(b)}" for a, b in pts)}"/>',
             f'<line class="aux" x1="{_f(X(0))}" y1="{_f(mid)}" x2="{_f(X(L))}" y2="{_f(mid)}"/>',
             f'<polyline class="mem" fill="none" points="{" ".join(f"{_f(X(x))},{_f(Y(v))}" for x, v in zip(xs, vals))}"/>',
             f'<text x="6" y="16" text-anchor="start">{name} ({unit})</text>']
        for (x, v, txt, dx, dy) in (labels or []):
            o.append(f'<text x="{_f(X(x)+dx)}" y="{_f(Y(v)+dy)}" text-anchor="middle">{txt}</text>')
        return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{name}">' + "".join(o) + "</svg>"
    return (beam_fig_html.replace("</figure>", "")
            .replace("<figcaption>", "<figcaption hidden>") +
            plot(V, vu, vlabels, "Shear force V") + plot(M, mu, mlabels, "Bending moment M") +
            f"<figcaption>{caption}</figcaption></figure>")
