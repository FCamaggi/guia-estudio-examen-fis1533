"""S7 Mock exam 7 figures. Generate with: python3 scripts/build_figures.py s07_figuras"""

import math
from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def p1_arco():
    d = FieldGeometryDiagram(520, 280, "Arco semicircular de radio R en el semiplano superior con densidad lambda0 cos theta, positiva a la derecha y negativa a la izquierda; punto P sobre el eje y a distancia a mayor que R")
    cx, cy, r = 180, 220, 110
    d.axes_2d((cx, cy), x_len=165, y_len=190, neg_x=165, x_label="x", y_label="y")
    # right half (positive charge, copper) and left half (negative charge, accent)
    d.arc_wire((cx, cy), r, 0, 90, cls="c")
    d.arc_wire((cx, cy), r, 90, 180, cls="a")
    for deg in (12, 34, 56):
        p = d._polar_svg(cx, cy, r + 14, deg)
        d.text(p[0], p[1] + 5, "+", cls="tc")
    for deg in (124, 146, 168):
        p = d._polar_svg(cx, cy, r + 14, deg)
        d.text(p[0], p[1] + 5, "−", cls="ta")
    # element dq at theta = 35 deg
    pe = d._polar_svg(cx, cy, r, 35)
    d.line((cx, cy), pe, cls="md")
    d.raw(f'<circle class="inkf" cx="{pe[0]:.1f}" cy="{pe[1]:.1f}" r="3.6"/>')
    d.text(pe[0] - 30, pe[1] + 2, "dq", cls="s", anchor="end")
    d.angle_arc((cx, cy), 0, 35, r=34, text="θ")
    pr = d._polar_svg(cx, cy, 62, 35)
    d.text(pr[0] - 4, pr[1] - 8, "R", cls="s", anchor="end")
    # point P on y axis at a > R
    py = cy - 160
    d.raw(f'<circle class="inkf" cx="{cx}" cy="{py}" r="4"/>')
    d.text(cx + 10, py + 5, "P", cls="s", anchor="start")
    d.dimension((cx - 24, cy), (cx - 24, py), text="a", label_side="left", label_offset=8)
    d.text(cx + 8, cy + 18, "O", cls="s", anchor="start")
    x0 = 372
    d.text(x0, 70, "λ(θ) = λ₀ cos θ", cls="s", anchor="start")
    d.text(x0, 100, "0 ≤ θ ≤ π", cls="t", anchor="start")
    d.text(x0, 128, "θ < π/2: carga +", cls="tc", anchor="start")
    d.text(x0, 152, "θ > π/2: carga −", cls="ta", anchor="start")
    d.text(x0, 180, "a > R", cls="t", anchor="start")
    return d


