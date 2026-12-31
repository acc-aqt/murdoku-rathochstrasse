"""Draws the puzzle as one comic-style HTML document: playable on screen, printable on paper."""

import json
from html import escape

from murdoku.art import FURNITURE_ART, INK, face, paw
from murdoku.case import TITLE
from murdoku.game import cell_key, cell_kind, game_script, page_data
from murdoku.grid import BLOCKED, CAT_SPOT, SIDES, TERRACE
from murdoku.languages import LANGUAGE_NAMES, PHRASES, TRANSLATIONS, in_every_language
from murdoku.solver import culprit

CELL = 56
MARGIN = 12
INSET = 6
COMIC_FONT = "'Chalkboard SE', 'Comic Sans MS', 'Marker Felt', cursive"

TILED = ("T", "K", "W", TERRACE)
TABLES = ("Dining table", "Garden table")
ROOM_TINTS = {
    "N": "#f0cf9a",
    "B": "#e9c4a0",
    "C": "#d9cfea",
    "T": "#c9e9f2",
    "K": "#f3e6c4",
    "H": "#ecd3a8",
    "W": "#d5ecdf",
    "R": "#dcd6c8",
    "S": "#f2c9a0",
    "L": "#f5d58e",
    TERRACE: "#d7d9d3",
}

TOKEN_COLOURS = {
    "Alex": "#2a7fd1",
    "Urška": "#d6408a",
    "Berlioz": "#5b5f66",
    "Manouche": "#e08a2e",
    "Mathias": "#2f9e5f",
    "Sarah": "#8a56c9",
    "Žana": "#d9432f",
    "Brin": "#12a3a3",
    "Ole": "#b39a12",
    "Mina": "#8a5a2b",
    "Simon": "#6f9c1f",
    "Franzi": "#3f4fb8",
    "Steffi": "#8e2f3a",
}

NO_STATEMENT = "{name} was found motionless. No statement."


def _spans(texts):
    """A text in every language; the stylesheet shows the one the page is set to."""
    return "".join(
        f'<span lang="{language}">{escape(text).replace(chr(10), "<br>")}</span>'
        for language, text in texts.items()
    )


def _all(english, **values):
    return _spans(in_every_language(english, **values))

CASE_NUMBER = "Case {number}"
THREE_NOTES_A_ROW = 9
STATEMENTS_UNDER_A_CROWDED_PLAN = 11


def _defs(key):
    """Filter and floor patterns, named after the case so that two plans on a page do not clash."""
    return f"""<defs>
<filter id="{key}-wobble" x="-5%" y="-5%" width="110%" height="110%">
<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="noise"/>
<feDisplacementMap in="SourceGraphic" in2="noise" scale="2.6"/>
</filter>
<pattern id="{key}-planks" width="{CELL}" height="20" patternUnits="userSpaceOnUse">
<path d="M0 0.5 H{CELL} M0 10.5 H{CELL} M18 0 V10 M44 10 V20" stroke="#8a5a2b" stroke-width="0.9" opacity="0.35" fill="none"/>
</pattern>
<pattern id="{key}-tiles" width="20" height="20" patternUnits="userSpaceOnUse">
<path d="M0 0.5 H20 M0.5 0 V20" stroke="#ffffff" stroke-width="1.6" opacity="0.8" fill="none"/>
</pattern>
</defs>"""


def _width(plan):
    return plan.size * CELL + 2 * MARGIN


def _height(plan):
    return plan.rows * CELL + 2 * MARGIN


def _corner(cell):
    row, col = cell
    return MARGIN + (col - 1) * CELL, MARGIN + (row - 1) * CELL


def _edge(cell, side):
    x, y = _corner(cell)
    return {
        "N": (x, y, x + CELL, y),
        "S": (x, y + CELL, x + CELL, y + CELL),
        "W": (x, y, x, y + CELL),
        "E": (x + CELL, y, x + CELL, y + CELL),
    }[side]


def _is_door(plan, cell, other):
    return (cell, other) in plan.doors or (other, cell) in plan.doors


