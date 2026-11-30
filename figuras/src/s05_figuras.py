"""S5 Mock exam 5 figures. Generate with: python3 scripts/build_figures.py s05_figuras"""

import math
from svg_primitives import FieldGeometryDiagram, arrow, field_dot


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def _half_annulus(cx, cy, ri, ro, upper=True):
    """SVG path of a half annulus (upper: y < cy in SVG coordinates)."""
    s = 0 if upper else 1
    return (
        f"M {cx - ro:g} {cy:g} A {ro:g} {ro:g} 0 0 {1 - s} {cx + ro:g} {cy:g} "
        f"L {cx + ri:g} {cy:g} A {ri:g} {ri:g} 0 0 {s} {cx - ri:g} {cy:g} Z"
    )


def p1_esferico():
    d = FieldGeometryDiagram(520, 260, "Corte de un capacitor esférico: mitad superior en vacío y mitad inferior llena de dieléctrico K")
    cx, cy = 140, 130
    a, b, t = 34, 98, 8
    d.raw(f'<circle class="inkf nostroke" cx="{cx}" cy="{cy}" r="{b + t}"/>', layer="bg")
    d.raw(f'<path class="paperf w" d="{_half_annulus(cx, cy, a, b, True)}"/>', layer="bg")
    d.raw(f'<path class="csoft w" d="{_half_annulus(cx, cy, a, b, False)}"/>', layer="bg")
    d.raw(f'<circle class="soft w" cx="{cx}" cy="{cy}" r="{a}"/>', layer="bg")
    d.text(cx - 13, cy + 5, "+Q", cls="ta")
    pk = d._polar_svg(cx, cy, 68, 250)
    d.text(pk[0], pk[1] + 5, "K", cls="sc")
    pv = d._polar_svg(cx, cy, 68, 112)
    d.text(pv[0], pv[1] + 4, "vacío", cls="t")
    pa = d._polar_svg(cx, cy, a, 30)
    d.line((cx, cy), pa, cls="m")
    _sub_label(d, pa[0] + 6, pa[1] - 4, "r", "a", anchor="start")
    pb = d._polar_svg(cx, cy, b, -28)
    d.line((cx, cy), pb, cls="m")
    _sub_label(d, pb[0] - 30, pb[1] - 2, "r", "b", anchor="end")
    x0 = 285
    d.text(x0, 56, "r < rₐ: esfera conductora (+Q)", cls="ta", anchor="start")
    d.text(x0, 88, "mitad superior: vacío", cls="t", anchor="start")
    d.text(x0, 120, "mitad inferior: dieléctrico K", cls="tc", anchor="start")
    d.text(x0, 152, "cascarón conductor (−Q)", cls="t", anchor="start")
    d.text(x0, 184, "interfaz: plano ecuatorial", cls="t", anchor="start")
    d.text(x0, 216, "capacitor aislado (Q fija)", cls="t", anchor="start")
    return d


def p2_circuito():
    d = FieldGeometryDiagram(500, 250, "Fuente V0 con interruptor S que carga C1 y C2 en paralelo; al abrir S se descargan por R1 y R2 en serie y Vout se mide en R2")
    yt, yb = 52, 200
    d.node("src_t", 62, yt, draw_dot=False)
    d.node("src_b", 62, yb, draw_dot=False)
    d.battery("src_t", "src_b", text="V₀", positive_at="p1", label_side="left", offset=24)
    d.wire("src_t", (118, yt))
    d.node("sw_p", 118, yt, draw_dot=True)
    d.node("sw_c", 168, yt, draw_dot=True)
    d.switch_spdt("sw_p", (162, yt - 24), text="S", label_offset=(18, -30))
    d.wire("sw_c", (232, yt))
    d.node("n1", 232, yt, draw_dot=True)
    d.capacitor("n1", (232, yb), text="C₁", label_side="left", offset=22)
    d.wire("n1", (302, yt))
    d.node("n2", 302, yt, draw_dot=True)
    d.capacitor("n2", (302, yb), text="C₂", label_side="left", offset=22)
    d.resistor("n2", (402, yt), text="R₁", label_side="top", offset=20)
    d.node("n3", 402, yt, draw_dot=True)
    d.resistor("n3", (402, yb), text="R₂", label_side="left", offset=22)
    d.wire("src_b", (232, yb), (302, yb), (402, yb))
    d.node("n4", 402, yb, draw_dot=True)
    d.wire("n3", (452, yt))
    d.wire("n4", (452, yb))
    d.terminal_open("op", 452, yt, text="+", label_dir="right", offset=10)
    d.terminal_open("om", 452, yb, text="−", label_dir="right", offset=10)
    d.text(472, 132, "Vₒᵤₜ", cls="sa", anchor="middle")
    d.text(143, 238, "S se cierra un instante cada T", cls="t")
    return d


def p2_grafico():
    d = FieldGeometryDiagram(520, 220, "Gráfico diente de sierra exponencial de Vout: salta a 5V0/6 en t = 0, T, 2T, 3T y decae hasta V0/2 antes de cada cierre")
    vmax = 5 / 6
    tau = 1 / math.log(5 / 3)  # in units of T: vmax*exp(-1/tau) = 1/2
    curves = []
    for k in range(3):
        seg = [(k + j / 40, vmax * math.exp(-(j / 40) / tau)) for j in range(41)]
        curves.append(seg)
        curves.append([(k + 1, 0.5), (k + 1, vmax)])
    curves.insert(0, [(-0.25, 0), (0, 0), (0, vmax)])
    d.function_plot(
        60, 34, 400, 140,
        x_domain=(-0.25, 3.25), y_domain=(0, 1),
        curves=curves,
        v_lines=[(1, "T"), (2, "2T"), (3, "3T")],
        h_lines=[(vmax, "5V₀/6"), (0.5, "V₀/2")],
        x_label="t", y_label="Vₒᵤₜ",
    )
    d.text(87, 192, "0", cls="s")
    return d


