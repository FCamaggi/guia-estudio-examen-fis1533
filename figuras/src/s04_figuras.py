"""S4 Mock exam 4 figures. Generate with: python3 scripts/build_figures.py s04_figuras"""

from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def _graded(d, cx, cy, rx, ry, steps=6):
    """Stack of translucent copper ellipses: darker at the center (sigma decreasing with r)."""
    for i in range(steps):
        f = 1.0 - i / steps
        d.raw(
            f'<ellipse class="cf nostroke" opacity="0.13" cx="{cx:g}" cy="{cy:g}" rx="{rx * f:.1f}" ry="{ry * f:.1f}"/>',
            layer="bg",
        )
    d.raw(f'<ellipse class="w nofill" cx="{cx:g}" cy="{cy:g}" rx="{rx:g}" ry="{ry:g}"/>', layer="wires")


def p1_disco():
    d = FieldGeometryDiagram(540, 270, "Disco delgado de radio R con densidad que decrece hacia el borde y carga −e sobre su eje a altura h; a la derecha, vista superior")
    cx, cy, rx, ry = 150, 205, 105, 32
    _graded(d, cx, cy, rx, ry)
    # axes
    d.current_arrow((cx, cy), (cx, 22), cls="m")
    d.text(cx + 10, 30, "z", cls="s", anchor="start")
    d.current_arrow((cx, cy), (cx + 128, cy + 14), cls="m")
    d.text(cx + 134, cy + 24, "y", cls="s", anchor="start")
    d.current_arrow((cx, cy), (cx - 86, cy + 44), cls="m")
    d.text(cx - 92, cy + 58, "x", cls="s", anchor="end")
    # radius
    d.line((cx, cy), (cx + rx * 0.62, cy - ry * 0.78), cls="md")
    d.text(cx + 34, cy - 26, "R", cls="s")
    # charge on the axis
    py = 88
    d.point_charge((cx, py), sign="-", r=9)
    d.text(cx + 16, py + 5, "q = −e", cls="sa", anchor="start")
    d.dimension((cx - 30, py), (cx - 30, cy), text="h", label_side="left", label_offset=10)
    d.text(cx, 262, "perspectiva", cls="t")
    # top view
    tx, ty, tr = 425, 142, 76
    _graded(d, tx, ty, tr, tr)
    d.current_arrow((tx - tr - 14, ty), (tx + tr + 18, ty), cls="m")
    d.text(tx + tr + 20, ty + 16, "x", cls="s", anchor="start")
    d.current_arrow((tx, ty + tr + 14), (tx, ty - tr - 18), cls="m")
    d.text(tx + 8, ty - tr - 8, "y", cls="s", anchor="start")
    d.text(tx, 252, "vista superior", cls="t")
    d.text(tx, 26, "σ(r) = σ₀(1 − r²/R²)", cls="tc")
    return d


def p2_alambre():
    d = FieldGeometryDiagram(480, 285, "Alambre semi-infinito sobre el semieje z positivo con corriente I hacia el origen que se reparte radialmente en el plano z = 0; lazo C de radio s a altura z y protón con velocidad hacia arriba en P")
    ox, oy = 215, 222
    d.raw('<path class="soft w" d="M 40 252 L 320 252 L 400 192 L 120 192 Z"/>', layer="bg")
    d.raw(f'<line class="wk" x1="{ox}" y1="{oy}" x2="{ox}" y2="26"/>', layer="overlay")
    d.current_arrow((ox - 12, 34), (ox - 12, 76), text="I", cls="a", label_side="left", offset=8)
    for dx, dy in ((78, 0), (-78, 0), (52, -20), (-52, 20), (40, 22), (-40, -22)):
        d.current_arrow((ox + dx * 0.28, oy + dy * 0.28), (ox + dx, oy + dy), cls="a")
    d.text(ox - 92, oy + 5, "I", cls="sa", anchor="end")
    zc = 112
    d.raw(f'<ellipse class="c nofill" stroke-dasharray="5 4" cx="{ox}" cy="{zc}" rx="72" ry="22"/>', layer="overlay")
    d.node("P", ox + 72, zc, text="", draw_dot=True)
    d.text(ox + 82, zc + 18, "P (+e)", cls="s", anchor="start")
    d.current_arrow((ox + 72, zc), (ox + 72, zc - 44), text="v⃗", cls="c", label_side="right", offset=10)
    d.line((ox, zc), (ox + 72, zc), cls="md")
    d.text(ox + 36, zc - 5, "s", cls="s")
    d.text(ox - 82, zc - 8, "C", cls="sc", anchor="end")
    d.dimension((ox + 150, zc), (ox + 150, oy), text="z", label_side="right")
    d.text(ox + 10, 22, "z", cls="s", anchor="start")
    d.node("O", ox, oy, text="O", label_dir="bottom", offset=4)
    d.text(70, 244, "z = 0", cls="t", anchor="start")
    return d


