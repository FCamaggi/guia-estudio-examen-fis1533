"""S11 Mock exam 11 figures. Generate with: python3 scripts/build_figures.py s11_figuras"""

from svg_primitives import FieldGeometryDiagram


def _sub_label(d, x, y, base, sub, cls="s", anchor="middle"):
    """Serif label with a tspan subscript (no '_' in SVG text)."""
    d.raw(
        f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">'
        f'{base}<tspan class="sb" dy="3.5">{sub}</tspan></text>',
        layer="labels",
    )


def p1_esfera():
    d = FieldGeometryDiagram(540, 270, "Capacitor esférico con dos capas concéntricas de dieléctrico: κ₁ entre R y 2R, κ₂ entre 2R y 4R")
    cx, cy = 140, 135
    r1, r2, r4, t = 28, 56, 112, 6
    d.raw(f'<circle class="inkf nostroke" cx="{cx}" cy="{cy}" r="{r4 + t}"/>', layer="bg")
    d.raw(f'<circle class="csoft w" cx="{cx}" cy="{cy}" r="{r4}"/>', layer="bg")
    d.raw(f'<circle class="soft w" cx="{cx}" cy="{cy}" r="{r2}"/>', layer="bg")
    d.raw(f'<circle class="paperf w" cx="{cx}" cy="{cy}" r="{r1}"/>', layer="bg")
    d.text(cx - 4, cy - 8, "+Q", cls="tc")
    pk1 = d._polar_svg(cx, cy, 42, 120)
    pk2 = d._polar_svg(cx, cy, 86, 130)
    _sub_label(d, pk1[0], pk1[1] + 5, "κ", "1", cls="sa")
    _sub_label(d, pk2[0], pk2[1] + 5, "κ", "2", cls="sc")
    pa = d._polar_svg(cx, cy, r1, -60)
    d.line((cx, cy), pa, cls="m")
    d.text(pa[0] + 4, pa[1] + 12, "R", cls="s", anchor="start")
    pb = d._polar_svg(cx, cy, r2, -15)
    d.line((cx, cy), pb, cls="m")
    d.text(pb[0] + 5, pb[1] + 2, "2R", cls="s", anchor="start")
    pc = d._polar_svg(cx, cy, r4, 25)
    d.line((cx, cy), pc, cls="m")
    pl = d._polar_svg(cx, cy, 92, 36)
    d.text(pl[0], pl[1], "4R", cls="s", anchor="middle")
    x0 = 300
    d.text(x0, 50, "r < R: esfera conductora (+Q)", cls="t", anchor="start")
    d.text(x0, 84, "R < r < 2R: dieléctrico", cls="ta", anchor="start")
    _sub_label(d, x0 + 158, 84, "κ", "1", cls="sa", anchor="start")
    d.text(x0 + 178, 84, "= 4", cls="ta", anchor="start")
    d.text(x0, 118, "2R < r < 4R: dieléctrico", cls="tc", anchor="start")
    _sub_label(d, x0 + 166, 118, "κ", "2", cls="sc", anchor="start")
    d.text(x0 + 186, 118, "= 2", cls="tc", anchor="start")
    d.text(x0, 152, "r = 4R: cascarón conductor", cls="t", anchor="start")
    d.text(x0 + 16, 172, "delgado (−Q)", cls="t", anchor="start")
    d.text(x0, 206, "interfaz: esfera r = 2R", cls="t", anchor="start")
    return d


def p2_rc():
    d = FieldGeometryDiagram(600, 270, "Circuito con interruptor de dos posiciones: en a la batería carga C₁ y C₂ en paralelo a través de R; en b se descargan por R₁ y R₂ en serie, con un voltímetro sobre R₂")
    yb = 230
    # charging branch: battery and R
    d.battery((50, 80), (50, yb), text="", positive_at="p1", label_side="left", offset=26)
    d.text(26, 160, "V₀", cls="s", anchor="end")
    d.resistor((50, 80), (180, 80), text="R", label_side="top", offset=18)
    d.wire((180, 80), (214, 80))
    # two-position switch: pivot below, throws a (left) and b (right)
    d.node("a", 214, 80, text="a", label_dir="top", offset=12)
    d.node("b", 286, 80, text="b", label_dir="top", offset=12)
    d.node("p", 250, 112)
    d.switch_spdt("p", "a", "b", text="S", label_offset=(24, 4))
    # capacitors in parallel
    d.wire((250, 112), (250, 134))
    d.wire((200, 134), (270, 134))
    d.capacitor((200, 134), (200, yb), text="C₁ = C", label_side="left", offset=18)
    d.capacitor((270, 134), (270, yb), text="C₂ = 2C", label_side="right", offset=18)
    # discharge branch: R1 and R2 in series, voltmeter on R2
    d.wire((286, 80), (460, 80))
    d.resistor((460, 80), (460, 155), text="R₁ = R", label_side="left", offset=14)
    d.resistor((460, 155), (460, yb), text="R₂ = 3R", label_side="left", offset=14)
    d.node("m", 460, 155)
    d.wire((460, 155), (540, 155))
    d.meter((540, 155), (540, yb), symbol="V")
    d.text(560, 197, "V", cls="s", anchor="start")
    d.text(571, 202, "out", cls="t", anchor="start")
    d.wire((50, yb), (540, yb))
    d.node("n1", 200, yb)
    d.node("n2", 270, yb)
    d.node("n3", 460, yb)
    d.text(290, 262, "t = 0: S pasa a a (C₁, C₂ descargados) · t = t₁: S pasa a b", cls="t")
    return d


