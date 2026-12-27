"""Small SVG charts, written by hand as text. No plotting library is needed.

Every chart has a title and a description, so a screen reader can read it.
"""
import math
from html import escape

INK, SOFT = "#1c1c1c", "#555555"
FONT = "Inter, Arial, sans-serif"


def text(x, y, s, size=14, weight=400, anchor="start", fill=INK):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}">{escape(str(s))}</text>')


def page(w, h, title, about, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" font-family="{FONT}">'
            f'<title>{escape(title)}</title><desc>{escape(about)}</desc>'
            f'<rect width="{w}" height="{h}" fill="#fff"/>{text(24, 38, title, 22, 700)}{body}</svg>\n')


def slice_(cx, cy, r1, r2, a, b, fill):
    """One piece of a ring (or of a pie when r2 is 0). Angles in radians, clockwise from the top."""
    at = lambda r, t: f"{cx + r * math.sin(t):.2f} {cy - r * math.cos(t):.2f}"
    big = int(b - a > math.pi)
    inner = f"L{at(r2, b)}A{r2} {r2} 0 {big} 0 {at(r2, a)}" if r2 else f"L{cx} {cy}"
    return f'<path d="M{at(r1, a)}A{r1} {r1} 0 {big} 1 {at(r1, b)}{inner}Z" fill="{fill}" stroke="#fff" stroke-width="3"/>'


def round_chart(parts, cx, cy, r1, r2, colours, names=True):
    total, a, out = sum(v for _, v in parts), 0, ""
    for (name, v), c in zip(parts, colours):
        b = a + 2 * math.pi * v / total
        m = (a + b) / 2
        out += slice_(cx, cy, r1, r2, a, b, c)
        r = (r1 + r2) / 2 if r2 else r1 * .6
        out += text(cx + r * math.sin(m), cy - r * math.cos(m) + 5, f"{v:.1f}" if r2 else f"{v:.0f}", 13, 700, "middle")
        if names:
            x = cx + (r1 + 14) * math.sin(m)
            side = "middle" if abs(math.sin(m)) < .12 else "start" if math.sin(m) > 0 else "end"
            out += text(x, cy - (r1 + 14) * math.cos(m) + 5, name, 13, anchor=side)
        a = b
    return out


def donut(r):
    s = r["share"]
    order = ["Digital safety"] + sorted((a for a in s if a != "Digital safety"), key=lambda a: -s[a])
    colours = ["#8fb8ee", "#a9dcbb", "#fbdc9b", "#cbbdf2", "#a8dcd6", "#f9cbab", "#bcd5f6", "#f7c6d7", "#cfe5b0", "#e2cdb6", "#c4cbd9", "#b9e3c8", "#fae3b3"]
    body = round_chart([(a, s[a]) for a in order], 400, 300, 190, 110, colours)
    body += text(400, 312, f"{r['digital']:.1f}", 48, 700, "middle") + text(400, 338, "in 100", 15, anchor="middle", fill=SOFT)
    body += text(24, 556, f"Digital safety: 95% range {r['digital_low']:.0f} to {r['digital_high']:.0f}. A share of measured gaps, not a ranking of importance.", 13, fill=SOFT)
    return page(800, 580, "13 things a child needs", "Donut chart. " + ", ".join(f"{a} {s[a]:.1f}" for a in order), body)


def who(r):
    parts = [("Someone the child knew", r["someone_known"]), ("Not identified", r["not_identified"]), ("A stranger", r["stranger"])]
    body = round_chart(parts, 300, 210, 130, 0, ["#a9dcbb", "#cdd2dc", "#f6b98f"])
    return page(640, 380, "Who does it, out of 100 cases", "Pie chart. " + ", ".join(f"{n} {v:.0f}" for n, v in parts), body)


def bars(items, title, note, unit=""):
    """Simple bars. items: [(name, value, low, high)], low and high may be None."""
    body, top = "", max(v if h is None else h for _, v, _, h in items)
    for i, (name, v, low, high) in enumerate(items):
        y = 70 + i * 34
        k = 340 / top
        body += text(24, y + 16, name, 14) + f'<rect x="250" y="{y}" width="{v * k:.1f}" height="22" rx="2" fill="#9cc3f0"/>'
        end = v * k
        if low is not None:
            body += f'<path d="M{250 + low * k:.1f} {y + 11}H{250 + high * k:.1f}" stroke="{INK}" stroke-width="1.5"/>'
            end = high * k
        body += text(250 + end + 10, y + 16, f"{v:.0f}{unit}", 14, 700)
    h = 70 + len(items) * 34 + 40
    return page(680, h, title, "Bar chart. " + ", ".join(f"{n} {v:.0f}" for n, v, _, _ in items), body + text(24, h - 16, note, 12.5, fill=SOFT))


def everything(r):
    label = lambda k: k.replace("_", " ").capitalize()
    why = sorted(r["reasons"].items(), key=lambda t: -t[1]["mean"])
    joined = sorted(r["apps"]["joined"].items(), key=lambda t: -t[1])
    return {"donut.svg": donut(r["needs"]),
            "who.svg": who(r["who"]),
            "reasons.svg": bars([(label(k), v["mean"], v["low"], v["high"]) for k, v in why], "Why children stay trapped, out of 100 cases", "Thin line: 95% range. Reasons overlap, so do not add them."),
            "apps.svg": bars([(a, v, None, None) for a, v in joined], "Risk by app, joined score out of 100", "A guide, not a probability. Telegram is missing: no police number was found.")}
