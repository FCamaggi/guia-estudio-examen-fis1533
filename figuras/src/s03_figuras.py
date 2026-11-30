"""S3 Mock exam 3 figures. Generate with: python3 scripts/build_figures.py s03_figuras"""

from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle", post=""):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    post_span = f'<tspan dy="-3.5">{post}</tspan>' if post else ""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan>{post_span}</text>',
        layer="labels",
    )


def p1_cascarones():
    d = FieldGeometryDiagram(560, 270, "Esfera aislante de radio R con densidad beta r al cuadrado, rodeada por dos cascarones conductores concéntricos y un cable con interruptor entre ellos")
    cx, cy = 135, 140
    rr, a1, a2, b1, b2 = 18, 36, 52, 86, 108
    d.concentric_system(
        (cx, cy),
        shells=[
            {"r_out": b2, "r_in": b1, "fill": "soft", "stroke": "w", "hollow_center": True},
            {"r_out": a2, "r_in": a1, "fill": "soft", "stroke": "w", "hollow_center": True},
            {"r_out": rr, "fill": "csoft", "stroke": "w"},
        ],
    )
    # Radii, spread over the lower half so the labels do not collide
    for rad, deg, base, sub, dx, dy, anchor in (
        (rr, -160, "R", "", -4, 14, "end"),
        (a1, -128, "a", "1", -4, 12, "end"),
        (a2, -96, "a", "2", 0, 18, "middle"),
        (b1, -58, "b", "1", 4, 14, "start"),
        (b2, -22, "b", "2", 6, 10, "start"),
    ):
        p = d._polar_svg(cx, cy, rad, deg)
        d.line((cx, cy), p, cls="m")
        if sub:
            _sub_label(d, p[0] + dx, p[1] + dy, base, sub, anchor=anchor)
        else:
            d.text(p[0] + dx, p[1] + dy, base, cls="s", anchor=anchor)
    # Cable with open switch between r = a2 and r = b1 (top)
    y_a2, y_b1 = cy - a2, cy - b1
    d.line((cx, y_a2), (cx, y_a2 - 9), cls="w")
    d.line((cx, y_b1), (cx, y_b1 + 9), cls="w")
    d.raw(f'<circle class="inkf" cx="{cx}" cy="{y_a2 - 9}" r="2.4"/>', layer="overlay")
    d.raw(f'<circle class="inkf" cx="{cx}" cy="{y_b1 + 9}" r="2.4"/>', layer="overlay")
    d.line((cx, y_a2 - 9), (cx + 13, y_b1 + 11), cls="w")
    d.text(cx + 18, y_a2 - 12, "S", cls="s", anchor="start")
    # Legend
    x0 = 285
    d.text(x0, 42, "r < R: aislante, ρ(r) = βr²", cls="tc", anchor="start")
    d.text(x0, 70, "R < r < a₁: vacío", cls="t", anchor="start")
    d.text(x0, 98, "a₁ < r < a₂: conductor interno", cls="ta", anchor="start")
    d.text(x0 + 16, 116, "(descargado)", cls="t", anchor="start")
    d.text(x0, 144, "a₂ < r < b₁: vacío", cls="t", anchor="start")
    d.text(x0, 172, "b₁ < r < b₂: conductor externo", cls="ta", anchor="start")
    d.text(x0 + 16, 190, "(carga neta Q)", cls="t", anchor="start")
    d.text(x0, 218, "S: cable entre r = a₂ y r = b₁", cls="t", anchor="start")
    d.text(x0 + 16, 236, "(abierto hasta el inciso e)", cls="t", anchor="start")
    return d


def p2_espectrometro():
    d = FieldGeometryDiagram(580, 290, "Espectrómetro: acelerador con diferencia de potencial, selector con E hacia arriba y B1 saliente, y analizador con B2 saliente donde la partícula describe media circunferencia hasta el detector")
    ox = 80
    ys = 112
    # Accelerator (part e): two vertical grids with potential difference
    d.line((22, 80), (22, 144), cls="wk")
    d.line((60, 80), (60, ys - 7), cls="wk")
    d.line((60, ys + 7), (60, 144), cls="wk")
    d.text(22, 72, "+", cls="tc")
    d.text(60, 72, "−", cls="ta")
    d.text(41, 166, "ΔV", cls="s")
    d.text(41, 184, "(inciso e)", cls="t")
    d.raw(f'<circle class="af" cx="28" cy="{ys}" r="3.2"/>', layer="overlay")
    d.wire((31, ys), (ox + 28, ys))
    # Selector and analyzer (as in I2 2026-2 P2)
    d.raw(f'<rect class="soft w" x="{ox + 28}" y="64" width="152" height="96"/>', layer="bg")
    d.raw(f'<rect class="soft w" x="{ox + 206}" y="34" width="270" height="228"/>', layer="bg")
    d.field_region(ox + 66, 80, ox + 172, 150, step=46, direction="out")
    d.field_region(ox + 262, 84, ox + 470, 250, step=52, direction="out")
    d.current_arrow((ox + 44, 150), (ox + 44, 82), text="E⃗", cls="c", label_side="right", offset=12)
    d.current_arrow((ox + 80, ys), (ox + 146, ys), text="v⃗₀", cls="a", label_side="top", offset=8)
    d.text(ox + 104, 52, "Región I: selector", cls="t")
    d.text(ox + 104, 182, "B⃗₁ = B₁ ẑ", cls="sc")
    d.text(ox + 340, 24, "Región II: analizador", cls="t")
    d.text(ox + 440, 280, "B⃗₂ = B₂ ẑ", cls="sc")
    d.wire((ox + 180, ys), (ox + 206, ys))
    d.raw(f'<path class="a nofill" d="M {ox + 206} {ys} A 62 62 0 0 1 {ox + 206} {ys + 124}"/>', layer="overlay")
    d.current_arrow((ox + 266, ys + 58), (ox + 266, ys + 70), cls="a")
    d.raw(f'<line class="wk" x1="{ox + 206}" y1="{ys}" x2="{ox + 206}" y2="{ys + 140}"/>', layer="overlay")
    d.node("o", ox + 206, ys)
    d.text(ox + 214, ys - 8, "(0, 0)", cls="s", anchor="start")
    d.node("f", ox + 206, ys + 124)
    d.text(ox + 176, ys + 128, "y = −d", cls="s", anchor="end")
    d.dimension((ox + 193, ys), (ox + 193, ys + 124), text="d", label_side="left")
    d.dimension((ox + 222, ys + 2), (ox + 222, ys + 140), text="L", label_side="right")
    d.text(ox + 160, ys + 150, "detector", cls="t")
    d.current_arrow((ox + 420, 66), (ox + 452, 66), text="x", cls="m", label_side="right", offset=8)
    d.current_arrow((ox + 420, 66), (ox + 420, 42), text="y", cls="m", label_side="left", offset=6)
    return d


