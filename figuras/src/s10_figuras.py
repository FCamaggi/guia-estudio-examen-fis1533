"""S10 Mock exam 10 figures. Generate with: python3 scripts/build_figures.py s10_figuras"""

from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def p1_esferas():
    d = FieldGeometryDiagram(
        560, 330,
        "Esfera aislante de radio R con densidad beta sobre r, rodeada por dos cascarones conductores concéntricos; el externo puede conectarse a tierra con un interruptor",
    )
    cx, cy = 150, 140
    rR, ra1, ra2, rb1, rb2 = 26, 52, 72, 102, 124
    d.concentric_system(
        (cx, cy),
        shells=[
            {"r_out": rb2, "r_in": rb1, "fill": "csoft", "stroke": "w", "hollow_center": True},
            {"r_out": rb1, "fill": "paperf", "stroke": "w"},
            {"r_out": ra2, "r_in": ra1, "fill": "soft", "stroke": "w", "hollow_center": True},
            {"r_out": ra1, "fill": "paperf", "stroke": "w"},
            {"r_out": rR, "fill": "csoft", "stroke": "w"},
        ],
    )
    # radius markers
    for r_, deg, txt, anchor, dx, dy in (
        (rR, 200, "R", "end", -4, 14),
        (ra1, 140, "a₁", "end", -2, -2),
        (ra2, 108, "a₂", "middle", 0, -6),
        (rb1, 62, "b₁", "start", 4, -2),
        (rb2, 28, "b₂", "start", 6, 0),
    ):
        p = d._polar_svg(cx, cy, r_, deg)
        d.line((cx, cy), p, cls="m")
        d.text(p[0] + dx, p[1] + dy, txt, cls="s", anchor=anchor)
    # grounding switch attached to the outer surface (bottom)
    yb = cy + rb2
    d.node("g0", cx, yb, draw_dot=True)
    d.node("g1", cx, yb + 14, draw_dot=False)
    d.wire("g0", "g1")
    d.switch_spdt("g1", (cx + 22, yb + 24), text="S", label_offset=(-14, 18))
    d.node("g2", cx + 30, yb + 34, draw_dot=True)
    d.ground("g2", stem=8)
    # legend
    x0 = 318
    d.text(x0, 50, "r < R: ρ(r) = β/r, carga total Q", cls="tc", anchor="start")
    d.text(x0, 80, "R < r < a₁: vacío", cls="t", anchor="start")
    d.text(x0, 110, "a₁ < r < a₂: conductor, carga neta −3Q", cls="ta", anchor="start")
    d.text(x0, 140, "a₂ < r < b₁: vacío", cls="t", anchor="start")
    d.text(x0, 170, "b₁ < r < b₂: conductor, carga neta +Q", cls="tc", anchor="start")
    d.text(x0, 200, "r > b₂: vacío, V(∞) = 0", cls="t", anchor="start")
    d.text(x0, 236, "S abierto en a)–d); en e) se", cls="t", anchor="start")
    d.text(x0, 254, "cierra: cascarón externo a tierra", cls="t", anchor="start")
    return d