def p3_espira():
    d = FieldGeometryDiagram(500, 280, "Espira cuadrada de lado a en el plano yz que cae por gravedad en un campo B = (B0 − αz) x̂ que sale de la hoja y es más intenso abajo")
    # field dots, larger near the bottom (B grows as z decreases); skip label boxes
    skip = [(150, 60, 200, 84), (238, 214, 268, 250)]
    for row, yy in enumerate(range(36, 260, 32)):
        r_out = 3.0 + 0.55 * row
        for xx in range(40, 330, 36):
            if any(bx0 - 8 <= xx <= bx1 + 8 and by0 - 8 <= yy <= by1 + 8 for bx0, by0, bx1, by1 in skip):
                continue
            d.raw(field_dot(xx, yy, r_outer=r_out, r_inner=1.2 + 0.18 * row), layer="bg")
    x0, x1, yt, yb = 120, 230, 92, 202
    d.raw(f'<rect class="paperf nostroke" x="{x0 + 3}" y="{yt + 3}" width="{x1 - x0 - 6}" height="{yb - yt - 6}" opacity="0.65"/>', layer="bg")
    d.wire((x0, yt), (x1, yt), (x1, yb), (x0, yb), (x0, yt))
    d.text((x0 + x1) / 2, (yt + yb) / 2 + 6, "m, R", cls="s")
    # ground line and height z
    yg = 262
    d.line((20, yg), (340, yg), cls="w")
    d.dimension((x1 + 18, yb), (x1 + 18, yg), text="z", label_side="right", label_offset=8)
    d.dimension((x0, yt - 16), (x1, yt - 16), text="a", label_side="top", label_offset=8)
    d.dimension((x0 - 16, yt), (x0 - 16, yb), text="a", label_side="left", label_offset=8)
    # gravity
    d.current_arrow((362, 40), (362, 100), text="g⃗", cls="a", label_side="right", offset=12)
    # axes (x out of page)
    ox, oy = 400, 180
    d.raw(arrow(ox, oy, ox + 56, oy, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.raw(arrow(ox, oy, ox, oy - 56, line_cls="m", head_cls="mf", head_len=6, head_w=3), layer="overlay")
    d.raw(field_dot(ox, oy, r_outer=6, r_inner=2, line_cls="m", fill_cls="mf"), layer="overlay")
    d.text(ox + 66, oy + 5, "y", cls="s")
    d.text(ox, oy - 64, "z", cls="s")
    d.text(ox - 14, oy + 22, "x (sale)", cls="t", anchor="start")
    d.text(425, 236, "B⃗ = (B₀ − αz) x̂", cls="sc")
    d.text(425, 258, "más intenso abajo", cls="t")
    return d


def p4_circuitos():
    d = FieldGeometryDiagram(620, 250, "(a) Fuente V0 en serie con L y R1, con R2 e interruptor S en una rama paralela a R1. (b) Circuito RLC serie con fuente sinusoidal")
    # (a) RL circuit of Ay26 P2
    yt, yb = 50, 190
    d.node("bt", 50, yt, draw_dot=False)
    d.node("bb", 50, yb, draw_dot=False)
    d.battery("bb", "bt", text="V₀", positive_at="p2", label_side="left", offset=26)
    d.node("m1", 160, yt, draw_dot=True)
    d.node("m2", 160, yb, draw_dot=True)
    d.wire("bt", "m1", (250, yt))
    d.current_arrow((90, yt - 14), (130, yt - 14), text="I(t)", cls="a", label_side="top", offset=10)
    d.resistor("m1", "m2", text="R₁", label_side="left", offset=22)
    d.resistor((250, yt), (250, 118), text="R₂", label_side="right", offset=22)
    d.node("s_p", 250, 168, draw_dot=True)
    d.node("s_c", 250, 128, draw_dot=True)
    d.wire((250, 118), "s_c")
    d.switch_spdt("s_p", (232, 132), text="S", label_offset=(22, -16))
    d.wire("s_p", (250, yb), "m2")
    d.inductor("bb", "m2", turns=4, r_coil=7, text="L", label_side="bottom", offset=20)
    d.text(150, 238, "(a) S se cierra en t = 0", cls="t")
    # (b) driven series RLC
    d.node("bl", 380, 190, draw_dot=False)
    d.node("tl", 380, 50, draw_dot=False)
    d.node("tm", 480, 50, draw_dot=False)
    d.node("tr", 580, 50, draw_dot=False)
    d.node("br", 580, 190, draw_dot=False)
    d.ac_source("bl", "tl", text="", label_side="left")
    d.resistor("tl", "tm", text="R", label_side="top", offset=18)
    d.inductor("tm", "tr", turns=4, r_coil=7, text="L", label_side="top", offset=18)
    d.capacitor("tr", "br", text="C", label_side="right", offset=20)
    d.wire("br", "bl")
    d.text(408, 112, "V(t)", cls="s", anchor="start")
    d.text(408, 132, "= V₀ cos ωt", cls="t", anchor="start")
    d.current_arrow((450, 206), (520, 206), text="i(t)", cls="a", label_side="bottom", offset=14)
    d.text(480, 244, "(b) RLC serie en CA", cls="t")
    return d


def figures():
    return {
        "s05-p1-esferico": p1_esferico(),
        "s05-p2-circuito": p2_circuito(),
        "s05-p2-grafico": p2_grafico(),
        "s05-p3-espira": p3_espira(),
        "s05-p4-circuitos": p4_circuitos(),
    }