def p3_espira_zona():
    d = FieldGeometryDiagram(520, 250, "Espira cuadrada de lado a que se mueve hacia la derecha y cruza una franja de campo magnético entrante de ancho 2a")
    z0, z1 = 230, 350
    d.raw(f'<rect class="soft nostroke" x="{z0}" y="30" width="{z1 - z0}" height="180"/>', layer="bg")
    d.field_region(z0 + 15, 45, z1 - 10, 200, step=30, direction="in")
    d.line((z0, 22), (z0, 218), cls="md")
    d.line((z1, 22), (z1, 218), cls="md")
    d.text((z0 + z1) / 2, 20, "B⃗ ⊗ uniforme", cls="sc")
    # Loop partially inside (stage II)
    xl, xr, yt, yb = 200, 260, 90, 150
    d.wire((xl, yt), (xr, yt), (xr, yb), (xl, yb), (xl, yt))
    d.text(xl - 8, 126, "R", cls="s", anchor="end")
    d.current_arrow((150, 70), (215, 70), text="v⃗", cls="a", label_side="top", offset=8)
    d.dimension((xl - 26, yt), (xl - 26, yb), text="a", label_side="left", label_offset=8)
    d.dimension((z0, 168), (xr, 168), text="x", label_side="bottom", label_offset=10)
    d.dimension((z0, 228), (z1, 228), text="2a", label_side="bottom", label_offset=10)
    d.text(110, 200, "B = 0", cls="t")
    d.text(440, 200, "B = 0", cls="t")
    d.text(440, 110, "x: avance del lado", cls="t")
    d.text(440, 126, "delantero dentro", cls="t")
    d.text(440, 142, "de la franja", cls="t")
    return d


def p4_dos_mallas():
    d = FieldGeometryDiagram(540, 240, "Circuito de dos mallas con fuente, resistencia, inductancia compartida L, condensador C e interruptores S1 y S2")
    d.node("a", 75, 60, text="a", label_dir="top", offset=10, draw_dot=False)
    d.node("b", 75, 185, text="b", label_dir="bottom", offset=10, draw_dot=False)
    d.node("c", 240, 60, text="c", label_dir="top", offset=12)
    d.node("d", 240, 185, text="d", label_dir="bottom", offset=12)
    d.node("e", 400, 60, text="e", label_dir="top", offset=10, draw_dot=False)
    d.node("f", 400, 185, text="f", label_dir="bottom", offset=10, draw_dot=False)
    d.battery("a", "b", text="ℰ", positive_at="p1", label_side="left", offset=22)
    d.node("s1a", 135, 60, draw_dot=True)
    d.node("s1b", 175, 60, draw_dot=True)
    d.wire("a", "s1a")
    d.wire("s1b", "c")
    d.switch_spdt("s1a", (171, 40), text="S₁", label_offset=(20, -26))
    d.resistor("b", "d", text="R", label_side="bottom", offset=20)
    d.inductor("c", "d", turns=4, r_coil=7, text="L", label_side="left", offset=18)
    d.node("s2a", 300, 60, draw_dot=True)
    d.node("s2b", 340, 60, draw_dot=True)
    d.wire("c", "s2a")
    d.wire("s2b", "e")
    d.switch_spdt("s2a", (336, 40), text="S₂", label_offset=(20, -26))
    d.wire("d", "f")
    d.capacitor("e", "f", text="C", label_side="right", offset=18)
    d.current_arrow((190, 76), (225, 76), cls="a")
    _sub_label(d, 207, 98, "i", "R", cls="sa")
    d.current_arrow((260, 97), (260, 143), cls="a")
    _sub_label(d, 276, 125, "i", "L", cls="sa", anchor="start")
    d.current_arrow((378, 143), (378, 97), cls="a")
    _sub_label(d, 364, 125, "i", "C", cls="sa", anchor="end")
    d.text(452, 92, "ℰ = 20 V", cls="t", anchor="start")
    d.text(452, 110, "R = 10 Ω", cls="t", anchor="start")
    d.text(452, 128, "L = 0,10 H", cls="t", anchor="start")
    d.text(452, 146, "C = 10 μF", cls="t", anchor="start")
    return d


def figures():
    return {
        "s03-p1-cascarones": p1_cascarones(),
        "s03-p2-espectrometro": p2_espectrometro(),
        "s03-p3-espira-zona": p3_espira_zona(),
        "s03-p4-dos-mallas": p4_dos_mallas(),
    }