def p2_coaxial():
    d = FieldGeometryDiagram(
        620, 300,
        "Panel a: sección de un cable coaxial con densidad de corriente creciente en el conductor interno y retorno uniforme en el cascarón. Panel b: alambre doblado en L, bajando por el eje z y siguiendo por el eje x, con el punto P a distancia d de ambos tramos",
    )
    # (a) coaxial cross-section
    cx, cy = 130, 140
    a, b, c = 40, 78, 102
    d.raw(f'<circle class="csoft w" cx="{cx}" cy="{cy}" r="{c}"/>', layer="bg")
    d.raw(f'<circle class="paperf w" cx="{cx}" cy="{cy}" r="{b}"/>', layer="bg")
    d.raw(f'<circle class="soft w" cx="{cx}" cy="{cy}" r="{a}"/>', layer="bg")
    # current symbols: out of page in the core (denser near the edge), into the page in the shell
    for (dx, dy, rr) in ((0, 0, 4), (24, 0, 6), (-24, 0, 6), (0, 24, 6), (0, -24, 6)):
        d.wire_z((cx + dx, cy + dy), direction="out", r=rr, cls="a")
    for deg in (45, 135, 225, 315):
        p = d._polar_svg(cx, cy, (b + c) / 2, deg)
        d.wire_z(p, direction="in", r=6, cls="c")
    pa = d._polar_svg(cx, cy, a, 160)
    d.line((cx, cy), pa, cls="m")
    d.text(pa[0] - 2, pa[1] - 6, "a", cls="s", anchor="end")
    pb = d._polar_svg(cx, cy, b, 100)
    d.line((cx, cy), pb, cls="m")
    d.text(pb[0] + 10, pb[1] + 14, "b", cls="s", anchor="start")
    pc = d._polar_svg(cx, cy, c, 20)
    d.line((cx, cy), pc, cls="m")
    d.text(pc[0] + 6, pc[1] + 4, "c", cls="s", anchor="start")
    d.text(cx, cy + c + 22, "núcleo: J = αr (sale) · retorno I₀ en b < r < c", cls="t")
    d.text(cx, 20, "(a) cable coaxial (ẑ sale de la hoja)", cls="t")
    # (b) L-shaped wire in the xz plane
    ox, oy = 380, 230
    dd = 92
    d.line((ox, oy), (ox, 40), cls="wk")
    d.line((ox, oy), (600, oy), cls="wk")
    d.current_arrow((ox - 14, 80), (ox - 14, 140), text="I₀", cls="a", label_side="left", offset=10)
    d.current_arrow((480, oy + 14), (540, oy + 14), text="I₀", cls="a", label_side="bottom", offset=12)
    d.text(ox + 8, 46, "z", cls="s", anchor="start")
    d.text(596, oy - 8, "x", cls="s", anchor="end")
    d.text(ox - 8, oy + 18, "O", cls="s", anchor="end")
    px, py = ox + dd, oy - dd
    d.line((ox, py), (px, py), cls="md")
    d.line((px, py), (px, oy), cls="md")
    d.point_charge((px, py), sign="", r=3.5)
    d.text(px + 8, py - 8, "P", cls="s", anchor="start")
    d.text(ox + dd / 2, py - 7, "d", cls="s")
    d.text(px + 8, oy - dd / 2 + 5, "d", cls="s", anchor="start")
    d.text(490, 20, "(b) alambre en L (ŷ entra a la hoja)", cls="t")
    return d


def p2_grafico():
    d = FieldGeometryDiagram(
        460, 250,
        "Gráfico del módulo de B en función de r para el coaxial: crece como r al cuadrado hasta a, decae como 1 sobre r hasta b, cae a cero en c y es nulo afuera",
    )
    a, b, c = 1.0, 2.0, 2.5
    n = 40
    seg1 = [(a * i / n, (a * i / n) ** 2) for i in range(n + 1)]
    seg2 = [(a + (b - a) * i / n, 1.0 / (a + (b - a) * i / n)) for i in range(n + 1)]
    seg3 = []
    for i in range(n + 1):
        r = b + (c - b) * i / n
        seg3.append((r, (c * c - r * r) / (r * (c * c - b * b))))
    seg4 = [(c, 0.0), (3.2, 0.0)]
    d.function_plot(
        70, 40, 330, 160, (0.0, 3.2), (0.0, 1.1),
        curves=[seg1, seg2, seg3, seg4],
        v_lines=[(a, "a"), (b, "b"), (c, "c")],
        h_lines=[(1.0, "B(a)"), (0.5, "B(b)")],
        x_label="r", y_label="|B|",
    )
    return d