def p2_circuitos():
    d = FieldGeometryDiagram(660, 300, "(a) Circuito con fuentes de 12 V y 5 V y resistencias de 4, 3, 2 y 2 ohm, con las corrientes de referencia I1 a I5. (b) Circuito RC con interruptor de dos posiciones")
    # ---- (a) Kirchhoff network ----
    xl, x1, x2, xr = 40, 150, 260, 345
    yt, yb = 40, 220
    d.wire((xl, yt), (xr, yt))
    d.node("A1", x1, yt, draw_dot=True)
    d.node("A2", x2, yt, draw_dot=True)
    d.battery((xl, 105), (xl, 145), text="", positive_at="p1", label_side="right")
    d.wire((xl, yt), (xl, 105))
    d.wire((xl, 145), (xl, yb))
    _sub_label(d, xl + 10, 160, "V", "1", anchor="start")
    d.text(xl + 30, 160, "= 12 V", cls="t", anchor="start")
    # R1 vertical, top rail -> node B
    d.wire((x1, yt), (x1, 80))
    d.resistor((x1, 80), (x1, 140))
    d.wire((x1, 140), (x1, yb))
    _sub_label(d, x1 - 14, 108, "R", "1", anchor="end")
    d.text(x1 - 14, 126, "4 Ω", cls="t", anchor="end")
    # R2 bottom left, R3 bottom middle
    d.wire((xl, yb), (70, yb))
    d.resistor((70, yb), (120, yb))
    d.wire((120, yb), (x1, yb))
    _sub_label(d, 95, yb - 14, "R", "2", anchor="end")
    d.text(99, yb - 14, "3 Ω", cls="t", anchor="start")
    d.wire((x1, yb), (180, yb))
    d.resistor((180, yb), (230, yb))
    d.wire((230, yb), (x2, yb))
    _sub_label(d, 205, yb - 14, "R", "3", anchor="end")
    d.text(209, yb - 14, "2 Ω", cls="t", anchor="start")
    d.node("B", x1, yb, text="B", label_dir="bottom", offset=4)
    d.node("C", x2, yb, text="C", label_dir="bottom", offset=4)
    # V2 vertical, + on top
    d.wire((x2, yt), (x2, 100))
    d.battery((x2, 100), (x2, 140), text="", positive_at="p1", label_side="right")
    d.wire((x2, 140), (x2, yb))
    _sub_label(d, x2 + 10, 160, "V", "2", anchor="start")
    d.text(x2 + 30, 160, "= 5 V", cls="t", anchor="start")
    # R4 right
    d.wire((xr, yt), (xr, 80))
    d.resistor((xr, 80), (xr, 140))
    d.wire((xr, 140), (xr, yb))
    d.wire((x2, yb), (xr, yb))
    _sub_label(d, xr - 12, 72, "R", "4", anchor="end")
    d.text(xr - 12, 90, "2 Ω", cls="t", anchor="end")
    d.text(x1 + 10, yt - 10, "A", cls="s", anchor="start")
    # reference current arrows
    d.current_arrow((x1 + 14, 150), (x1 + 14, 190), cls="a")
    _sub_label(d, x1 + 20, 178, "I", "1", cls="sa", anchor="start")
    d.current_arrow((118, yb + 18), (78, yb + 18), cls="a")
    _sub_label(d, 98, yb + 40, "I", "2", cls="sa")
    d.current_arrow((186, yb + 18), (226, yb + 18), cls="a")
    _sub_label(d, 206, yb + 40, "I", "3", cls="sa")
    d.current_arrow((xr + 14, 150), (xr + 14, 190), cls="a")
    _sub_label(d, xr + 22, 178, "I", "4", cls="sa", anchor="start")
    d.current_arrow((x2 + 14, 205), (x2 + 14, 175), cls="a")
    _sub_label(d, x2 + 20, 198, "I", "5", cls="sa", anchor="start")
    d.text(195, 292, "(a) red de dos fuentes", cls="t")
    # ---- (b) RC with SPDT switch ----
    bx0, bx1, by0, by1 = 440, 620, 60, 220
    d.battery((bx0, 120), (bx0, 160), text="", positive_at="p1", label_side="right")
    d.wire((bx0, 120), (bx0, by0), (500, by0))
    d.wire((bx0, 160), (bx0, by1), (bx1, by1))
    d.text(bx0 + 22, 140, "ε", cls="s", anchor="start")
    d.text(bx0 + 22, 160, "12 V", cls="t", anchor="start")
    d.node("s1", 500, by0, draw_dot=True)
    d.node("sp", 545, by0, draw_dot=True)
    d.node("s2", 520, 100, draw_dot=True)
    d.raw('<line class="w" x1="545" y1="60" x2="506" y2="44"/>')
    d.text(560, by0 - 14, "S", cls="s")
    d.text(496, by0 + 18, "1", cls="t")
    d.text(508, 116, "2", cls="t")
    d.wire("s2", (520, by1))
    d.wire("sp", (bx1, by0))
    d.resistor((bx1, by0), (bx1, 130))
    d.text(bx1 - 16, 100, "R = 2,0 kΩ", cls="t", anchor="end")
    d.capacitor((bx1, 150), (bx1, 200))
    d.wire((bx1, 130), (bx1, 150))
    d.wire((bx1, 200), (bx1, by1))
    d.text(bx1 - 22, 180, "C = 500 μF", cls="t", anchor="end")
    d.raw(f'<circle class="inkf" cx="520" cy="{by1}" r="3.6"/>')
    d.text(530, 292, "(b) carga (1) y descarga (2)", cls="t")
    return d