def _floor(key, plan):
    parts = []
    for cell in plan.cells:
        x, y = _corner(cell)
        room = plan.room_at(cell)
        texture = "tiles" if room in TILED else "planks"
        box = f'x="{x}" y="{y}" width="{CELL}" height="{CELL}"'
        parts.append(f'<rect {box} fill="{ROOM_TINTS[room]}"/><rect {box} fill="url(#{key}-{texture})"/>')
        parts.append(
            f'<rect {box} fill="none" stroke="{INK}" stroke-width="0.9" '
            'stroke-dasharray="3 4" opacity="0.45"/>'
        )
    return parts


def _joins(plan, cell):
    """Sides on which the same piece of furniture continues into the next cell."""
    name = plan.furniture_name(cell)
    return {
        side
        for side, (d_row, d_col) in SIDES.items()
        if plan.furniture_name((cell[0] + d_row, cell[1] + d_col)) == name
    }


def _toward(plan, cell, names):
    for side, (d_row, d_col) in SIDES.items():
        if plan.furniture_name((cell[0] + d_row, cell[1] + d_col)) in names:
            return side
    return None


def _furniture_box(plan, cell):
    x, y = _corner(cell)
    joins = _joins(plan, cell)
    left = x + (0 if "W" in joins else INSET)
    top = y + (0 if "N" in joins else INSET)
    right = x + CELL - (0 if "E" in joins else INSET)
    bottom = y + CELL - (0 if "S" in joins else INSET)
    return left, top, right - left, bottom - top


def _furniture(plan, occupied):
    shadows, drawings, labels = [], [], []
    for cell, piece in plan.furniture.items():
        x, y = _corner(cell)
        left, top, width, height = _furniture_box(plan, cell)
        shadows.append(
            f'<rect x="{left + 3}" y="{top + 4}" width="{width}" height="{height}" rx="5" '
            f'fill="{INK}" opacity="0.28"/>'
        )
        drawings.append(
            FURNITURE_ART[piece.name](
                left,
                top,
                width,
                height,
                cell=cell,
                joins=_joins(plan, cell),
                toward=_toward(plan, cell, TABLES),
            )
        )
        if piece.kind == BLOCKED:
            drawings.append(_no_entry(x + CELL - 11, y + 11))
        if piece.kind == CAT_SPOT:
            drawings.append(paw(x + CELL - 11, y + 11))
        if cell not in occupied:
            label = _labels(x + CELL / 2, y + CELL - 4, in_every_language(piece.name), size=7.2)
            labels.append(f'<g data-label="{cell_key(cell)}">{label}</g>')
    return shadows, drawings, labels


def _no_entry(cx, cy):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="7" fill="#e03c31" stroke="{INK}" stroke-width="1.2"/>'
        f'<rect x="{cx - 4}" y="{cy - 1.4}" width="8" height="2.8" fill="#fff"/>'
    )


def _label(x, y, text, size, anchor="middle", colour=INK, language=None):
    lang = f' lang="{language}"' if language else ""
    return (
        f'<text{lang} x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="700" '
        f'fill="{colour}" stroke="#fff" stroke-width="2.6" stroke-linejoin="round" '
        f'paint-order="stroke">{escape(text)}</text>'
    )


def _labels(x, y, texts, **look):
    return "".join(_label(x, y, text, language=language, **look) for language, text in texts.items())


def _door_sills(plan):
    """A wooden sill across every door, so a gap in the wall still shows where a room ends."""
    parts = []
    for cell, other in plan.doors:
        side = next(
            side
            for side, (d_row, d_col) in SIDES.items()
            if (cell[0] + d_row, cell[1] + d_col) == other
        )
        x1, y1, x2, y2 = _edge(cell, side)
        parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#8a4b1f" stroke-width="4.5"/>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#e9b77a" stroke-width="2"/>'
        )
    return "".join(parts)


def _railing(segments):
    path = " ".join(segments)
    return (
        f'<path d="{path}" stroke="{INK}" stroke-width="4" stroke-linecap="round" fill="none"/>'
        f'<path d="{path}" stroke="#cfd6da" stroke-width="1.6" stroke-linecap="round" fill="none"/>'
    )


