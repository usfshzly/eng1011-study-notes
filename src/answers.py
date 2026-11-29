"""Pull the numbers out of a question's answer string so the page can check what the reader types.

parts("T_BC = 2992.5 N,   T_AB = 3778.6 N") -> [["T_BC", 2992.5, "N"], ["T_AB", 3778.6, "N"]]
Questions whose answer has no clean numbers (sketches, words, formulas) get no answer boxes.
"""
import re

SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
EXACT = r"\d+ \+ \d*√\d+(?:/\d+)?|[−-]?(?:\d*√\d+|\d*π)(?:/\d+)?|[−-]?\d+/\d+(?![\d.])"  # 3√2, 225π/4, 490/3
NUM = EXACT + r"|[−-]?\d+(?:[    ]\d{3})*(?:\.\d+)?(?:×10[⁻⁰-⁹]+)?"
UNIT = r"(?:kN·m|N·m|kN/m|N/m|MPa|GPa|mm⁴|mm²|mm|kN|kg|N|m|μN|°|%)?"
SKIP = re.compile(r"√\(|\(√|tan⁻¹|\[|\ba/b\b|M = \d+, \d")  # symbolic answers or lists
# Answers that parse but are really words, prices or lists: no boxes for these.
NONE = {(4, "Practice Q1"), (4, "Practice Extra Q1"), (4, "Practice Extra Q7"), (5, "Practice Q4"), (8, "Practice Q4b")}


def val(s):
    if " + " in s:  # 2400 + 600√3
        return sum(val(t) for t in s.split(" + "))
    m = re.fullmatch(r"([−-]?)(\d*)(?:√(\d+))?(π?)(?:/(\d+))?", s.strip())
    if m and (m[3] or m[4] or m[5]):
        v = float(m[2] or 1) * (float(m[3]) ** 0.5 if m[3] else 1) * (3.141592653589793 if m[4] else 1) / float(m[5] or 1)
        return -v if m[1] else v
    s = re.sub(r"\s", "", s.replace("−", "-"))
    if "×10" in s:
        a, e = s.split("×10")
        return float(f"{float(a) * 10 ** int(e.translate(SUP)):.6g}")
    return float(s)


def parts(ans):
    if SKIP.search(ans):
        return []
    # (2725/24)×10⁶ -> one plain number
    ans = re.sub(r"\(([^()]+)\)×10([⁻⁰-⁹]+)", lambda m: repr(val(m[1]) * 10 ** int(m[2].translate(SUP))), ans)
    out = []
    for seg in re.split(r"[,;]|\s{2,}|\(|\)", ans):
        m = re.match(rf"\s*(.*?)\s*(?:=|≈)?\s*({NUM})\s*({UNIT})", seg)
        if not m:
            continue
        label = m.group(1).split(":")[-1].replace("|", "").strip(" =≈.")
        label = re.sub(r"^(inflexion at|V on ABC from)\s*", "", label) or label
        if " " in label and "=" not in label:  # "EF compression" -> "EF", "axial N_AC" -> "N_AC"
            sym = [t for t in label.split() if re.search(r"[A-Z_]", t)]
            if len(sym) == 1:
                label = sym[0]
        if not label or len(label) > 24 or label.endswith("from"):
            continue
        out.append([label, val(m.group(2)), m.group(3)])
    # A bare number takes the unit written after a later one ("M_B = 54.4, ... M_E = 0 kN·m").
    for i, p in enumerate(out):
        if not p[2] and p[1] != 0 and p[0].startswith("M_"):
            p[2] = next((q[2] for q in out[i + 1:] if q[2]), "")
    # Repeated labels get numbered so each box is distinct.
    seen = {}
    for p in out:
        seen[p[0]] = seen.get(p[0], 0) + 1
    count = {}
    for p in out:
        if seen[p[0]] > 1:
            count[p[0]] = count.get(p[0], 0) + 1
            p[0] = f"{p[0]} ({count[p[0]]})"
    return out
