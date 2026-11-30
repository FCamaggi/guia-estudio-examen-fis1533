"""S8 Mock exam 8 figures. Generate with: python3 scripts/build_figures.py s08_figuras"""

from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def p1_placas():
    d = FieldGeometryDiagram(520, 270, "Tres placas paralelas: la central con carga +Q conectada al borne a; las externas unidas entre sí y al borne b; dieléctrico ε1 arriba y ε2 abajo")
    x0, x1 = 160, 360
    yt, yc, yb = 50, 135, 220
    t = 6
    # dielectric slabs
    d.raw(f'<rect class="soft w" x="{x0}" y="{yt + t}" width="{x1 - x0}" height="{yc - yt - t}"/>', layer="bg")
    d.raw(f'<rect class="csoft w" x="{x0}" y="{yc + t}" width="{x1 - x0}" height="{yb - yc - t}"/>', layer="bg")
    # plates
    for yp in (yt, yc, yb):
        d.raw(f'<rect class="inkf nostroke" x="{x0}" y="{yp}" width="{x1 - x0}" height="{t}"/>', layer="wires")
    _sub_label(d, (x0 + x1) / 2, (yt + yc) / 2 + 9, "ε", "1", cls="sa")
    _sub_label(d, (x0 + x1) / 2, (yc + yb) / 2 + 9, "ε", "2", cls="sc")
    # central plate to terminal a
    ym = yc + t / 2
    d.terminal_open("a", 62, ym, text="a", label_dir="left", offset=10)
    d.wire((x0, ym), (66, ym))
    d.text(112, ym - 10, "+Q", cls="tc")
    # outer plates joined on the right, terminal b
    xr = 440
    d.wire((x1, yt + t / 2), (xr, yt + t / 2), (xr, yb + t / 2), (x1, yb + t / 2))
    d.node("j", xr, ym, draw_dot=True)
    d.terminal_open("b", 486, ym, text="b", label_dir="right", offset=10)
    d.wire((xr, ym), (482, ym))
    # dimensions between plates
    d.dimension((395, yt + t), (395, yc), text="d", label_side="right", label_offset=8)
    d.dimension((395, yc + t), (395, yb), text="d", label_side="right", label_offset=8)
    d.raw('<text class="t" x="260" y="256" text-anchor="middle">área A en cada placa · entre los bornes, V<tspan class="sb" dy="3">ab</tspan><tspan dy="-3"> = V</tspan><tspan class="sb" dy="3">a</tspan><tspan dy="-3"> − V</tspan><tspan class="sb" dy="3">b</tspan></text>', layer="labels")
    return d


def p2_espira():
    d = FieldGeometryDiagram(480, 300, "Espira formada por una semicircunferencia superior de radio b, una inferior de radio a y dos tramos rectos sobre el eje x, con corriente antihoraria y centro común P")
    cx, cy = 200, 168
    b, a = 110, 55
    d.axes_2d((cx, cy), x_len=150, y_len=140, neg_x=150, neg_y=115)
    d.arc_wire((cx, cy), b, 0, 180, cls="wk", current_dir="ccw")
    d.arc_wire((cx, cy), a, 180, 360, cls="wk", current_dir="ccw", arrow_span_deg=40)
    d.line((cx + a, cy), (cx + b, cy), cls="wk")
    d.line((cx - b, cy), (cx - a, cy), cls="wk")
    pi = d._polar_svg(cx, cy, b + 30, 112)
    d.text(pi[0], pi[1] + 6, "I", cls="sa")
    # arrows on straight segments: right segment goes a -> b, left segment goes -b -> -a
    d.current_arrow((cx + a + 18, cy - 9), (cx + b - 18, cy - 9), cls="a")
    d.current_arrow((cx - b + 18, cy - 9), (cx - a - 18, cy - 9), cls="a")
    d.node("P", cx, cy, draw_dot=True)
    d.text(cx - 10, cy + 20, "P", cls="s", anchor="end")
    pb = d._polar_svg(cx, cy, b, 52)
    d.line((cx, cy), pb, cls="md")
    d.text(pb[0] - 30, pb[1] + 30, "b", cls="s")
    pa = d._polar_svg(cx, cy, a, -55)
    d.line((cx, cy), pa, cls="md")
    pam = d._polar_svg(cx, cy, a * 0.55, -55)
    d.text(pam[0] + 10, pam[1] + 4, "a", cls="s", anchor="start")
    d.text(470, 40, "ẑ sale de la hoja", cls="t", anchor="end")
    return d