def p3_espira():
    d = FieldGeometryDiagram(480, 290, "Alambre horizontal infinito con corriente hacia la izquierda y espira cuadrada coplanar sobre él que se aleja hacia arriba")
    yw = 252
    d.field_region(30, 20, 450, 225, step=30, direction="in")
    d.line((15, yw), (465, yw), cls="wk")
    d.current_arrow((300, yw + 16), (220, yw + 16), text="I", cls="a", label_side="bottom", offset=10)
    x0, x1, y0, y1 = 180, 300, 72, 192
    d.raw(f'<rect class="paperf nostroke" x="{x0 + 3}" y="{y0 + 3}" width="{x1 - x0 - 6}" height="{y1 - y0 - 6}" opacity="0.55"/>', layer="bg")
    d.wire((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))
    d.dimension((x0 - 22, y1), (x0 - 22, yw), text="r", label_side="left", label_offset=10)
    d.dimension((x0 - 22, y0), (x0 - 22, y1), text="a", label_side="left", label_offset=10)
    d.dimension((x0, y0 - 16), (x1, y0 - 16), text="a", label_side="top", label_offset=8)
    d.current_arrow((345, 165), (345, 100), text="v⃗", cls="c", label_side="right", offset=10)
    d.text(240, 138, "R, m", cls="s")
    d.text(445, 16, "B⃗ ⊗ sobre el alambre", cls="sc", anchor="end")
    return d


def p4_red():
    d = FieldGeometryDiagram(560, 240, "Red con dos terminales: rama central con una resistencia R y rama exterior con interruptor S, resistencia R, inductor L y condensador C en serie")
    xt, xc, xr = 60, 170, 430
    yt, yb = 60, 210
    d.terminal_open("T1", xt, yt, text="a", label_dir="left")
    d.terminal_open("T2", xt, yb, text="b", label_dir="left")
    d.node("A", xc, yt, draw_dot=True)
    d.node("B", xc, yb, draw_dot=True)
    d.wire("T1", "A")
    d.wire("T2", "B")
    d.resistor("A", "B", text="R", label_side="left", offset=20)
    # outer branch with switch
    d.node("s1", 205, yt, draw_dot=True)
    d.node("s2", 245, yt, draw_dot=True)
    d.wire("A", "s1")
    d.switch_spdt("s1", (239, 38), text="S", label_offset=(18, -30))
    d.resistor("s2", (xr, yt), text="R", label_side="top", offset=18)
    d.node("TR", xr, yt, draw_dot=False)
    d.node("M", xr, 135, draw_dot=False)
    d.node("BR", xr, yb, draw_dot=False)
    d.inductor("TR", "M", turns=4, r_coil=7, text="L", label_side="right", offset=20)
    d.capacitor("M", "BR", text="C", label_side="right", offset=22)
    d.wire("BR", "B")
    d.text(xr - 22, 168, "+q", cls="tc", anchor="end")
    d.text(xr - 22, 200, "−q", cls="ta", anchor="end")
    d.current_arrow((360, yt + 18), (300, yt + 18), text="i", cls="a", label_side="bottom", offset=14)
    d.text(xt - 6, 132, "U(t)", cls="s", anchor="start")
    d.text(xt - 6, 150, "(parte b)", cls="t", anchor="start")
    return d


def figures():
    return {
        "s04-p1-disco": p1_disco(),
        "s04-p2-alambre": p2_alambre(),
        "s04-p3-espira": p3_espira(),
        "s04-p4-red": p4_red(),
    }
