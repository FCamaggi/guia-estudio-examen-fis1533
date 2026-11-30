"""S9 Mock exam 9 figures. Generate with: python3 scripts/build_figures.py s09_figuras"""

import math
from svg_primitives import FieldGeometryDiagram, arrow, field_dot


def _sub_label(d, x, y, base, sub, cls="s", anchor="start"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def _dots_in_rect(d, x0, y0, x1, y1, step=34):
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            d.raw(field_dot(x, y), layer="bg")
            x += step
        y += step


def _dots_in_circle(d, cx, cy, r, step=28, margin=9, skip=None):
    y = cy - r
    while y <= cy + r:
        x = cx - r
        while x <= cx + r:
            inside = (x - cx) ** 2 + (y - cy) ** 2 <= (r - margin) ** 2
            if inside and not (skip and skip(x, y)):
                d.raw(field_dot(x, y), layer="bg")
            x += step
        y += step


def p1_cubo():
    d = FieldGeometryDiagram(
        600, 300,
        "Cubo de arista a con ocho cargas en los vértices y el origen en su centro; la carga Q3 del vértice inferior delantero derecho aparece marcada",
    )
    cx, cy, s = 200, 165, 150
    ox, oy = s * 0.42, -s * 0.30  # oblique vector toward the back face (-i direction)
    # front face (x = +a/2) and back face (x = -a/2)
    fbl, fbr = (cx - s / 2, cy + s / 2), (cx + s / 2, cy + s / 2)
    ftr, ftl = (cx + s / 2, cy - s / 2), (cx - s / 2, cy - s / 2)
    bbl, bbr = (fbl[0] + ox, fbl[1] + oy), (fbr[0] + ox, fbr[1] + oy)
    btr, btl = (ftr[0] + ox, ftr[1] + oy), (ftl[0] + ox, ftl[1] + oy)
    for pa, pb in [(fbl, bbl), (bbl, bbr), (bbl, btl)]:
        d.line(pa, pb, cls="md")
    for pa, pb in [(fbl, fbr), (fbr, ftr), (ftr, ftl), (ftl, fbl), (ftl, btl), (ftr, btr), (fbr, bbr), (btl, btr), (btr, bbr)]:
        d.line(pa, pb, cls="w")
    # axes from the cube centre: i toward the viewer (down-left), j right, k up
    o = (cx + ox / 2, cy + oy / 2)
    d.raw(arrow(o[0], o[1], o[0] - 32, o[1] + 23, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.raw(arrow(o[0], o[1], o[0] + 52, o[1], line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.raw(arrow(o[0], o[1], o[0], o[1] - 50, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.text(o[0] - 36, o[1] + 14, "î", cls="s", anchor="end")
    d.text(o[0] + 62, o[1] + 5, "ĵ", cls="s")
    d.text(o[0] + 9, o[1] - 34, "k̂", cls="s", anchor="start")
    d.raw(f'<circle class="inkf" cx="{o[0]:.1f}" cy="{o[1]:.1f}" r="2.6"/>', layer="overlay")
    d.text(o[0] - 7, o[1] - 6, "O", cls="s", anchor="end")
    # vertex charges: (point, subscript, label dx, dy, anchor, sign)
    verts = [
        (bbl, "1", -12, -6, "end", "+"),
        (fbl, "2", -12, 16, "end", "+"),
        (fbr, "3", 12, 18, "start", "-"),
        (bbr, "4", 12, 6, "start", "+"),
        (btl, "5", -12, -6, "end", "+"),
        (ftl, "6", -12, 2, "end", "+"),
        (ftr, "7", 10, 18, "start", "+"),
        (btr, "8", 12, -6, "start", "+"),
    ]
    for pt, sub, dx, dy, anc, sgn in verts:
        if sgn == "-":
            d.raw(f'<circle class="soft a" cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="7"/>', layer="overlay")
        else:
            d.raw(f'<circle class="csoft c" cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="6"/>', layer="overlay")
        _sub_label(d, pt[0] + dx, pt[1] + dy, "Q", sub, cls="sa" if sgn == "-" else "s", anchor=anc)
    d.dimension((fbl[0], fbl[1] + 22), (fbr[0], fbr[1] + 22), text="a", label_side="bottom", label_offset=10)
    x0 = 396
    d.text(x0, 62, "vértices en (±a/2, ±a/2, ±a/2)", cls="t", anchor="start")
    d.text(x0, 92, "a), b): las ocho iguales a Q", cls="t", anchor="start")
    d.text(x0, 122, "c), d): Q₃ → −Q", cls="ta", anchor="start")
    d.text(x0, 140, "(las otras siete, +Q)", cls="t", anchor="start")
    d.text(x0, 176, "î sale hacia la cara", cls="t", anchor="start")
    d.text(x0, 194, "delantera (Q₂ Q₃ Q₆ Q₇)", cls="t", anchor="start")
    return d


def p2_espectrometro():
    d = FieldGeometryDiagram(
        560, 350,
        "Iones de hidrógeno ligero H y pesado D acelerados desde el reposo por una diferencia de potencial, que entran por una rendija a una región con campo magnético saliente y describen semicircunferencias hacia arriba hasta un detector",
    )
    ys = 268  # beam line
    xs = 250  # slit wall x = 0
    # accelerating grids
    for xg, lab in ((40, "reposo"), (100, "")):
        d.line((xg, ys - 34), (xg, ys + 34), cls="wk")
    d.text(70, ys - 44, "ΔV", cls="s")
    d.text(40, ys + 54, "fuente", cls="t")
    d.raw(f'<circle class="soft a" cx="52" cy="{ys}" r="5"/>', layer="overlay")
    # selector box (only part d)
    d.raw(f'<rect class="ad nofill" x="130" y="{ys - 30}" width="84" height="60" rx="4"/>', layer="overlay")
    d.text(172, ys + 48, "selector", cls="ta")
    d.text(172, ys + 64, "(solo en d)", cls="t")
    d.line((58, ys), (xs, ys), cls="ad")
    d.current_arrow((104, ys - 14), (128, ys - 14), text="v⃗", cls="a", label_side="top", offset=6)
    # field region x > 0
    d.raw(f'<rect class="soft nostroke" x="{xs}" y="22" width="290" height="{ys + 30 - 22}"/>', layer="bg")
    r1, r2 = 72, 102

    def _near_path(x, y):
        dist = lambda r: abs(math.hypot(x - xs, y - (ys - r)) - r)
        return dist(r1) < 12 or dist(r2) < 12 or (x > 450 and y < 80)

    yy = 40
    while yy <= ys - 22:
        xx = xs + 28
        while xx <= xs + 280:
            if not _near_path(xx, yy):
                d.raw(field_dot(xx, yy), layer="bg")
            xx += 36
        yy += 36
    d.text(xs + 284, ys + 54, "B⃗ ⊙ (x > 0)", cls="sc", anchor="end")
    # detector wall along x = 0, above the slit
    d.line((xs, ys - 8), (xs, 26), cls="wk")
    d.line((xs, ys + 8), (xs, ys + 40), cls="wk")
    d.text(xs - 10, 40, "detector", cls="t", anchor="end")
    # trajectories (counterclockwise, curving up)
    for r, cls in ((r1, "a"), (r2, "c")):
        d.raw(f'<path class="{cls} nofill" d="M {xs} {ys} A {r} {r} 0 0 0 {xs} {ys - 2 * r}"/>', layer="overlay")
    d.current_arrow((xs + r1 - 1, ys - r1 + 8), (xs + r1 - 1, ys - r1 - 6), cls="a")
    d.current_arrow((xs + r2 - 1, ys - r2 + 8), (xs + r2 - 1, ys - r2 - 6), cls="c")
    d.text(xs + r1 - 10, ys - r1 + 4, "H", cls="ta", anchor="end")
    d.text(xs + r2 + 8, ys - r2 + 4, "D", cls="tc", anchor="start")
    d.raw(f'<circle class="inkf" cx="{xs}" cy="{ys - 2 * r1}" r="3.4"/>', layer="overlay")
    d.raw(f'<circle class="inkf" cx="{xs}" cy="{ys - 2 * r2}" r="3.4"/>', layer="overlay")
    _sub_label(d, xs - 26, ys - r1 + 5, "d", "H", anchor="end")
    d.line((xs - 18, ys), (xs - 18, ys - 2 * r1), cls="m")
    d.line((xs - 22, ys - 2 * r1), (xs - 14, ys - 2 * r1), cls="m")
    d.line((xs - 22, ys), (xs - 14, ys), cls="m")
    d.text(xs + 8, ys + 20, "rendija (0, 0)", cls="t", anchor="start")
    # axes hint
    d.current_arrow((470, 54), (500, 54), text="x", cls="m", label_side="right", offset=8)
    d.current_arrow((470, 54), (470, 26), text="y", cls="m", label_side="left", offset=6)
    return d


def p3_disco_solenoide():
    d = FieldGeometryDiagram(
        620, 300,
        "Izquierda: disco de Faraday visto desde arriba, que gira en sentido antihorario en un campo saliente, con escobillas en el eje y el borde conectadas a una resistencia. Derecha: sección de un solenoide largo de radio b con campo saliente creciente y dos anillos coaxiales de radios b/2 y 2b",
    )
    # (a) Faraday disc, top view
    cx, cy, R = 140, 150, 86
    d.raw(f'<circle class="soft w" cx="{cx}" cy="{cy}" r="{R}"/>', layer="bg")
    def _skip_disc(x, y):
        rr = math.hypot(x - cx, y - cy)
        on_arrow = x < cx and y > cy and 46 < rr < 82
        return (abs(x - cx) < 14 and y < cy + 4) or (abs(y - cy) < 12 and x > cx - 50) or on_arrow

    _dots_in_circle(d, cx, cy, R, step=30, skip=_skip_disc)
    d.arc_wire((cx, cy), R - 22, 200, 250, cls="nofill", current_dir="ccw", current_cls="a", arrow_offset_r=0, arrow_span_deg=60)
    d.text(cx - 64, cy + 74, "Ω", cls="sa")
    d.line((cx, cy), (cx + R, cy), cls="md")
    d.text(cx + R / 2, cy + 18, "R", cls="s")
    # external circuit: centre brush up to top, right, down through resistor, back to rim (right)
    top = cy - R - 26
    xr = cx + R + 44
    d.wire((cx, cy), (cx, top), (xr, top))
    d.resistor((xr, top), (xr, cy - 6), text="", label_side="right")
    _sub_label(d, xr + 18, (top + cy) / 2 + 4, "R", "e", anchor="start")
    d.wire((xr, cy - 6), (xr, cy), (cx + R, cy))
    d.raw(f'<circle class="inkf" cx="{cx}" cy="{cy}" r="3.6"/>', layer="overlay")
    d.raw(f'<circle class="inkf" cx="{cx + R}" cy="{cy}" r="3.6"/>', layer="overlay")
    d.text(cx - 10, cy + 5, "eje", cls="t", anchor="end")
    d.text(cx + R + 4, cy + 18, "borde", cls="t", anchor="start")
    d.text(cx, 290, "(a) disco, visto desde +z", cls="t")
    d.text(cx - 104, 28, "B⃗ = B₀ k̂ ⊙", cls="sc", anchor="start")
    # (b) solenoid cross-section
    sx, sy, b = 470, 150, 52
    d.raw(f'<circle class="soft w" cx="{sx}" cy="{sy}" r="{b}"/>', layer="bg")
    _dots_in_circle(d, sx, sy, b, step=26, margin=8, skip=lambda x, y: (x - sx) ** 2 + (y - sy) ** 2 < 18 ** 2 or abs(((x - sx) ** 2 + (y - sy) ** 2) ** 0.5 - b / 2) < 7)
    d.raw(f'<circle class="ad nofill" cx="{sx}" cy="{sy}" r="{b / 2}"/>', layer="wires")
    d.raw(f'<circle class="c nofill" cx="{sx}" cy="{sy}" r="{2 * b}"/>', layer="wires")
    p = d._polar_svg(sx, sy, b, -30)
    d.line((sx, sy), p, cls="m")
    d.text(p[0] - 2, p[1] + 16, "b", cls="s")
    p2 = d._polar_svg(sx, sy, 2 * b, 200)
    d.line((sx, sy), p2, cls="cd")
    pm = d._polar_svg(sx, sy, 1.5 * b, 200)
    d.text(pm[0], pm[1] - 10, "2b", cls="sc")
    _sub_label(d, sx + 2 * b * 0.72 + 6, sy - 2 * b * 0.72, "R", "a", cls="sc", anchor="start")
    d.text(sx, sy - 6, "b/2", cls="ta")
    d.text(sx, 290, "(b) solenoide, visto desde +z", cls="t")
    d.text(sx + 34, 28, "B(t) ẑ, crece", cls="sc", anchor="start")
    return d


def p4_circuito():
    d = FieldGeometryDiagram(
        520, 250,
        "Circuito serie con fuente alterna, una resistencia, un condensador, una inductancia, otra resistencia y otra inductancia",
    )
    xl, xr, yt, yb = 70, 450, 50, 200
    d.node("bl", xl, yb, draw_dot=False)
    d.node("tl", xl, yt, draw_dot=False)
    d.node("t1", 260, yt, draw_dot=False)
    d.node("tr", xr, yt, draw_dot=False)
    d.node("br", xr, yb, draw_dot=False)
    d.node("b1", 260, yb, draw_dot=False)
    d.ac_source("bl", "tl", text="", label_side="left")
    d.text(xl + 26, 120, "V(t)", cls="s", anchor="start")
    d.text(xl + 26, 140, "= V₀ cos ωt", cls="t", anchor="start")
    d.resistor("tl", "t1", text="R", label_side="top", offset=18)
    d.capacitor("t1", "tr", text="C", label_side="top", offset=22)
    d.inductor("tr", "br", turns=4, r_coil=7, text="L", label_side="right", offset=20)
    d.resistor("br", "b1", text="R", label_side="bottom", offset=18)
    d.inductor("b1", "bl", turns=4, r_coil=7, text="L", label_side="bottom", offset=20)
    d.current_arrow((120, yt + 22), (180, yt + 22), text="i(t)", cls="a", label_side="bottom", offset=14)
    return d


def figures():
    return {
        "s09-p1-cubo": p1_cubo(),
        "s09-p2-espectrometro": p2_espectrometro(),
        "s09-p3-disco-solenoide": p3_disco_solenoide(),
        "s09-p4-circuito": p4_circuito(),
    }
