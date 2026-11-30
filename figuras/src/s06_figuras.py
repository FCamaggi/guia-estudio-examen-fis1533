"""S6 Mock exam 6 figures. Generate with: python3 scripts/build_figures.py s06_figuras"""

from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def _shell_panel(d, cx, cy, filled, title):
    """Hollow conducting sphere (radii a, b) with +q at the centre; cavity empty or filled."""
    a, b = 46, 86
    d.concentric_system(
        (cx, cy),
        shells=[
            {"r_out": b, "r_in": a, "fill": "soft", "stroke": "w", "hollow_center": True},
            {"r_out": a, "fill": "csoft" if filled else "paperf", "stroke": "w"},
        ],
    )
    d.point_charge((cx, cy), sign="+", r=8)
    d.text(cx + 12, cy - 8, "+q", cls="s", anchor="start")
    pa = d._polar_svg(cx, cy, a, 215)
    d.line((cx, cy), pa, cls="m")
    d.text(pa[0] + 2, pa[1] - 6, "a", cls="s", anchor="end")
    pb = d._polar_svg(cx, cy, b, -40)
    d.line((cx, cy), pb, cls="m")
    d.text(pb[0] + 6, pb[1] - 2, "b", cls="s", anchor="start")
    if filled:
        d.text(cx, cy + 30, "κ", cls="sc")
    else:
        d.text(cx, cy + 32, "vacío", cls="t")
    d.text(cx, cy + b + 26, title, cls="t")


def p1_esfera():
    d = FieldGeometryDiagram(560, 260, "Esfera conductora hueca neutra de radios a y b con una carga +q en el centro; a la izquierda la cavidad está vacía y a la derecha llena de dieléctrico kappa")
    _shell_panel(d, 130, 112, False, "(a) antes")
    _shell_panel(d, 360, 112, True, "(b) después")
    d.text(470, 40, "conductor", cls="ta", anchor="start")
    d.text(470, 58, "neutro", cls="ta", anchor="start")
    d.text(470, 76, "a < r < b", cls="t", anchor="start")
    d.text(470, 170, "cavidad", cls="tc", anchor="start")
    d.text(470, 188, "con κ", cls="tc", anchor="start")
    return d


def p2_puente():
    d = FieldGeometryDiagram(600, 300, "Circuito con fuente, interruptor y R6 que alimenta un puente en rombo con R1, R2, R3, R4 y una rama central con un condensador C en serie con R5")
    top, left, right, bottom = (300, 40), (190, 150), (410, 150), (300, 260)
    # source loop: battery on the left, switch above it, R6 on the bottom
    d.node("tl", 60, 40, draw_dot=False)
    d.node("bl", 60, 260, draw_dot=False)
    d.node("s1", 60, 70, draw_dot=True)
    d.node("s2", 60, 108, draw_dot=True)
    d.wire("tl", "s1")
    d.switch_spdt("s1", (84, 102), text="S", label_offset=(-16, 24))
    d.battery("s2", (60, 200), text="ε", positive_at="p1", label_side="left", offset=24)
    d.wire((60, 200), "bl")
    d.wire("tl", top)
    d.resistor("bl", (200, 260), text="R₆", label_side="bottom", offset=20)
    d.wire((200, 260), bottom)
    d.wheatstone_bridge(
        top, right, bottom, left,
        arms=[
            {"kind": "resistor", "label": ""},
            {"kind": "resistor", "label": ""},
            {"kind": "resistor", "label": ""},
            {"kind": "resistor", "label": ""},
        ],
        center_arm=None,
        node_labels=("a", "c", "d", "b"),
    )
    for txt, (x, y) in (("R₁", (222, 80)), ("R₃", (378, 80)), ("R₂", (222, 232)), ("R₄", (378, 232))):
        d.text(x, y, txt, cls="s")
    mid = (296, 150)
    d.capacitor(left, mid, text="C", label_side="top", offset=22)
    d.resistor(mid, right, text="R₅", label_side="top", offset=18)
    x0 = 452
    d.text(x0, 200, "R₁ = R₄ = R₆ = R", cls="t", anchor="start")
    d.text(x0, 222, "R₂ = R₃ = R₅ = 2R", cls="t", anchor="start")
    return d


def p3_alambres():
    d = FieldGeometryDiagram(520, 300, "Cuatro alambres que parten del origen y se alejan con rapidez v, formando una espira cuadrada de lado 2vt en un campo uniforme B0 cos(wt) en z")
    cx, cy, h = 200, 150, 64
    d.field_region(150, 100, 254, 204, step=34, direction="out")
    for x in (cx - h, cx + h):
        d.raw(f'<line class="wk" x1="{x}" y1="30" x2="{x}" y2="270"/>', layer="overlay")
    for y in (cy - h, cy + h):
        d.raw(f'<line class="wk" x1="60" y1="{y}" x2="340" y2="{y}"/>', layer="overlay")
    d.current_arrow((cx + h, 236), (cx + h + 40, 236), text="v", cls="a", label_side="top", offset=6)
    d.current_arrow((cx - h, 64), (cx - h - 40, 64), text="v", cls="a", label_side="top", offset=6)
    d.current_arrow((292, cy - h), (292, cy - h - 36), text="v", cls="a", label_side="right", offset=6)
    d.current_arrow((108, cy + h), (108, cy + h + 36), text="v", cls="a", label_side="left", offset=6)
    d.node("o", cx, cy, text="O", label_dir="right", offset=6)
    d.dimension((cx - h - 2, cy), (cx - h - 2, cy + h), text="vt", label_side="left")
    d.dimension((cx, cy - h - 14), (cx + h, cy - h - 14), text="vt", label_side="top", label_offset=8)
    d.text(362, 110, "B⃗ = B₀ cos(ωt) ẑ", cls="sc", anchor="start")
    d.text(362, 132, "(ẑ sale de la hoja)", cls="t", anchor="start")
    d.text(362, 170, "r: resistencia por", cls="t", anchor="start")
    d.text(362, 188, "unidad de largo", cls="t", anchor="start")
    return d


def p4_rlc():
    d = FieldGeometryDiagram(520, 250, "Circuito serie con fuente alterna V0 cos(wt), resistencia R, condensador C1, inductor L y condensador C2")
    d.node("bl", 70, 200, draw_dot=False)
    d.node("tl", 70, 60, draw_dot=False)
    d.node("t1", 180, 60, draw_dot=False)
    d.node("t2", 290, 60, draw_dot=False)
    d.node("tr", 400, 60, draw_dot=False)
    d.node("br", 400, 200, draw_dot=False)
    d.ac_source("bl", "tl", text="", label_side="left")
    d.resistor("tl", "t1", text="R", label_side="top", offset=18)
    d.capacitor("t1", "t2", text="C₁ = C", label_side="top", offset=22)
    d.inductor("t2", "tr", turns=4, r_coil=7, text="L", label_side="top", offset=18)
    d.capacitor("tr", "br", text="C₂ = 2C", label_side="right", offset=20)
    d.wire("br", "bl")
    d.text(104, 124, "V(t) = V₀ cos ωt", cls="s", anchor="start")
    d.current_arrow((200, 216), (270, 216), text="i(t)", cls="a", label_side="bottom", offset=14)
    return d


def figures():
    return {
        "s06-p1-esfera": p1_esfera(),
        "s06-p2-puente": p2_puente(),
        "s06-p3-alambres": p3_alambres(),
        "s06-p4-rlc": p4_rlc(),
    }
