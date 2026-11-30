"""S12 Mock exam 12 figures. Generate with: python3 scripts/build_figures.py s12_figuras"""

import math
from svg_primitives import FieldGeometryDiagram, arrow


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle", post=""):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    post_span = f'<tspan dy="-3.5">{post}</tspan>' if post else ""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan>{post_span}</text>',
        layer="labels",
    )


def _ring_path(cx, cy, rx_o, ry_o, rx_i, ry_i):
    """Elliptical annulus (outer minus inner) as one even-odd path."""
    return (
        f"M {cx - rx_o:g} {cy:g} A {rx_o:g} {ry_o:g} 0 1 0 {cx + rx_o:g} {cy:g} "
        f"A {rx_o:g} {ry_o:g} 0 1 0 {cx - rx_o:g} {cy:g} Z "
        f"M {cx - rx_i:g} {cy:g} A {rx_i:g} {ry_i:g} 0 1 1 {cx + rx_i:g} {cy:g} "
        f"A {rx_i:g} {ry_i:g} 0 1 1 {cx - rx_i:g} {cy:g} Z"
    )


def p1_anillo():
    d = FieldGeometryDiagram(560, 290, "Corona circular plana de radios a y 2a con densidad sigma0 a sobre r, en perspectiva con el eje z, y vista superior")
    # --- perspective view ---
    cx, cy = 150, 215
    rxo, ryo, rxi, ryi = 112, 38, 56, 19
    d.raw(f'<path class="csoft w" fill-rule="evenodd" d="{_ring_path(cx, cy, rxo, ryo, rxi, ryi)}"/>', layer="bg")
    # z axis (hidden part dashed inside the hole)
    d.line((cx, cy + 30), (cx, cy), cls="md")
    d.raw(arrow(cx, cy, cx, 28, line_cls="m", head_cls="mf", head_len=7, head_w=3.5), layer="overlay")
    d.text(cx + 10, 34, "z", cls="s", anchor="start")
    # in-plane axes
    d.raw(arrow(cx, cy, cx + rxo + 30, cy, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.text(cx + rxo + 40, cy + 5, "y", cls="s")
    px_ = (cx - 52, cy + 44)
    d.raw(arrow(cx, cy, px_[0], px_[1], line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.text(px_[0] - 10, px_[1] + 8, "x", cls="s")
    # radii on the near side
    d.text(cx + rxi / 2 + 4, cy - 6, "a", cls="s")
    d.text(cx + rxo - 16, cy - 8, "2a", cls="s")
    d.text(cx - rxo - 6, cy - 14, "σ(r)", cls="sc", anchor="end")
    # point P at height z with dipole, electron at small h
    yP = 78
    d.raw(f'<circle class="inkf" cx="{cx}" cy="{yP}" r="3.4"/>', layer="overlay")
    d.text(cx - 10, yP + 5, "P", cls="s", anchor="end")
    # dipole at P, tilted by theta from +z
    th = math.radians(35)
    lp = 44
    tip = (cx + lp * math.sin(th), yP - lp * math.cos(th))
    d.raw(arrow(cx, yP, tip[0], tip[1], line_cls="c", head_cls="cf"), layer="overlay")
    d.text(tip[0] + 8, tip[1] + 4, "p⃗", cls="sc", anchor="start")
    d.angle_arc((cx, yP), 90, 90 - 35, r=26, text="")
    d.text(cx + 9, yP - 30, "θ", cls="s", anchor="start")
    # electron near the centre
    ye = 150
    d.point_charge((cx, ye), sign="-", r=7)
    d.text(cx + 12, ye + 5, "−e", cls="sa", anchor="start")
    # dimension for z (left of axis)
    d.dimension((cx - 34, cy), (cx - 34, yP), text="z", label_side="left", label_offset=10)
    # --- top view ---
    tx, ty = 445, 150
    ro, ri = 82, 41
    d.raw(f'<path class="csoft w" fill-rule="evenodd" d="{_ring_path(tx, ty, ro, ro, ri, ri)}"/>', layer="bg")
    pa = d._polar_svg(tx, ty, ri, 135)
    d.line((tx, ty), pa, cls="m")
    d.text(pa[0] + 2, pa[1] - 4, "a", cls="s", anchor="end")
    pb = d._polar_svg(tx, ty, ro, 20)
    d.line((tx, ty), pb, cls="m")
    d.text(pb[0] - 26, pb[1] - 6, "2a", cls="s")
    d.raw(f'<circle class="inkf" cx="{tx}" cy="{ty}" r="2.4"/>', layer="overlay")
    d.text(tx, 44, "Vista superior", cls="tb")
    d.text(tx, 266, "σ(r) = σ₀a/r,  a < r < 2a", cls="tc")
    return d


def p2_franja():
    d = FieldGeometryDiagram(560, 290, "Protón acelerado por una diferencia de potencial que entra a una franja de ancho L con campo magnético uniforme saliendo de la hoja")
    x0, x1 = 230, 380
    ytop, ybot = 30, 250
    d.raw(f'<rect class="soft nostroke" x="{x0}" y="{ytop}" width="{x1 - x0}" height="{ybot - ytop}"/>', layer="bg")
    d.field_region(x0 + 15, ytop + 15, x1 - 15, ybot - 10, step=30, direction="out")
    d.line((x0, ytop), (x0, ybot), cls="md")
    d.line((x1, ytop), (x1, ybot), cls="md")
    yin = 80
    # accelerating plates
    d.line((60, yin - 34), (60, yin + 34), cls="wk")
    d.line((120, yin - 34), (120, yin - 7), cls="wk")
    d.line((120, yin + 7), (120, yin + 34), cls="wk")
    d.text(60, yin - 42, "+", cls="tb")
    d.text(120, yin - 42, "−", cls="tb")
    d.text(90, yin + 56, "ΔV", cls="s")
    d.point_charge((84, yin), sign="+", r=6)
    d.text(90, yin + 76, "(parte del reposo)", cls="t")
    # straight path to the strip
    d.line((120, yin), (x0, yin), cls="a")
    d.raw(arrow(140, yin - 16, 196, yin - 16, line_cls="a", head_cls="af"), layer="overlay")
    d.text(168, yin - 24, "v⃗", cls="sa")
    # case R < L: semicircle (dashed copper)
    rs = 62
    d.raw(f'<path class="cd" d="M {x0} {yin} A {rs} {rs} 0 0 1 {x0} {yin + 2 * rs}"/>', layer="wires")
    d.raw(arrow(x0 - 2, yin + 2 * rs, x0 - 40, yin + 2 * rs, line_cls="cd", head_cls="cf"), layer="overlay")
    d.text(x0 - 44, yin + 2 * rs + 20, "R < L", cls="tc")
    # case R > L: arc of radius 2L leaving at 30 degrees
    rl = 2 * (x1 - x0)
    cyc = yin + rl
    ex, ey = x1, cyc - rl * math.cos(math.radians(30))
    d.raw(f'<path class="a" d="M {x0} {yin} A {rl} {rl} 0 0 1 {ex:.1f} {ey:.1f}"/>', layer="wires")
    ux, uy = math.cos(math.radians(30)), math.sin(math.radians(30))
    d.raw(arrow(ex, ey, ex + 60 * ux, ey + 60 * uy, line_cls="a", head_cls="af"), layer="overlay")
    d.text(ex + 64 * ux + 4, ey + 64 * uy + 18, "R > L", cls="ta", anchor="start")
    # axes at entry point
    d.raw(f'<circle class="inkf" cx="{x0}" cy="{yin}" r="3"/>', layer="overlay")
    d.text(x0 - 6, yin - 8, "O", cls="s", anchor="end")
    d.raw(arrow(60, 240, 110, 240, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.raw(arrow(60, 240, 60, 190, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.text(120, 245, "x", cls="s")
    d.text(60, 182, "y", cls="s")
    d.text(60, 270, "z ⊙", cls="s")
    d.dimension((x0, ybot + 14), (x1, ybot + 14), text="L", label_side="bottom", label_offset=10)
    d.text((x0 + x1) / 2, 22, "B⃗ ⊙ uniforme", cls="sc")
    return d


def p3_espiras():
    d = FieldGeometryDiagram(560, 270, "Espira grande de radio R con corriente I que se mueve con velocidad v a lo largo del eje z hacia una espira pequeña coaxial fija de radio r")
    yax = 140
    d.raw(arrow(30, yax, 535, yax, line_cls="m", head_cls="mf", head_len=7, head_w=3.5), layer="overlay")
    d.text(540, yax + 18, "z", cls="s")
    # big loop (left), drawn as a tall ellipse
    bx, rxb, ryb = 170, 30, 92
    d.raw(f'<ellipse class="wk nofill" cx="{bx}" cy="{yax}" rx="{rxb}" ry="{ryb}"/>', layer="wires")
    # current arrow on the near (left) arc, pointing down
    d.raw(arrow(bx - rxb - 12, yax - 22, bx - rxb - 12, yax + 22, line_cls="a", head_cls="af"), layer="overlay")
    d.text(bx - rxb - 22, yax + 5, "I", cls="sa", anchor="end")
    d.line((bx, yax), (bx, yax - ryb), cls="md")
    d.text(bx + 8, yax - ryb / 2, "R", cls="s", anchor="start")
    d.raw(arrow(bx + 10, yax + ryb + 18, bx + 70, yax + ryb + 18, line_cls="c", head_cls="cf"), layer="overlay")
    d.text(bx + 80, yax + ryb + 23, "v⃗", cls="sc", anchor="start")
    # small loop (right), fixed at z = 0
    sx, rxs, rys = 400, 7, 22
    d.raw(f'<ellipse class="w nofill" cx="{sx}" cy="{yax}" rx="{rxs}" ry="{rys}"/>', layer="wires")
    d.raw(arrow(sx - rxs - 8, yax - 10, sx - rxs - 8, yax + 12, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.text(sx - rxs - 14, yax - 14, "dℓ⃗", cls="s", anchor="end")
    d.text(sx + 14, yax - rys - 6, "r", cls="s", anchor="start")
    d.text(sx, yax + rys + 36, "z = 0 (fija)", cls="t")
    d.raw(arrow(sx + 14, yax + 26, sx + 58, yax + 26, line_cls="a", head_cls="af"), layer="overlay")
    d.text(sx + 64, yax + 31, "n̂", cls="sa", anchor="start")
    # distance d(t)
    d.dimension((bx, 30), (sx, 30), text="d(t)", label_side="top", label_offset=8)
    d.line((bx, 34), (bx, yax - ryb - 2), cls="md")
    d.line((sx, 34), (sx, yax - rys - 26), cls="md")
    d.text(bx, yax + ryb + 48, "espira grande (radio R, corriente I)", cls="t")
    return d


def p4_circuito():
    d = FieldGeometryDiagram(560, 270, "Batería con R1 en serie, R2 en paralelo con un inductor L conmutado por un interruptor de dos posiciones hacia un condensador C")
    yt, yb = 60, 220
    d.node("bt", 60, yt, draw_dot=False)
    d.node("bb", 60, yb, draw_dot=False)
    d.node("A", 200, yt, draw_dot=True)
    d.node("A2", 200, yb, draw_dot=True)
    d.battery("bb", "bt", text="ℰ", positive_at="p2", label_side="left", offset=26)
    d.resistor("bt", "A", text="", label_side="top")
    _sub_label(d, 130, yt - 20, "R", "1")
    d.resistor("A", "A2", text="", label_side="right")
    _sub_label(d, 222, (yt + yb) / 2 + 5, "R", "2", anchor="start")
    # switch terminals
    xa, xp, xb, xc = 290, 330, 370, 470
    d.wire("A", (xa, yt))
    d.raw(f'<circle class="w paperf" cx="{xa}" cy="{yt}" r="4"/>', layer="overlay")
    d.raw(f'<circle class="w paperf" cx="{xb}" cy="{yt}" r="4"/>', layer="overlay")
    d.text(xa, yt - 12, "a", cls="s")
    d.text(xb, yt - 12, "b", cls="s")
    ypv = 100
    d.raw(f'<circle class="inkf" cx="{xp}" cy="{ypv}" r="3.6"/>', layer="overlay")
    d.line((xp, ypv), (xa + 3, yt + 4), cls="md")
    d.line((xp, ypv), (xb - 3, yt + 4), cls="md")
    d.text(xp, ypv - 22, "S", cls="s")
    # inductor from pivot down
    d.inductor((xp, ypv), (xp, yb), turns=5, r_coil=7, text="L", label_side="right", offset=18)
    # capacitor branch
    d.wire((xb, yt), (xc, yt))
    d.capacitor((xc, yt), (xc, yb), text="C", label_side="right", offset=22)
    d.wire("bb", "A2", (xp, yb), (xc, yb))
    d.raw(f'<circle class="inkf" cx="{xp}" cy="{yb}" r="3.6"/>', layer="overlay")
    d.current_arrow((xp - 22, 150), (xp - 22, 190), text="", cls="a")
    _sub_label(d, xp - 30, 176, "i", "L", cls="sa", anchor="end")
    d.text(280, 258, "S: N (t < 0) → a (t = 0) → b (t = t₁)", cls="t")
    return d


def figures():
    return {
        "s12-p1-anillo": p1_anillo(),
        "s12-p2-franja": p2_franja(),
        "s12-p3-espiras": p3_espiras(),
        "s12-p4-circuito": p4_circuito(),
    }