def _walls(plan):
    """Walls around every room, and a railing where the terrace ends in thin air."""
    segments, railing = [], []
    for cell in plan.cells:
        for side, (d_row, d_col) in SIDES.items():
            other = (cell[0] + d_row, cell[1] + d_col)
            if plan.room_at(other) == plan.room_at(cell) or _is_door(plan, cell, other):
                continue
            x1, y1, x2, y2 = _edge(cell, side)
            open_air = plan.room_at(cell) == TERRACE and plan.room_at(other) is None
            (railing if open_air else segments).append(f"M{x1} {y1} L{x2} {y2}")
    path = " ".join(segments)
    shadow = (
        f'<path d="{path}" transform="translate(2.5 3.5)" stroke="{INK}" stroke-width="5.5" '
        'stroke-linecap="round" opacity="0.25" fill="none"/>'
    )
    ink = f'<path d="{path}" stroke="{INK}" stroke-width="5.5" stroke-linecap="round" fill="none"/>'
    windows = "".join(
        '<line x1="{}" y1="{}" x2="{}" y2="{}" stroke="#8fd3f7" stroke-width="2.4"/>'.format(
            *_edge(cell, side)
        )
        for cell, side in plan.windows
    )
    return [shadow, _door_sills(plan), ink, windows] + ([_railing(railing)] if railing else [])


def _room_labels(plan):
    parts = []
    for room, cell in plan.room_labels.items():
        x, y = _corner(cell)
        names = {
            language: name.upper() for language, name in in_every_language(plan.room_names[room]).items()
        }
        look = {"size": 7.4, "anchor": "start", "colour": "#7a3b12"}
        parts.append(_labels(x + 5, y + 12, names, **look))
    return parts


def _token(character, cx, cy, radius, asleep=False):
    return face(character.name, cx, cy, radius, TOKEN_COLOURS[character.name], character.is_cat, asleep)


def _token_drawing(character, asleep):
    """A character's playing piece, drawn around the centre of its cell at (0, 0)."""
    parts = [
        f'<circle cx="2" cy="0" r="19" fill="{INK}" opacity="0.3"/>',
        f'<circle cx="0" cy="-3" r="20.5" fill="#fff" stroke="{INK}" stroke-width="2"/>',
        _token(character, 0, -2, 15.5, asleep),
        _label(0, CELL / 2 - 5, character.name.upper(), size=8.2),
    ]
    if asleep:
        parts.append(_label(20, -15, "Zzz", size=10, colour="#2a6fdb"))
    return "".join(parts)


def _tokens(puzzle, positions):
    parts = []
    for character in puzzle.cast:
        x, y = _corner(positions[character.name])
        drawing = _token_drawing(character, character.name == puzzle.victim)
        parts.append(f'<g transform="translate({x + CELL / 2} {y + CELL / 2})">{drawing}</g>')
    return parts


def _is_packed(puzzle):
    """A cast with more statements than fit on paper under a plan as big as a crowded case gets."""
    return len(puzzle.cast) > STATEMENTS_UNDER_A_CROWDED_PLAN


def _is_crowded(puzzle):
    """A cast too big for three note badges in a row, and for the plan at full size on paper."""
    return len(puzzle.cast) > THREE_NOTES_A_ROW


def _token_defs(key, puzzle):
    crowded = _is_crowded(puzzle)
    pieces = "".join(
        f'<g id="token-{key}-{escape(character.name)}">'
        f"{_token_drawing(character, character.name == puzzle.victim)}</g>"
        f'<g id="note-{key}-{escape(character.name)}">{_note_drawing(character, crowded)}</g>'
        for character in puzzle.cast
    )
    return f"<defs>{pieces}</defs>"


def _note_drawing(character, crowded):
    """A small badge for pencilling in where a character could be, drawn around (0, 0).

    Smaller when the cast is too big for three badges in a row.
    """
    radius, size, baseline = (6.2, 6.2, 2.2) if crowded else (7.8, 7.6, 2.7)
    return (
        f'<circle r="{radius}" fill="{TOKEN_COLOURS[character.name]}" stroke="#fff" stroke-width="1.4"/>'
        f'<text y="{baseline}" text-anchor="middle" font-size="{size}" font-weight="700" fill="#fff">'
        f"{escape(character.initials)}</text>"
    )