def p3_espira():
    d = FieldGeometryDiagram(480, 290, "Alambre infinito con corriente variable I(t) hacia arriba y espira rectangular fija coplanar a su derecha")
    d.field_region(100, 30, 460, 250, step=30, direction="in")
    xw = 60
    d.line((xw, 12), (xw, 275), cls="wk")
    d.current_arrow((44, 190), (44, 120), text="I(t)", cls="a", label_side="left", offset=8)
    x0, x1, y0, y1 = 170, 260, 40, 225
    d.wire((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))
    d.dimension((xw, 254), (x0, 254), text="h", label_side="bottom", label_offset=10)
    d.dimension((x0, 254), (x1, 254), text="a", label_side="bottom", label_offset=10)
    d.dimension((x1 + 16, y0), (x1 + 16, y1), text="b", label_side="right", label_offset=8)
    d.text(215, 136, "R", cls="s")
    d.text(455, 22, "B⃗ ⊗ (lado derecho)", cls="sc", anchor="end")
    d.text(400, 140, "no a escala", cls="t")
    return d


def p4_circuitos():
    d = FieldGeometryDiagram(640, 270, "Izquierda: circuito LC con interruptor que desconecta la batería y conecta el condensador cargado al inductor. Derecha: fuente alterna en serie con L y con un paralelo de R y C")
    yb = 200
    # (a) LC circuit with switch
    d.battery((40, 50), (40, yb), text="", positive_at="p1", label_side="left", offset=24)
    d.text(18, 130, "V₀", cls="s", anchor="end")
    d.wire((40, 50), (118, 50))
    d.node("a", 118, 50, text="a", label_dir="top", offset=12)
    d.node("b", 182, 50, text="b", label_dir="top", offset=12)
    d.node("p", 150, 80)
    d.switch_spdt("p", "b", "a", text="S", label_offset=(-18, 6))
    d.capacitor((150, 80), (150, yb), text="C", label_side="right", offset=20)
    d.text(126, 132, "+q", cls="tc", anchor="end")
    d.text(126, 162, "−q", cls="ta", anchor="end")
    d.wire((182, 50), (262, 50), (262, 70))
    d.inductor((262, 70), (262, 180), turns=4, r_coil=8, text="L", label_side="right", offset=20)
    d.wire((262, 180), (262, yb), (40, yb))
    d.text(150, 236, "(a) en t = 0, S pasa de a a b", cls="t")
    # (b) AC: source, L in series, R parallel C
    d.ac_source((360, yb), (360, 50), text="", label_side="left")
    d.inductor((360, 50), (470, 50), turns=4, r_coil=7, text="L", label_side="top", offset=18)
    d.wire((470, 50), (600, 50))
    d.node("t1", 510, 50)
    d.resistor((510, 50), (510, yb), text="R", label_side="left", offset=16)
    d.capacitor((600, 50), (600, yb), text="C", label_side="right", offset=20)
    d.wire((600, yb), (360, yb))
    d.node("t2", 510, yb)
    d.current_arrow((400, 218), (460, 218), text="i(t)", cls="a", label_side="bottom", offset=14)
    d.text(480, 262, "(b) V(t) = V₀ cos ωt", cls="t")
    return d


def figures():
    return {
        "s11-p1-esfera": p1_esfera(),
        "s11-p2-rc": p2_rc(),
        "s11-p3-espira": p3_espira(),
        "s11-p4-circuitos": p4_circuitos(),
    }
