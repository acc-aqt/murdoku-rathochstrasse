"""Comic-style drawings: one per furniture piece, and a face per character.

Every furniture drawing gets the box it fills as (x, y, w, h) and returns SVG.
"""

from math import cos, radians, sin

INK = "#1b1b1b"
STROKE = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'
THIN = f'stroke="{INK}" stroke-width="1.2" stroke-linecap="round" fill="none"'

WOOD = "#d9a86c"
DARK_WOOD = "#a9744a"
MID_WOOD = "#c58f5a"


def _rect(x, y, w, h, fill, rx=4):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {STROKE}/>'


def _circle(cx, cy, r, fill):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" {STROKE}/>'


def _ellipse(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" {STROKE}/>'


def _dot(cx, cy, r=1.6, fill=INK):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"/>'


def _stroke(path):
    return f'<path d="{path}" {THIN}/>'


def _shine(x, y, w):
    """The white streak comics put on anything smooth."""
    return (
        f'<path d="M{x + 5:.1f} {y + 6:.1f} l{w * 0.3:.1f} 0" stroke="#fff" '
        'stroke-width="2.2" stroke-linecap="round" opacity="0.75"/>'
    )


def wardrobe(x, y, w, h, **_):
    cx = x + w / 2
    return (
        _rect(x, y, w, h, DARK_WOOD)
        + _stroke(f"M{cx:.1f} {y + 3:.1f} V{y + h - 3:.1f}")
        + _dot(cx - 4, y + h / 2)
        + _dot(cx + 4, y + h / 2)
        + _shine(x, y, w)
    )


def _brick(x, y, w, h, fill):
    studs = "".join(_dot(x + 4 + i * 6, y + h / 2, 1.5, "#00000055") for i in range(int(w // 6)))
    return _rect(x, y, w, h, fill, rx=2) + studs


def lego(x, y, w, h, **_):
    return (
        _rect(x, y, w, h, WOOD)
        + _brick(x + 6, y + 7, 20, 10, "#e03c31")
        + _brick(x + w - 26, y + 15, 19, 10, "#2a6fdb")
        + _brick(x + 9, y + 22, 14, 9, "#f6c915")
        + _brick(x + w - 20, y + 4, 13, 8, "#3aa655")
    )


def desk(x, y, w, h, **_):
    return (
        _rect(x, y, w, h, WOOD)
        + f'<rect x="{x + 9:.1f}" y="{y + 8:.1f}" width="17" height="21" fill="#fff" {STROKE} '
        f'transform="rotate(-10 {x + 17:.1f} {y + 18:.1f})"/>'
        + _stroke(f"M{x + w - 14:.1f} {y + 9:.1f} l5 16")
    )


def chest_of_drawers(x, y, w, h, **_):
    lines = "".join(
        _stroke(f"M{x + 3:.1f} {y + h * f:.1f} H{x + w - 3:.1f}") + _dot(x + w / 2, y + h * f - h / 6)
        for f in (1 / 3, 2 / 3)
    )
    return _rect(x, y, w, h, MID_WOOD) + lines + _dot(x + w / 2, y + h * 5 / 6) + _shine(x, y, w)


def bed(x, y, w, h, joins, **_):
    blanket = "#7fa8d9"
    if "W" in joins:
        pillow = _rect(x + w - 24, y + 7, 17, h - 14, "#ffffff", rx=6)
        cover = _rect(x, y, w - 30, h, blanket, rx=2)
        fold = _stroke(f"M{x + w - 30:.1f} {y + 3:.1f} V{y + h - 3:.1f}")
        return _rect(x, y, w, h, "#f4f1e6") + cover + fold + pillow
    return _rect(x, y, w, h, blanket) + _stroke(
        f"M{x + 8:.1f} {y + h * 0.3:.1f} q8 6 16 0 M{x + 14:.1f} {y + h * 0.7:.1f} q8 6 16 0"
    )


def toilet(x, y, w, h, **_):
    cx = x + w / 2
    return (
        _rect(cx - 15, y + 2, 30, 11, "#ffffff", rx=3)
        + _ellipse(cx, y + h * 0.62, 13, 15, "#ffffff")
        + _ellipse(cx, y + h * 0.64, 7.5, 9.5, "#bfe3f2")
    )


def bath(x, y, w, h, **_):
    return (
        _rect(x, y, w, h, "#ffffff", rx=9)
        + _rect(x + 6, y + 6, w - 12, h - 12, "#9fd3ea", rx=7)
        + _stroke(f"M{x + 13:.1f} {y + h * 0.45:.1f} q5 -4 10 0 t10 0")
        + _dot(x + w / 2, y + h - 9, 2.4, "#777")
    )


def shower(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    drops = "".join(_dot(cx + dx, cy + dy, 1.6, "#4aa3d8") for dx, dy in ((-9, 2), (0, 9), (9, 2), (-5, 13), (6, 14)))
    return (
        _rect(x, y, w, h, "#e3f1f6", rx=3)
        + _circle(cx, cy - 6, 9, "#c9ced3")
        + _circle(cx, cy - 6, 3, "#8e969d")
        + drops
        + _dot(cx, y + h - 6, 2.4, "#777")
    )


def coat_rack(x, y, w, h, **_):
    hooks = "".join(
        _stroke(f"M{x + offset:.1f} {y + 13:.1f} v7") + _rect(x + offset - 5, y + 19, 10, h - 26, fill, rx=4)
        for offset, fill in ((w * 0.25, "#2a6fdb"), (w * 0.5, "#e03c31"), (w * 0.75, "#3aa655"))
    )
    return _rect(x, y + 4, w, 9, DARK_WOOD, rx=3) + hooks


def glass_cabinet(x, y, w, h, **_):
    glints = "".join(_stroke(f"M{x + w * f - 4:.1f} {y + h * 0.7:.1f} l8 -{h * 0.4:.1f}") for f in (0.3, 0.7))
    return (
        _rect(x, y, w, h, "#f4f1e6")
        + _rect(x + 4, y + 4, w - 8, h - 8, "#cfe8ef", rx=2)
        + _stroke(f"M{x + w / 2:.1f} {y + 4:.1f} V{y + h - 4:.1f}")
        + glints
    )


def kitchen_counter(x, y, w, h, cell, **_):
    top = _rect(x, y, w, h, "#aeb4bb", rx=2)
    variant = cell[1] % 3
    cx, cy = x + w / 2, y + h / 2
    if variant == 1:
        rings = "".join(_circle(cx + dx, cy + dy, 6, "#3a3a3a") for dx in (-10, 10) for dy in (-10, 10))
        return top + _rect(cx - 21, cy - 21, 42, 42, "#555b63", rx=4) + rings
    if variant == 2:
        return (
            top
            + _rect(cx - 17, cy - 12, 34, 28, "#dfe6ea", rx=6)
            + _dot(cx, cy + 2, 2.2, "#555")
            + _stroke(f"M{cx:.1f} {cy - 20:.1f} v10")
        )
    fruit = "".join(
        _circle(cx + dx, cy + dy, 5, fill)
        for dx, dy, fill in ((-5, -3, "#e03c31"), (5, -2, "#f6c915"), (0, 6, "#f28c28"))
    )
    return top + _circle(cx, cy, 16, "#f4f1e6") + fruit


def sideboard(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    leaves = "".join(
        f'<ellipse cx="{cx:.1f}" cy="{cy - 8:.1f}" rx="5" ry="11" fill="#4caf50" {STROKE} '
        f'transform="rotate({angle} {cx:.1f} {cy:.1f})"/>'
        for angle in (0, 72, 144, 216, 288)
    )
    return _rect(x, y, w, h, MID_WOOD) + leaves + _circle(cx, cy, 5, "#c0633a")


def _chair(x, y, w, h, toward, seat, back):
    """A seat whose back is on the side away from the table it is pulled up to."""
    backs = {
        "E": _rect(x + 2, y + 6, 8, h - 12, back, rx=4),
        "W": _rect(x + w - 10, y + 6, 8, h - 12, back, rx=4),
        "S": _rect(x + 6, y + 2, w - 12, 8, back, rx=4),
        "N": _rect(x + 6, y + h - 10, w - 12, 8, back, rx=4),
    }
    return _rect(x + 5, y + 5, w - 10, h - 10, seat, rx=9) + backs.get(toward, "")


def dining_chair(x, y, w, h, toward, **_):
    return _chair(x, y, w, h, toward, seat="#8e3f7c", back="#5f2552")


def garden_chair(x, y, w, h, toward, **_):
    return _chair(x, y, w, h, toward, seat="#6fae8f", back="#3f7a5e")


def garden_table(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    slats = _stroke(" ".join(f"M{x + 4:.1f} {y + offset:.1f} H{x + w - 4:.1f}" for offset in (13, 22, 31)))
    return _rect(x, y, w, h, "#b9c2c9", rx=3) + slats + _circle(cx, cy, 6, "#e03c31") + _dot(cx, cy, 1.8, "#fff")


def plant(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    leaves = "".join(
        f'<ellipse cx="{cx + 11 * cos(radians(angle)):.1f}" cy="{cy + 11 * sin(radians(angle)):.1f}" '
        f'rx="9" ry="5" fill="{fill}" {STROKE} transform="rotate({angle} '
        f'{cx + 11 * cos(radians(angle)):.1f} {cy + 11 * sin(radians(angle)):.1f})"/>'
        for angle, fill in zip(range(0, 360, 60), ("#4caf50", "#3d9447") * 3)
    )
    return _circle(cx, cy, 20, "#c0633a") + _circle(cx, cy, 15, "#6b4a32") + leaves + _circle(cx, cy, 4, "#8bd17c")


def sun_lounger(x, y, w, h, **_):
    stripes = "".join(_rect(x + 4, y + offset, w - 8, 6, "#fff", rx=2) for offset in (16, 28))
    return _rect(x + 4, y, w - 8, h, "#f2b632", rx=6) + stripes + _rect(x + 8, y + 3, w - 16, 9, "#fff7df", rx=4)


def parasol(x, y, w, h, **_):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2
    ribs = " ".join(
        f"M{cx:.1f} {cy:.1f} L{cx + r * cos(radians(angle)):.1f} {cy + r * sin(radians(angle)):.1f}"
        for angle in range(0, 360, 45)
    )
    return _circle(cx, cy, r, "#e8554d") + _circle(cx, cy, r * 0.55, "#fff7df") + _stroke(ribs) + _dot(cx, cy, 2.4)


def drinks_cooler(x, y, w, h, **_):
    lid = _rect(x + 3, y + 6, w - 6, h - 12, "#3f8fd6", rx=5) + _rect(x + 7, y + 10, w - 14, h - 20, "#e9f4ff", rx=3)
    handle = _stroke(f"M{x + w / 2 - 8:.1f} {y + h / 2:.1f} H{x + w / 2 + 8:.1f}")
    return lid + handle


def grill(x, y, w, h, **_):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2 - 1
    grate = _stroke(" ".join(f"M{cx + offset:.1f} {cy - r + 6:.1f} V{cy + r - 6:.1f}" for offset in (-10, -3.5, 3.5, 10)))
    sausages = "".join(_rect(cx + offset, cy - 4, 14, 6, "#b5542f", rx=3) for offset in (-15, 1))
    return _circle(cx, cy, r, "#3a3a3a") + _circle(cx, cy, r - 4, "#6d6d6d") + grate + sausages


def dining_table(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    return (
        _rect(x - 3, y, w + 6, h, "#f7f3e8", rx=3)
        + _circle(cx, cy, 9, "#f2c94c")
        + _dot(cx, cy, 2, "#b8860b")
        + _circle(x + 7, cy, 4.5, "#ffffff")
        + _circle(x + w - 7, cy, 4.5, "#ffffff")
    )


def fireplace(x, y, w, h, **_):
    cx = x + w / 2
    base = y + h - 8
    flame = (
        f'<path d="M{cx - 12:.1f} {base:.1f} q-4 -14 6 -22 q-1 9 6 10 q-2 -10 5 -15 q9 12 5 27 z" '
        f'fill="#f28c28" {STROKE}/>'
        f'<path d="M{cx - 5:.1f} {base:.1f} q-2 -8 4 -12 q6 6 3 12 z" fill="#ffe066"/>'
    )
    return _rect(x, y, w, h, "#5a5f66") + _rect(x + 6, y + 6, w - 12, h - 12, "#1f1f1f", rx=3) + flame


def standing_desk(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    return (
        _rect(x, y, w, h, WOOD)
        + _rect(cx - 13, cy - 10, 26, 17, "#d5d9de", rx=2)
        + _rect(cx - 10, cy - 8, 20, 11, "#6fb7e9", rx=1)
        + _stroke(f"M{cx - 9:.1f} {cy + 13:.1f} h18")
    )


def tv(x, y, w, h, **_):
    return (
        _rect(x, y, w * 0.6, h, "#f4f1e6", rx=3)
        + _rect(x + w * 0.22, y + 3, 9, h - 6, "#1f1f1f", rx=3)
        + f'<path d="M{x + w * 0.22 + 3:.1f} {y + 8:.1f} v12" stroke="#7fd0ff" stroke-width="2" stroke-linecap="round"/>'
        + _stroke(f"M{x + w * 0.72:.1f} {y + h * 0.3:.1f} q5 {h * 0.2:.1f} 0 {h * 0.4:.1f}")
        + _stroke(f"M{x + w * 0.84:.1f} {y + h * 0.2:.1f} q8 {h * 0.3:.1f} 0 {h * 0.6:.1f}")
    )


def coffee_table(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    r = min(w, h) / 2 - 2
    return (
        _circle(cx, cy, r, "#cfe8ef")
        + f'<path d="M{cx - r * 0.55:.1f} {cy - r * 0.2:.1f} a{r * 0.6:.1f} {r * 0.6:.1f} 0 0 1 {r * 0.5:.1f} -{r * 0.45:.1f}" '
        'stroke="#fff" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
        + _circle(cx + 5, cy + 6, 4.5, "#ffffff")
    )


def sofa(x, y, w, h, joins, **_):
    seat = _rect(x, y, w, h, "#9aa7b5", rx=6)
    back = _rect(x + w - 13, y, 13, h, "#74808e", rx=5)
    arm = ""
    if "N" not in joins:
        arm += _rect(x, y, w - 9, 9, "#74808e", rx=4)
    if "S" not in joins:
        arm += _rect(x, y + h - 9, w - 9, 9, "#74808e", rx=4)
    cushion = _stroke(f"M{x + 6:.1f} {y + h / 2:.1f} H{x + w - 15:.1f}") if joins else ""
    return seat + back + arm + cushion


def bookshelf(x, y, w, h, **_):
    colours = ("#e03c31", "#2a6fdb", "#f6c915", "#3aa655", "#8e3f7c", "#f28c28", "#2a6fdb", "#e03c31")
    step = (h - 8) / len(colours)
    books = "".join(
        _rect(x + 5 + (index % 3) * 2, y + 4 + index * step, w - 14 - (index % 3) * 3, step, colour, rx=1)
        for index, colour in enumerate(colours)
    )
    return _rect(x, y, w, h, DARK_WOOD) + books


def cat_tree(x, y, w, h, **_):
    cx, cy = x + w / 2, y + h / 2
    return (
        _rect(x + 2, y + 2, w - 4, h - 4, "#e6d3ab", rx=8)
        + _circle(cx - 6, cy + 5, 13, "#d2b98a")
        + _circle(cx + 9, cy - 9, 9, "#f1e3c4")
        + _stroke(f"M{cx - 12:.1f} {cy + 5:.1f} q6 -7 12 0 M{cx - 10:.1f} {cy + 10:.1f} q4 -4 8 0")
        + _circle(cx + 13, cy + 13, 3.5, "#e03c31")
    )


FURNITURE_ART = {
    "Wardrobe": wardrobe,
    "Lego": lego,
    "Desk": desk,
    "Chest of drawers": chest_of_drawers,
    "Bed": bed,
    "Toilet": toilet,
    "Bath": bath,
    "Shower": shower,
    "Coat rack": coat_rack,
    "Glass cabinet": glass_cabinet,
    "Kitchen counter": kitchen_counter,
    "Sideboard": sideboard,
    "Dining chair": dining_chair,
    "Dining table": dining_table,
    "Garden chair": garden_chair,
    "Garden table": garden_table,
    "Plant": plant,
    "Sun lounger": sun_lounger,
    "Parasol": parasol,
    "Drinks cooler": drinks_cooler,
    "Grill": grill,
    "Fireplace": fireplace,
    "Standing desk": standing_desk,
    "TV": tv,
    "Coffee table": coffee_table,
    "Sofa": sofa,
    "Bookshelf": bookshelf,
    "Cat tree": cat_tree,
}


def paw(cx, cy, scale=1.0):
    pad = f'<ellipse cx="{cx:.1f}" cy="{cy + 2 * scale:.1f}" rx="{3.4 * scale:.1f}" ry="{2.8 * scale:.1f}" fill="{INK}"/>'
    toes = "".join(
        f'<circle cx="{cx + dx * scale:.1f}" cy="{cy + dy * scale:.1f}" r="{1.5 * scale:.1f}" fill="{INK}"/>'
        for dx, dy in ((-3.6, -1.6), (-1.3, -3.6), (1.3, -3.6), (3.6, -1.6))
    )
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{7.5 * scale:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
        + pad
        + toes
    )


U_STROKE = f'stroke="{INK}" stroke-width="0.13" stroke-linejoin="round" stroke-linecap="round"'
U_THIN = 'stroke-width="0.08" stroke-linecap="round" stroke-linejoin="round" fill="none"'

SKIN = "#f4cdaa"
TEETH = (
    f'<path d="M-0.22 0.42 Q0 0.48 0.22 0.42 Q0 0.68 -0.22 0.42 z" fill="#fff" '
    f'stroke="{INK}" stroke-width="0.06" stroke-linejoin="round"/>'
)
NOSE = f'<path d="M-0.05 0.24 q0.05 0.05 0.1 0" stroke="{INK}" {U_THIN}/>'


def _unit(cx, cy, r, body):
    """Places a drawing made for a head of radius 1 around (0, 0)."""
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({r:.2f})">{body}</g>'


def _backdrop(colour):
    return f'<circle r="1" fill="{colour}" {U_STROKE}/>'


def _shoulders(shirt):
    return f'<path d="M-0.6 0.8 Q0 0.5 0.6 0.8 A1 1 0 0 1 -0.6 0.8 z" fill="{shirt}" {U_STROKE}/>'


def _eyes(colour):
    return "".join(
        f'<circle cx="{s * 0.26}" cy="-0.04" r="0.085" fill="{colour}"/>'
        f'<circle cx="{s * 0.26 + 0.03}" cy="-0.07" r="0.028" fill="#fff"/>'
        for s in (-1, 1)
    )


def _brows(colour, width=0.07):
    return "".join(
        f'<path d="M{s * 0.14} -0.22 Q{s * 0.27} -0.31 {s * 0.4} -0.22" stroke="{colour}" '
        f'stroke-width="{width}" stroke-linecap="round" fill="none"/>'
        for s in (-1, 1)
    )


def _head(colour, shirt, jaw, rx=0.6):
    """Backdrop, shoulders, ears and a head, rx wide. jaw colours the jaw and upper lip: stubble, or skin."""
    return (
        _backdrop(colour)
        + _shoulders(shirt)
        + "".join(f'<circle cx="{side * rx}" cy="0.1" r="0.11" fill="{SKIN}" {U_STROKE}/>' for side in (-1, 1))
        + f'<ellipse cy="0.08" rx="{rx}" ry="0.66" fill="{jaw}"/>'
        + f'<path d="M{-rx} 0.08 A{rx} 0.66 0 0 1 {rx} 0.08 Q{rx * 0.83:.2f} 0.36 {rx * 0.47:.2f} 0.35 '
        f'Q0 0.3 {-rx * 0.47:.2f} 0.35 Q{-rx * 0.83:.2f} 0.36 {-rx} 0.08 z" fill="{SKIN}"/>'
        + f'<ellipse cy="0.08" rx="{rx}" ry="0.66" fill="none" {U_STROKE}/>'
    )


def _alex(colour):
    return (
        _head(colour, shirt="#fff", jaw="#b58c66")
        + f'<path d="M-0.61 0 Q-0.74 -0.55 -0.4 -0.84 Q0.1 -1.08 0.56 -0.78 Q0.8 -0.5 0.61 0 '
        f'Q0.57 -0.3 0.42 -0.42 Q0 -0.3 -0.42 -0.46 Q-0.56 -0.3 -0.61 0 z" fill="#94693c" {U_STROKE}/>'
        + f'<path d="M-0.34 -0.7 Q0.05 -0.9 0.42 -0.66" stroke="#6a4622" {U_THIN}/>'
        + _brows("#6a4622")
        + _eyes("#4a6f8a")
        + NOSE
        + TEETH
    )


def _ole(colour):
    dark = "#3b2f2a"
    return (
        _head(colour, shirt="#3a4256", jaw="#94735d", rx=0.5)
        + f'<path d="M-0.3 -0.42 Q-0.15 -0.52 0 -0.52" stroke="#fff" opacity="0.8" {U_THIN}/>'
        + _brows(dark, 0.08)
        + _eyes(dark)
        + NOSE
        + f'<path d="M-0.18 0.46 q0.18 0.12 0.36 0" stroke="{INK}" {U_THIN}/>'
    )


def _mathias(colour):
    hair = "#6b4a32"
    return (
        _head(colour, shirt="#cfe0f2", jaw="#bd987b")
        + f'<path d="M-0.3 0.68 L0 0.95 L0.3 0.68" stroke="{INK}" {U_THIN}/>'
        + f'<path d="M-0.61 -0.02 Q-0.7 -0.52 -0.4 -0.72 Q0 -0.88 0.4 -0.72 Q0.7 -0.52 0.61 -0.02 '
        f'Q0.55 -0.4 0.3 -0.5 Q0 -0.4 -0.3 -0.5 Q-0.55 -0.4 -0.61 -0.02 z" fill="{hair}" {U_STROKE}/>'
        + _brows(hair)
        + _eyes("#2f5f9e")
        + NOSE
        + TEETH
    )


def _simon(colour):
    return (
        _head(colour, shirt="#2f3a4d", jaw="#d6b497")
        + '<path d="M-0.6 -0.05 Q-0.66 -0.66 0 -0.66 Q0.66 -0.66 0.6 -0.05 Q0.56 -0.25 0.46 -0.36 '
        f'Q0.36 -0.52 0.2 -0.46 Q0 -0.42 -0.2 -0.46 Q-0.36 -0.52 -0.46 -0.36 Q-0.56 -0.25 -0.6 -0.05 z" '
        f'fill="#8c7460" {U_STROKE}/>'
        + _brows("#6f5a4a")
        + _eyes("#3d6a8f")
        + NOSE
        + TEETH
    )


def _long_hair_head(colour, hair, shade, part, shirt):
    """Backdrop, shoulders and a head framed by hair that falls past the chin from a parting at x = part."""
    front = "".join(
        f'<path d="M{part} -0.5 Q{side * 0.42 + part / 2} -0.48 {side * 0.46} 0.05 L{side * 0.58} 0.05 '
        f'Q{side * 0.6} -0.58 {part} -0.58 z" fill="{hair}"/>'
        f'<path d="M{part} -0.5 Q{side * 0.42 + part / 2} -0.48 {side * 0.46} 0.05 '
        f'M{side * 0.6} 0.1 Q{side * 0.66} 0.45 {side * 0.6} 0.72" stroke="{shade}" {U_THIN}/>'
        for side in (-1, 1)
    )
    parting = f'<path d="M{part} -0.5 L{part * 1.1} -0.7" stroke="{shade}" {U_THIN}/>'
    return (
        _backdrop(colour)
        + f'<path d="M0 -0.76 C-0.5 -0.79 -0.74 -0.4 -0.7 0.1 Q-0.74 0.5 -0.64 0.77 A1 1 0 0 0 0.64 0.77 '
        f'Q0.74 0.5 0.7 0.1 C0.74 -0.4 0.5 -0.79 0 -0.76 z" fill="{hair}" {U_STROKE}/>'
        + _shoulders(shirt)
        + f'<ellipse cy="0.1" rx="0.5" ry="0.62" fill="{SKIN}" {U_STROKE}/>'
        + front
        + parting
    )


def _urska(colour):
    return (
        _long_hair_head(colour, hair="#cf9552", shade="#8f5f2a", part=0, shirt="#f1e36b")
        + _brows("#8f5f2a")
        + _eyes("#4a6f8a")
        + NOSE
        + TEETH
        + f'<circle cx="0.2" cy="0.34" r="0.04" fill="#fff" stroke="{INK}" stroke-width="0.03"/>'
    )


def _sarah(colour):
    return (
        _long_hair_head(colour, hair="#cf6a2f", shade="#8a3d14", part=-0.2, shirt="#2b2b33")
        + _brows("#b5733f")
        + _eyes("#35524f")
        + NOSE
        + TEETH
        + '<circle cx="0.47" cy="0.36" r="0.055" fill="#2b2326"/>'
    )


def _zana(colour):
    hair, shade, navy = "#8a5a3a", "#5c3a22", "#27304a"
    sunglasses = "".join(
        f'<ellipse cx="{side * 0.2}" cy="-0.66" rx="0.16" ry="0.09" fill="#3f6b4f" stroke="{INK}" stroke-width="0.06"/>'
        for side in (-1, 1)
    )
    return (
        _long_hair_head(colour, hair=hair, shade=shade, part=0, shirt="#fff")
        + f'<path d="M-0.36 0.8 Q0 0.69 0.36 0.8 M-0.3 0.91 Q0 0.82 0.3 0.91" stroke="{navy}" {U_THIN}/>'
        + sunglasses
        + _brows(shade)
        + _eyes("#5a4030")
        + NOSE
        + TEETH
    )


def _brin(colour):
    hair = "#7a5536"
    return (
        _head(colour, shirt="#232a3d", jaw=SKIN, rx=0.55)
        + '<path d="M-0.56 -0.02 Q-0.66 -0.6 -0.3 -0.76 Q0.05 -0.9 0.4 -0.74 Q0.68 -0.55 0.56 -0.02 '
        f'Q0.52 -0.25 0.42 -0.34 Q0.1 -0.22 -0.44 -0.36 Q-0.52 -0.25 -0.56 -0.02 z" fill="{hair}" {U_STROKE}/>'
        + _brows(hair)
        + _eyes("#5a4030")
        + NOSE
        + TEETH
    )


CURL_ANGLES = range(150, 400, 30)


def _mina(colour):
    hair = "#26262c"
    curls = "".join(
        f'<circle cx="{0.66 * cos(radians(angle)):.2f}" cy="{0.05 + 0.68 * sin(radians(angle)):.2f}" r="0.21" '
        f'fill="{hair}" {U_STROKE}/>'
        for angle in CURL_ANGLES
    )
    return (
        _backdrop(colour)
        + _shoulders("#fff")
        + curls
        + f'<ellipse cy="0.02" rx="0.68" ry="0.7" fill="{hair}"/>'
        + f'<ellipse cy="0.1" rx="0.5" ry="0.62" fill="#ecc097" {U_STROKE}/>'
        + f'<path d="M-0.52 0.02 Q-0.56 -0.6 0 -0.6 Q0.56 -0.6 0.52 0.02 Q0.45 -0.3 0.2 -0.42 '
        f'Q-0.1 -0.36 -0.3 -0.3 Q-0.45 -0.25 -0.52 0.02 z" fill="{hair}"/>'
        + '<path d="M-0.5 -0.55 q0.1 -0.12 0.2 0 M0.1 -0.72 q0.1 -0.12 0.2 0 M0.6 -0.2 q0.12 0.06 0.06 0.2 '
        f'M-0.72 0.1 q-0.08 0.1 0.02 0.2" stroke="#6a6a76" {U_THIN}/>'
        + _brows(hair)
        + _eyes("#4a2c1c")
        + NOSE
        + TEETH
    )


def _franzi(colour):
    hair = "#5a3d2b"
    curls = "".join(
        f'<circle cx="{0.56 * cos(radians(angle)):.2f}" cy="{0.02 + 0.6 * sin(radians(angle)):.2f}" r="0.2" '
        f'fill="{hair}" {U_STROKE}/>'
        for angle in range(205, 350, 26)
    )
    return (
        _head(colour, shirt="#fff", jaw=SKIN, rx=0.55)
        + curls
        + f'<path d="M-0.5 -0.3 Q-0.5 -0.62 0 -0.62 Q0.5 -0.62 0.5 -0.3 Q0.3 -0.52 0 -0.46 Q-0.3 -0.52 -0.5 -0.3 z" '
        f'fill="{hair}"/>'
        + '<path d="M-0.3 -0.6 q0.1 -0.1 0.2 0 M0.1 -0.62 q0.1 -0.1 0.2 0" stroke="#8a6a52" '
        f"{U_THIN}/>"
        + _brows(hair)
        + _eyes("#5a4030")
        + NOSE
        + TEETH
    )


def _steffi(colour):
    hair, shade = "#dcbd7c", "#a8873f"
    return (
        _head(colour, shirt="#7d8a6a", jaw=SKIN, rx=0.55)
        + f'<circle cx="0.3" cy="-0.74" r="0.2" fill="{hair}" {U_STROKE}/>'
        + f'<path d="M-0.56 -0.02 Q-0.62 -0.66 0 -0.7 Q0.62 -0.66 0.56 -0.02 Q0.5 -0.34 0 -0.4 '
        f'Q-0.5 -0.34 -0.56 -0.02 z" fill="{hair}" {U_STROKE}/>'
        + f'<path d="M-0.3 -0.42 Q-0.2 -0.58 0.05 -0.66 M0.05 -0.42 Q0.15 -0.56 0.3 -0.62" stroke="{shade}" {U_THIN}/>'
        + _brows(shade)
        + _eyes("#4a6f8a")
        + NOSE
        + TEETH
    )


def _caro(colour):
    hair, shade, navy, gold = "#c79a63", "#8a6537", "#27304a", "#d9a441"
    hoops = "".join(
        f'<circle cx="{side * 0.52}" cy="0.36" r="0.075" fill="none" stroke="{gold}" stroke-width="0.05"/>'
        for side in (-1, 1)
    )
    return (
        _long_hair_head(colour, hair=hair, shade=shade, part=0.15, shirt="#fff")
        + f'<path d="M-0.27 0.72 Q0 0.96 0.27 0.72 L0.3 0.954 A1 1 0 0 1 -0.3 0.954 z" fill="{navy}" '
        f'stroke="{INK}" stroke-width="0.05" stroke-linejoin="round"/>'
        + hoops
        + _brows(shade)
        + _eyes("#5f7f96")
        + NOSE
        + TEETH
    )


PEOPLE = {
    "Alex": _alex,
    "Urška": _urska,
    "Mathias": _mathias,
    "Sarah": _sarah,
    "Žana": _zana,
    "Brin": _brin,
    "Ole": _ole,
    "Mina": _mina,
    "Simon": _simon,
    "Franzi": _franzi,
    "Steffi": _steffi,
    "Caro": _caro,
}

CAT_COATS = {
    "Berlioz": {"fur": "#3a3d44", "ear": "#5b5560", "eye": "#e3b53c", "nose": "#6a6570", "line": "#9a9da6"},
    "Manouche": {"fur": "#8f919d", "ear": "#c9a9a4", "eye": "#e39a2c", "nose": "#c98f8a", "line": INK},
}

TWO_FACE = (
    '<path d="M0.03 -0.99 Q-0.1 -0.5 0.02 -0.1 Q0.1 0.3 -0.02 0.6 L0 1 A1 1 0 0 0 0.03 -0.99 z" fill="#e6c6a6"/>'
    '<ellipse cx="-0.62" cy="0.3" rx="0.16" ry="0.22" fill="#d8ab8d"/>'
    f'<circle r="1" fill="none" {U_STROKE}/>'
)


def _cat(name, asleep):
    """A Maine Coon: tall tufted ears and a shaggy ruff around the cheeks."""
    coat = CAT_COATS[name]
    fur, line = coat["fur"], coat["line"]
    ears = "".join(
        f'<path d="M{s * 0.8} -1.28 l{s * 0.07} -0.24" stroke="{INK}" {U_THIN}/>'
        f'<path d="M{s * 0.96} -0.3 L{s * 0.8} -1.3 L{s * 0.12} -0.85 z" fill="{fur}" {U_STROKE}/>'
        f'<path d="M{s * 0.8} -0.55 L{s * 0.75} -1.05 L{s * 0.4} -0.82 z" fill="{coat["ear"]}"/>'
        for s in (-1, 1)
    )
    ruff = "".join(
        f'<path d="M{s * 0.9} 0.1 L{s * 1.18} 0.44 L{s * 0.96} 0.5 L{s * 1.02} 0.86 L{s * 0.5} 0.86 z" '
        f'fill="{fur}" {U_STROKE}/>'
        for s in (-1, 1)
    )
    if asleep:
        eyes = "".join(
            f'<path d="M{s * 0.38 - 0.2} -0.08 q0.2 0.2 0.4 0" stroke="{line}" {U_THIN}/>' for s in (-1, 1)
        )
    else:
        eyes = "".join(
            f'<ellipse cx="{s * 0.38}" cy="-0.1" rx="0.2" ry="0.2" fill="{coat["eye"]}" '
            f'stroke="{INK}" stroke-width="0.06"/>'
            f'<ellipse cx="{s * 0.38}" cy="-0.1" rx="0.08" ry="0.15" fill="{INK}"/>'
            for s in (-1, 1)
        )
    muzzle = (
        f'<path d="M-0.12 0.24 h0.24 l-0.12 0.14 z" fill="{coat["nose"]}" stroke="{INK}" '
        'stroke-width="0.05" stroke-linejoin="round"/>'
        f'<path d="M0 0.38 v0.1 M-0.18 0.46 q0.09 0.12 0.18 0.02 q0.09 0.1 0.18 -0.02" stroke="{line}" {U_THIN}/>'
    )
    whiskers = "".join(
        f'<path d="M{s * 0.32} 0.44 l{s * 0.75} {dy}" stroke="#fff" stroke-width="0.065" stroke-linecap="round"/>'
        for s in (-1, 1)
        for dy in (-0.12, 0.12)
    )
    patches = TWO_FACE if name == "Manouche" else ""
    return (
        ears + ruff + f'<circle r="1" fill="{fur}" {U_STROKE}/>' + patches + eyes + muzzle + whiskers
    )


def face(name, cx, cy, r, colour, is_cat=False, asleep=False):
    return _unit(cx, cy, r, _cat(name, asleep) if is_cat else PEOPLE[name](colour))