def _click_targets(plan):
    parts = []
    for cell in plan.cells:
        x, y = _corner(cell)
        parts.append(
            f'<rect class="cell" x="{x}" y="{y}" width="{CELL}" height="{CELL}" '
            f'data-cell="{cell_key(cell)}" data-kind="{cell_kind(plan, cell)}"/>'
        )
    return parts


def _compass(plan):
    x, y = (MARGIN + CELL * offset for offset in plan.compass)
    return (
        f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M{x} {y - 15} l7 20 l-7 -5 l-7 5 z" fill="#e03c31" stroke="{INK}" '
        'stroke-width="1.5" stroke-linejoin="round"/>'
        + _labels(x, y + 16, in_every_language("N"), size=9)
    )


def plan_svg(case, positions=None):
    """The plan with everyone on it, or without positions the empty, clickable board."""
    key, puzzle, plan = case.key, case.puzzle, case.puzzle.plan
    shadows, drawings, labels = _furniture(plan, occupied=set((positions or {}).values()))
    wobbly = shadows + drawings + _walls(plan)
    if positions:
        pieces = _tokens(puzzle, positions)
        on_top = []
    else:
        layers = "".join(f'<g class="{layer}"></g>' for layer in ("marks", "notes", "tokens"))
        pieces = [_token_defs(key, puzzle), layers]
        on_top = _click_targets(plan)
    crisp = labels + pieces + _room_labels(plan) + [_compass(plan)] + on_top
    width, height = _width(plan), _height(plan)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" font-family="{COMIC_FONT}">'
        + _defs(key)
        + "".join(_floor(key, plan))
        + f'<g filter="url(#{key}-wobble)">{"".join(wobbly)}</g>'
        + "".join(crisp)
        + "</svg>"
    )


def _portrait(character, asleep):
    return (
        '<svg class="portrait" viewBox="0 0 44 44" width="38" height="38">'
        f'<circle cx="22" cy="23" r="20" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        + _token(character, 22, 25, 14.5, asleep)
        + "</svg>"
    )


def _statements(puzzle):
    clue_of = {clue.who: _all(clue.text) for clue in puzzle.clues}
    cards = []
    for character in puzzle.cast:
        no_statement = _all(NO_STATEMENT, name=character.name)
        cards.append(
            f'<div class="statement" data-name="{escape(character.name)}">'
            f"{_portrait(character, character.name == puzzle.victim)}"
            f'<div class="bubble">{clue_of.get(character.name, no_statement)}</div></div>'
        )
    return "".join(cards)


def _tray(puzzle):
    picks = "".join(
        f'<button type="button" class="pick" data-name="{escape(character.name)}">'
        f"{_portrait(character, character.name == puzzle.victim)}"
        f"<span>{escape(character.name)}</span></button>"
        for character in puzzle.cast
    )
    return (
        '<div class="game">'
        f'<div class="tray">{picks}</div>'
        '<div class="controls">'
        '<p class="message panel" aria-live="polite"></p>'
        f'<button type="button" class="action notes-mode" aria-pressed="false">{_all("Notes")}</button>'
        f'<button type="button" class="action check">{_all("Check")}</button>'
        f'<button type="button" class="action start-over">{_all("Start over")}</button>'
        "</div></div>"
    )


def _legend(plan):
    def icon(drawing):
        return f'<svg viewBox="0 0 20 20" width="17" height="17">{drawing}</svg>'

    seat = '<rect x="2" y="2" width="16" height="16" rx="5" fill="#9aa7b5" stroke="#1b1b1b" stroke-width="2"/>'
    cat_spot = f'<span>{icon(paw(10, 10, 1.2))} {_all("Cat spot: cats only")}</span>'
    has_cat_spots = any(piece.kind == CAT_SPOT for piece in plan.furniture.values())
    return (
        '<p class="legend">'
        f'<span>{icon(seat)} {_all("Seats: people and cats")}</span>'
        f'{cat_spot if has_cat_spots else ""}'
        f'<span>{icon(_no_entry(10, 10))} {_all("Blocked: nobody")}</span>'
        "</p>"
    )