def p3_alambres():
    d = FieldGeometryDiagram(500, 300, "Dos alambres horizontales infinitos separados d con corrientes opuestas I(t) y una espira cuadrada de lado d coplanar, entre y = 2d y y = 3d")
    s = 60  # px per d
    y0 = 260
    yw1, yw2 = y0, y0 - s
    xl, xr = 30, 470
    d.line((xl, yw1), (xr, yw1), cls="wk")
    d.line((xl, yw2), (xr, yw2), cls="wk")
    d.current_arrow((360, yw1 - 10), (430, yw1 - 10), text="I(t)", cls="a", label_side="top", offset=8)
    d.current_arrow((430, yw2 - 10), (360, yw2 - 10), text="I(t)", cls="a", label_side="top", offset=8)
    d.text(40, yw1 + 18, "y = 0", cls="t", anchor="start")
    d.text(40, yw2 + 18, "y = d", cls="t", anchor="start")
    # square loop from y = 2d to 3d, x from x0 to x0 + d
    lx0 = 200
    ly_bot, ly_top = y0 - 2 * s, y0 - 3 * s
    d.wire((lx0, ly_bot), (lx0 + s, ly_bot), (lx0 + s, ly_top), (lx0, ly_top), (lx0, ly_bot))
    d.text(lx0 + s / 2, (ly_bot + ly_top) / 2 + 6, "r", cls="s")
    d.dimension((lx0 + s + 16, ly_top), (lx0 + s + 16, ly_bot), text="d", label_side="right", label_offset=8)
    d.dimension((lx0, ly_top - 14), (lx0 + s, ly_top - 14), text="d", label_side="top", label_offset=8)
    d.dimension((150, yw2), (150, ly_bot), text="d", label_side="left", label_offset=8)
    d.dimension((150, yw1), (150, yw2), text="d", label_side="left", label_offset=8)
    # axes hint
    d.current_arrow((400, 70), (440, 70), cls="m")
    d.current_arrow((400, 70), (400, 30), cls="m")
    d.text(446, 75, "x", cls="s", anchor="start")
    d.text(400, 22, "y", cls="s")
    d.text(470, 110, "ẑ sale de la hoja", cls="t", anchor="end")
    return d


def p4_circuito():
    d = FieldGeometryDiagram(440, 260, "Circuito serie de una malla: fuente V(t) a la izquierda, R arriba, C1 y L en la rama derecha y C2 abajo")
    d.node("bl", 70, 210, draw_dot=False)
    d.node("tl", 70, 50, draw_dot=False)
    d.node("tr", 330, 50, draw_dot=False)
    d.node("mr", 330, 120, draw_dot=False)
    d.node("br", 330, 210, draw_dot=False)
    d.ac_source("bl", "tl", text="", label_side="left")
    d.text(48, 136, "V(t)", cls="s", anchor="end")
    d.resistor("tl", "tr", text="R", label_side="top", offset=18)
    d.capacitor("tr", "mr", text="", label_side="right")
    _sub_label(d, 352, 91, "C", "1", anchor="start")
    d.inductor("mr", "br", turns=4, r_coil=7, text="L", label_side="right", offset=22)
    d.capacitor("br", "bl", text="", label_side="bottom")
    _sub_label(d, 200, 244, "C", "2")
    d.current_arrow((90, 34), (150, 34), text="i(t)", cls="a", label_side="top", offset=6)
    return d


def figures():
    return {
        "s08-p1-placas": p1_placas(),
        "s08-p2-espira": p2_espira(),
        "s08-p3-alambres": p3_alambres(),
        "s08-p4-circuito": p4_circuito(),
    }