def p3_espira():
    d = FieldGeometryDiagram(520, 300, "Espira rectangular con un lado de largo b sobre el eje z, donde está la resistencia R, y el otro lado de largo a; en t = 0 está en el plano yz. Campo uniforme B en la dirección x; la espira gira en torno al eje z con velocidad angular omega")
    ox, oy = 170, 195
    # axes: x down-left (215 deg), y right, z up; longer than the loop sides
    from svg_primitives import arrow
    px = d._polar_svg(ox, oy, 115, 215)
    for (ex, ey), lbl, off in ((px, "x", (-10, 14)), ((ox + 205, oy), "y", (12, 5)), ((ox, oy - 170), "z", (-12, 4))):
        d.raw(arrow(ox, oy, ex, ey, line_cls="m", head_cls="mf", head_len=6, head_w=3))
        d.text(ex + off[0], ey + off[1], lbl, cls="s")
    # loop at t = 0 in the yz plane: bottom side along y (length a), side on z axis (length b)
    ay, bz = 135, 105
    far_b = (ox + ay, oy)
    far_t = (ox + ay, oy - bz)
    near_t = (ox, oy - bz)
    d.layers["bg"].append(
        f'<polygon class="soft nostroke" points="{ox},{oy} {far_b[0]},{far_b[1]} {far_t[0]},{far_t[1]} {near_t[0]},{near_t[1]}"/>'
    )
    d.wire((ox, oy), far_b, far_t, near_t, (ox, oy - 78))
    d.resistor((ox, oy - 78), (ox, oy - 26))
    d.wire((ox, oy - 26), (ox, oy))
    d.text(ox - 16, oy - 46, "R", cls="s", anchor="end")
    d.dimension((ox, oy + 20), (far_b[0], oy + 20), text="a", label_side="bottom", label_offset=10)
    d.dimension((far_b[0] + 16, oy), (far_t[0] + 16, far_t[1]), text="b", label_side="right", label_offset=8)
    # uniform B along x (down-left in the projection)
    for (bx, by) in ((430, 40), (475, 105), (500, 180)):
        e = d._polar_svg(bx, by, 62, 215)
        d.current_arrow((bx, by), e, cls="c")
    d.text(448, 30, "B⃗", cls="sc", anchor="start")
    # rotation about z (counterclockwise seen from +z)
    zc = oy - 140
    d.raw(f'<ellipse class="m" cx="{ox}" cy="{zc}" rx="30" ry="9"/>', layer="overlay")
    d.current_arrow((ox + 4, zc + 9), (ox + 16, zc + 8), cls="m")
    d.text(ox + 40, zc + 5, "ω", cls="s", anchor="start")
    d.text(ox + 8, oy + 16, "O", cls="s", anchor="start")
    d.text(510, 292, "t = 0: espira en el plano yz", cls="t", anchor="end")
    return d


def p4_toroide_rl():
    d = FieldGeometryDiagram(660, 280, "Toroide de N vueltas con sección rectangular de radios a y b y altura h, y circuito RL formado por una fuente, un interruptor, una resistencia y el toroide")
    cx, cy = 115, 125
    d.toroid_2d((cx, cy), r_in=40, r_out=86, turns=14)
    for deg, r, t, lr in ((200, 40, "a", 22), (25, 86, "b", 64)):
        ex, ey = cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))
        d.raw(f'<line class="md" x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}"/>', layer="overlay")
        lx, ly = cx + lr * math.cos(math.radians(deg)), cy - lr * math.sin(math.radians(deg))
        d.text(lx, ly - 6, t, cls="s")
    d.text(cx, 262, "Vista superior (N vueltas)", cls="t")
    # cross-section
    x0, y0 = 250, 70
    xa, xb = x0 + 40, x0 + 120
    d.line((x0, y0 + 120), (x0, y0 - 24), cls="md")
    d.text(x0, y0 - 32, "eje", cls="t")
    d.raw(f'<rect class="soft w" x="{xa}" y="{y0}" width="{xb - xa}" height="100"/>', layer="bg")
    xr = xa + 34
    d.raw(f'<rect class="csoft c" x="{xr}" y="{y0}" width="10" height="100"/>', layer="overlay")
    d.text(xr + 5, y0 - 8, "ds", cls="sc")
    d.dimension((x0, y0 + 118), (xa, y0 + 118), text="a", label_side="bottom")
    d.dimension((x0, y0 + 142), (xb, y0 + 142), text="b", label_side="bottom")
    d.dimension((xb + 14, y0), (xb + 14, y0 + 100), text="h", label_side="right")
    d.text((x0 + xb) / 2, 262, "Sección transversal", cls="t")
    # RL circuit with the toroid as L
    lx0, lx1, ly0, ly1 = 470, 625, 60, 200
    d.battery((lx0, 110), (lx0, 150), text="", positive_at="p1", label_side="right")
    d.text(lx0 + 16, 136, "ε", cls="s", anchor="start")
    d.wire((lx0, 110), (lx0, ly0), (495, ly0))
    d.node("k1", 495, ly0, draw_dot=True)
    d.node("k2", 530, ly0, draw_dot=True)
    d.raw('<line class="w" x1="495" y1="60" x2="527" y2="42"/>')
    d.text(512, 32, "S (t = 0)", cls="t")
    d.wire("k2", (545, ly0))
    d.resistor((545, ly0), (lx1, ly0), text="R", label_side="top", offset=16)
    d.inductor((lx1, ly0), (lx1, ly1), turns=4, r_coil=7, text="L", label_side="right", offset=18)
    d.wire((lx1, ly1), (lx0, ly1), (lx0, 150))
    d.current_arrow((575, ly1 + 16), (525, ly1 + 16), text="I(t)", cls="a", label_side="bottom", offset=12)
    d.text(548, 262, "Circuito RL (L = toroide)", cls="t")
    return d


def figures():
    return {
        "s07-p1-arco": p1_arco(),
        "s07-p2-circuitos": p2_circuitos(),
        "s07-p3-espira": p3_espira(),
        "s07-p4-toroide-rl": p4_toroide_rl(),
    }