def _reveal(case, positions):
    puzzle, plan = case.puzzle, case.puzzle.plan
    victim_cell = positions[puzzle.victim]
    spot = plan.furniture_name(victim_cell)
    room = plan.room_names[plan.room_at(victim_cell)]
    hosts_room = plan.room_names[plan.room_at(positions[case.hosts[0]])]
    where = f"on the {spot.lower()} in the {room}" if spot else f"on the floor of the {room}"
    who = culprit(puzzle, positions)
    told = {
        "en": case.reveal.format(
            where=where,
            culprit=who,
            hosts=" and ".join(case.hosts),
            hosts_room=hosts_room.lower(),
        )
    }
    for language, phrases in PHRASES.items():
        told[language] = TRANSLATIONS[language][case.reveal].format(
            where=f"{phrases.ON_FURNITURE[spot] if spot else phrases.ON_THE_FLOOR} {phrases.IN_ROOM[room]}",
            culprit=who,
            hosts=f" {phrases.AND} ".join(case.hosts),
            hosts_room=phrases.IN_ROOM[hosts_room],
        )
    return _spans(told)


def _tag(case):
    return f' <span class="tag">{_all(case.tag)}</span>' if case.tag else ""


def _switches(cases, shown):
    """Buttons to change the case and the language, repeated at the top of every case."""
    picks = "".join(
        f'<button type="button" class="action case-pick" data-case="{case.key}" '
        f'aria-pressed="{str(case is shown).lower()}">'
        f"<strong>{_all(CASE_NUMBER, number=number)}"
        f"{_tag(case)}</strong>"
        f"<small>{_all(case.subtitle)}</small></button>"
        for number, case in enumerate(cases, start=1)
    )
    languages = "".join(
        f'<button type="button" class="action language" data-language="{language}" '
        f'aria-pressed="{str(language == "en").lower()}">{name}</button>'
        for language, name in LANGUAGE_NAMES.items()
    )
    return (
        '<div class="switches">'
        f'<div class="case-picks">{picks}</div>'
        f'<div class="languages">{languages}</div>'
        "</div>"
    )


HIDE_OTHER_LANGUAGES = ", ".join(
    f'html:not([lang="{language}"]) [lang="{language}"]' for language in LANGUAGE_NAMES
)