def p3_rieles():
    d = FieldGeometryDiagram(
        560, 260,
        "Vista desde arriba de dos rieles horizontales unidos por un resistor R a la izquierda; una barra de masa m y largo L se desliza hacia la derecha tirada por una fuerza F, en un campo B vertical hacia abajo",
    )
    x, y, w, h = 70, 60, 420, 130
    bar_x = 300
    d.field_region(x + 30, y - 25, x + w + 10, y + h + 25, step=40, direction="in")
    d.wire((x, y), (x + w, y))
    d.wire((x, y + h), (x + w, y + h))
    d.resistor((x, y), (x, y + h), text="R", label_side="left", offset=18)
    d.line((bar_x, y - 10), (bar_x, y + h + 10), cls="wk")
    d.node("bt", bar_x, y, draw_dot=True)
    d.node("bb", bar_x, y + h, draw_dot=True)
    d.text(bar_x - 10, y + h / 2 + 30, "m", cls="s", anchor="end")
    d.dimension((bar_x + 26, y), (bar_x + 26, y + h), text="L", label_side="right", label_offset=8)
    d.current_arrow((bar_x + 50, y + h / 2 - 22), (bar_x + 110, y + h / 2 - 22), text="F⃗", cls="c", label_side="top", offset=10)
    d.current_arrow((bar_x + 50, y + h / 2 + 22), (bar_x + 100, y + h / 2 + 22), text="v⃗", cls="a", label_side="bottom", offset=16)
    d.dimension((x, y + h + 40), (bar_x, y + h + 40), text="x(t)", label_side="bottom", label_offset=12)
    d.text(x + w + 10, 22, "B⃗ ⊗ (vertical, hacia abajo)", cls="sc", anchor="end")
    d.text(x + 4, 22, "vista desde arriba · sin roce", cls="t", anchor="start")
    return d


def p4_circuitos():
    d = FieldGeometryDiagram(
        640, 260,
        "Panel a: filtro RC pasa-altos, fuente alterna en serie con un condensador C y un resistor R, la salida se mide sobre R. Panel b: batería con interruptor y resistor R1 que alimenta un resistor R2 en paralelo con un inductor L",
    )
    # (a) RC high-pass
    d.node("al", 50, 190, draw_dot=False)
    d.node("tl", 50, 60, draw_dot=False)
    d.node("tm", 170, 60, draw_dot=False)
    d.node("tr", 230, 60, draw_dot=False)
    d.node("br", 230, 190, draw_dot=False)
    d.ac_source("al", "tl", text="", label_side="left")
    d.capacitor("tl", "tm", text="C", label_side="top", offset=22)
    d.wire("tm", "tr")
    d.resistor("tr", "br", text="R", label_side="left", offset=18)
    d.wire("br", "al")
    d.terminal_open("o1", 280, 60)
    d.terminal_open("o2", 280, 190)
    d.wire("tr", (276, 60))
    d.wire("br", (276, 190))
    d.text(286, 130, "V", cls="s", anchor="start")
    d.text(298, 136, "out", cls="t", anchor="start")
    d.text(286, 82, "+", cls="tb", anchor="start")
    d.text(286, 182, "−", cls="tb", anchor="start")
    d.text(78, 118, "V", cls="s", anchor="start")
    d.text(90, 124, "in", cls="t", anchor="start")
    d.text(78, 146, "= V₀ cos ωt", cls="t", anchor="start")
    d.text(160, 240, "(a) filtro pasa-altos", cls="t")
    # (b) RL transient
    d.node("bl", 380, 190, draw_dot=False)
    d.node("bt", 380, 60, draw_dot=False)
    d.node("s1", 400, 60, draw_dot=True)
    d.node("s2", 440, 60, draw_dot=True)
    d.node("n1", 530, 60, draw_dot=True)
    d.node("n2", 600, 60, draw_dot=False)
    d.node("m1", 530, 190, draw_dot=True)
    d.node("m2", 600, 190, draw_dot=False)
    d.battery("bl", "bt", text="ε", positive_at="p2", label_side="left", offset=26)
    d.wire("bt", "s1")
    d.switch_spdt("s1", (436, 40), text="S", label_offset=(18, -26))
    d.resistor("s2", "n1", text="R₁", label_side="top", offset=18)
    d.wire("n1", "n2")
    d.resistor("n1", "m1", text="R₂", label_side="left", offset=16)
    d.inductor("n2", "m2", turns=4, r_coil=7, text="L", label_side="right", offset=18)
    d.wire("m2", "m1", "bl")
    d.current_arrow((545, 46), (585, 46), cls="a")
    _sub_label(d, 565, 34, "i", "L", cls="sa")
    d.text(490, 240, "(b) transiente RL", cls="t")
    return d


def figures():
    return {
        "s10-p1-esferas": p1_esferas(),
        "s10-p2-coaxial": p2_coaxial(),
        "s10-p2-grafico": p2_grafico(),
        "s10-p3-rieles": p3_rieles(),
        "s10-p4-circuitos": p4_circuitos(),
    }