STYLE = f"""
@page {{ size: A4; margin: 9mm; }}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: {COMIC_FONT}; color: {INK}; margin: 0; font-size: 11.5px; line-height: 1.32; }}
.page {{ width: 190mm; margin: 0 auto; page-break-after: always; }}
.page:last-of-type {{ page-break-after: auto; }}
.panel {{ border: 3px solid {INK}; border-radius: 4px; box-shadow: 4px 5px 0 {INK}; }}
.banner {{ display: flex; align-items: center; gap: 14px; padding: 8px 14px; margin-bottom: 10px;
  background-color: #ffd23f;
  background-image: radial-gradient(#f28c28 22%, transparent 24%);
  background-size: 9px 9px; }}
h1 {{ font-family: 'Marker Felt', {COMIC_FONT}; font-size: 33px; line-height: 1; margin: 0; color: #fff;
  -webkit-text-stroke: 1.6px {INK}; text-shadow: 3px 3px 0 {INK}; transform: rotate(-1.5deg); letter-spacing: 0.5px; }}
h2 {{ font-size: 15px; margin: 6px 0 0; background: #fff; display: inline-block; padding: 1px 9px;
  border: 2px solid {INK}; transform: rotate(-1deg); }}
.burst {{ margin-left: auto; flex: none; width: 80px; height: 80px; display: grid; place-items: center;
  text-align: center; font-family: 'Marker Felt', {COMIC_FONT}; font-size: 13px; line-height: 1; color: #fff;
  background: #e03c31; -webkit-text-stroke: 0.6px {INK}; transform: rotate(9deg);
  clip-path: polygon(50% 0, 61% 14%, 79% 7%, 80% 26%, 98% 30%, 87% 46%, 100% 61%, 82% 67%, 84% 86%, 66% 81%, 55% 100%, 43% 83%, 25% 91%, 23% 71%, 4% 66%, 15% 50%, 2% 34%, 20% 28%, 22% 9%, 40% 15%); }}
.caption {{ background: #fffbe6; padding: 6px 10px; margin: 0 0 9px; font-size: 12px; }}
.plan {{ background: #7fc8a9; padding: 4px; text-align: center; line-height: 0; }}
.legend {{ display: flex; justify-content: center; gap: 22px; margin: 9px 0 7px; font-weight: 700; }}
.legend svg {{ vertical-align: -4px; }}
.columns {{ display: grid; grid-template-columns: 5fr 7fr; gap: 12px; }}
.rules {{ background: #dff1ff; padding: 5px 10px; align-self: start; font-size: 10.8px; }}
h3 {{ font-family: 'Marker Felt', {COMIC_FONT}; font-size: 16px; margin: 0 0 3px; }}
ol {{ margin: 0; padding-left: 17px; }}
li {{ margin-bottom: 2px; }}
.statements {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5px 10px; align-content: start; }}
.statement {{ display: flex; align-items: center; gap: 7px; }}
.statement:first-child {{ grid-column: span 2; }}
.portrait {{ flex: none; }}
.bubble {{ position: relative; flex: 1; background: #fff; border: 2px solid {INK}; border-radius: 12px;
  padding: 3px 9px; box-shadow: 2px 3px 0 {INK}; }}
.bubble::before {{ content: ''; position: absolute; left: -8px; top: 50%; width: 11px; height: 11px;
  background: #fff; border-left: 2px solid {INK}; border-bottom: 2px solid {INK};
  transform: translateY(-50%) rotate(45deg); }}
.reveal {{ background: #fffbe6; padding: 10px 14px; margin-top: 12px; font-size: 14px; }}
.plan svg {{ max-width: 100%; height: auto; }}
.cell {{ fill: transparent; }}
.cross {{ stroke: #c62828; stroke-width: 4; stroke-linecap: round; fill: none; opacity: 0.8; }}
.clash {{ fill: none; stroke: #e03c31; stroke-width: 3.5; stroke-dasharray: 6 4; }}
.game, .switches {{ display: none; }}
.case {{ display: none; }}
.case.active {{ display: block; }}
{HIDE_OTHER_LANGUAGES} {{ display: none; }}
@media print {{
  .tokens, .marks, .notes {{ display: none; }}
  .plan svg {{ width: auto; max-height: 140mm; }}
  .crowded .play .plan svg {{ max-height: 118mm; }}
  .packed .play .plan svg {{ max-height: 92mm; }}
  [data-label] {{ visibility: visible !important; }}
  .statement.struck {{ opacity: 1; text-decoration: none; }}
}}
@media screen {{
  body {{ background: #cfd3d6; font-size: 12.5px; }}
  .page {{ background: #fff; padding: 9mm; width: min(210mm, 100%); margin: 8mm auto; }}
  .solution {{ display: none; }}
  .case.solved .solution {{ display: block; }}
  .game {{ display: block; margin-bottom: 9px; }}
  .switches {{ display: flex; justify-content: space-between; align-items: stretch; flex-wrap: wrap; gap: 7px;
    margin-bottom: 9px; }}
  .case-picks, .languages {{ display: flex; gap: 7px; }}
  .case-pick {{ display: flex; flex-direction: column; text-align: left; line-height: 1.15; }}
  .case-pick small {{ font-size: 10.5px; font-weight: 400; }}
  .tag {{ font-size: 9.5px; background: #7fc8a9; border: 1.5px solid {INK}; border-radius: 8px; padding: 0 5px; }}
  .tray {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 7px; margin-bottom: 9px; }}
  .pick, .action {{ font: inherit; font-weight: 700; color: {INK}; background: #fff; cursor: pointer;
    border: 2px solid {INK}; border-radius: 12px; box-shadow: 2px 3px 0 {INK}; }}
  .pick {{ display: flex; flex-direction: column; align-items: center; padding: 3px 7px 1px; font-size: 11px;
    transition: transform 0.1s; }}
  .pick:hover, .action:hover {{ transform: translateY(-2px); }}
  .pick.placed {{ opacity: 0.45; }}
  .pick.selected {{ background: #ffd23f; opacity: 1; transform: translateY(-4px) rotate(-4deg); }}
  .controls {{ display: flex; align-items: stretch; gap: 9px; }}
  .message {{ flex: 1; margin: 0; padding: 6px 10px; background: #fffbe6; font-size: 13px; }}
  .action {{ padding: 4px 14px; font-size: 13px; }}
  .check {{ background: #7fc8a9; }}
  .notes-mode[aria-pressed="true"], .language[aria-pressed="true"], .case-pick[aria-pressed="true"] {{ background: #ffd23f; box-shadow: inset 2px 3px 0 {INK}; }}
  .case.solved .check, .case.solved .notes-mode {{ display: none; }}
  .cell {{ cursor: pointer; }}
  .cell:hover {{ fill: rgba(255, 255, 255, 0.4); }}
  .case.solved .cell {{ cursor: default; }}
  .statement {{ cursor: pointer; }}
  .statement.struck {{ opacity: 0.4; text-decoration: line-through; }}
}}
@media screen and (min-width: 1180px) {{
  .play {{ width: 1160px; display: grid; grid-template-columns: 600px 1fr; column-gap: 18px; align-items: start;
    grid-template-areas: "switches switches" "banner banner" "caption caption" "game side" "plan side"
      "legend side"; }}
  .play .switches {{ grid-area: switches; }}
  .play .banner {{ grid-area: banner; }}
  .play .caption {{ grid-area: caption; }}
  .play .game {{ grid-area: game; }}
  .play .plan {{ grid-area: plan; }}
  .play .legend {{ grid-area: legend; gap: 14px; }}
  .play .columns {{ grid-area: side; grid-template-columns: 1fr; }}
  .play .statements {{ grid-template-columns: 1fr; order: -1; font-size: 13.5px; gap: 7px; }}
  .play .rules {{ font-size: 12px; }}
  .play .statement:first-child {{ grid-column: auto; }}
}}
"""


def _banner(case, heading, burst):
    return (
        '<header class="banner panel">'
        f"<div><h1>{_all(heading)}</h1><h2>{_all(case.subtitle)}</h2></div>"
        f'<div class="burst">{_all(burst)}</div>'
        "</header>"
    )


def _case(cases, case, positions, shown):
    puzzle = case.puzzle
    rules = "".join(f"<li>{_all(rule)}</li>" for rule in case.rules)
    sizes = (" crowded" if _is_crowded(puzzle) else "") + (" packed" if _is_packed(puzzle) else "")
    classes = "case" + sizes + (" active" if shown else "")
    return f"""<div class="{classes}" data-case="{case.key}">
<section class="page play">
{_switches(cases, case)}
{_banner(case, TITLE, "WHO\nDID IT?!")}
<p class="caption panel">{_all(case.intro)}</p>
{_tray(puzzle)}
<div class="plan panel play-plan">{plan_svg(case)}</div>
{_legend(puzzle.plan)}
<div class="columns">
<div class="rules panel"><h3>{_all("The rules")}</h3><ol>{rules}</ol></div>
<div class="statements">{_statements(puzzle)}</div>
</div>
</section>
<section class="page solution">
{_banner(case, "Case closed!", case.verdict)}
<div class="plan panel">{plan_svg(case, positions)}</div>
<p class="reveal panel">{_reveal(case, positions)}</p>
<div class="game"><div class="controls"><button type="button" class="action start-over">{_all("Play again")}</button></div></div>
</section>
</div>"""


def document(solved):
    """The page for every (case, positions) given. The first case is the one shown until another is chosen."""
    cases = [case for case, _ in solved]
    shown = cases[0]
    parts = "\n".join(_case(cases, case, positions, case is shown) for case, positions in solved)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{escape(TITLE)}</title>
<style>{STYLE}</style>
</head>
<body>
{parts}
<script id="game-data" type="application/json">{json.dumps(page_data(solved))}</script>
<script>{game_script()}</script>
</body>
</html>
"""
