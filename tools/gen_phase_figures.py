#!/usr/bin/env python3
"""Figures for Units 19-21 (electrochemistry, phase diagrams). Writes build/figs/ec_*.svg.html and pd_*.svg.html.
Classes ec-*, pd-* in tools/figs_new.css. Phase-diagram points are read from the L30/L31/Rec 22 slides."""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "figs")
os.makedirs(OUT, exist_ok=True)


def save(name, w, h, label, body):
    open(os.path.join(OUT, name + ".svg.html"), "w").write(
        '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, body))


def t(x, y, s, cls="fm-note", anchor="middle", extra=""):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s"%s>%s</text>' % (cls, x, y, anchor, extra, s)


def line(x1, y1, x2, y2, cls):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)


def path(d, cls):
    return '<path class="%s" d="%s"/>' % (cls, d)


def dot(x, y, cls="pd-dot", r=4.5):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%s"/>' % (cls, x, y, r)


class Ax:
    def __init__(self, x0, y0, x1, y1, xmin, xmax, ymin, ymax):
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.xr, self.yr = (xmin, xmax), (ymin, ymax)

    def X(self, v):
        return self.x0 + (v - self.xr[0]) / float(self.xr[1] - self.xr[0]) * (self.x1 - self.x0)

    def Y(self, v):
        return self.y1 - (v - self.yr[0]) / float(self.yr[1] - self.yr[0]) * (self.y1 - self.y0)

    def poly(self, pts, cls):
        d = "M" + " L".join("%.1f,%.1f" % (self.X(a), self.Y(b)) for a, b in pts)
        return path(d, cls)

    def frame(self, xt, yt, xlab, ylab):
        o = [path("M%d,%d V%d H%d V%d" % (self.x0, self.y0, self.y1, self.x1, self.y0), "fm-ax")]
        for v in xt:
            o.append(line(self.X(v), self.y1, self.X(v), self.y1 + 4, "fm-ax"))
            o.append(t(self.X(v), self.y1 + 15, "%g" % v))
        for v in yt:
            o.append(line(self.x0 - 4, self.Y(v), self.x0, self.Y(v), "fm-ax"))
            o.append(t(self.x0 - 7, self.Y(v) + 4, "%g" % v, anchor="end"))
        o.append(t((self.x0 + self.x1) / 2, self.y1 + 31, xlab, "fm-h"))
        cy = (self.y0 + self.y1) / 2
        o.append(t(14, cy, ylab, "fm-h", extra=' transform="rotate(-90 14 %.1f)"' % cy))
        return "".join(o)


MARK = '<defs><marker id="ecA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" class="fm-arrow-h"/></marker></defs>'


def fig_cell():
    o = [MARK]
    # beakers
    for x in (40, 360):
        o.append(path("M%d,120 V270 H%d V120" % (x, x + 200), "ec-glass"))
        o.append('<rect class="ec-liq" x="%d" y="160" width="198" height="109"/>' % (x + 1))
    o.append('<rect class="ec-an" x="80" y="95" width="26" height="150" rx="3"/>')
    o.append('<rect class="ec-cat" x="494" y="95" width="26" height="150" rx="3"/>')
    # salt bridge
    o.append(path("M195,200 V135 H405 V200", "ec-bridge"))
    o.append(t(300, 108, "salt bridge (NaCl)", "fm-h"))
    o.append(t(272, 154, "Cl&#8315; &#8592;"))
    o.append(t(328, 154, "&#8594; Na&#8314;"))
    # wire + meter
    o.append(path("M93,95 V45 H260", "ec-wire"))
    o.append(path("M340,45 H507 V95", "ec-wire"))
    o.append('<rect class="ec-meter" x="260" y="27" width="80" height="36" rx="6"/>')
    o.append(t(300, 50, "1.10 V", "ec-big"))
    o.append('<path class="ec-flow" d="M110,34 H230" marker-end="url(#ecA)"/>' + t(170, 24, "electrons e&#8315;", "ec-t"))
    o.append('<path class="ec-flow" d="M370,34 H490" marker-end="url(#ecA)"/>' + t(430, 24, "e&#8315;", "ec-t"))
    o.append(t(60, 88, "Zn", "fm-h"))
    o.append(t(548, 88, "Cu", "fm-h"))
    o.append(t(140, 216, "Zn&#178;&#8314;", "ec-t"))
    o.append(t(455, 216, "Cu&#178;&#8314;", "ec-t"))
    o.append(t(140, 290, "ANODE (&#8722;): oxidation", "ec-t"))
    o.append(t(140, 306, "Zn &#8594; Zn&#178;&#8314; + 2e&#8315;"))
    o.append(t(140, 321, "the zinc shrinks"))
    o.append(t(460, 290, "CATHODE (+): reduction", "ec-t"))
    o.append(t(460, 306, "Cu&#178;&#8314; + 2e&#8315; &#8594; Cu"))
    o.append(t(460, 321, "the copper grows"))
    save("ec_cell", 600, 330, "A zinc-copper galvanic cell. Zinc is oxidized at the anode and electrons flow through the wire to the copper cathode, where copper ions are reduced. A salt bridge sends chloride ions toward the zinc side and sodium ions toward the copper side to keep charge balanced. The meter reads 1.10 volts.", "".join(o))


def fig_triangle():
    o = [path("M260,45 L120,215 H400 Z", "ec-tri")]
    for x, y, s in [(260, 45, "E"), (120, 215, "&#916;G"), (400, 215, "K, Q")]:
        o.append('<ellipse class="ec-node" cx="%d" cy="%d" rx="38" ry="19"/>' % (x, y))
        o.append(t(x, y + 6, s, "ec-big"))
    o.append(t(150, 105, "&#916;G&#176; = &#8722;nFE&#176;", "ec-t", "end"))
    o.append(t(150, 123, "&#916;G = &#8722;nFE", "ec-t", "end"))
    o.append(t(372, 105, "E&#176; = (RT/nF) ln K", "ec-t", "start"))
    o.append(t(372, 123, "E = E&#176; &#8722; (RT/nF) ln Q", "ec-t", "start"))
    o.append(t(260, 256, "&#916;G&#176; = &#8722;RT ln K", "ec-t"))
    o.append(t(260, 274, "&#916;G = &#916;G&#176; + RT ln Q", "ec-t"))
    save("ec_triangle", 580, 285, "Triangle linking cell potential E, Gibbs free energy and the equilibrium constant or reaction quotient, with the equation that connects each pair.", "".join(o))


def fig_water():
    o = [path("M60,20 V250 H520", "fm-ax")]
    o.append(t(290, 285, "temperature &#8594; (not to scale)", "fm-h"))
    o.append(t(16, 135, "pressure &#8594;", "fm-h", extra=' transform="rotate(-90 16 135)"'))
    # regions
    o.append('<path class="pd-s" d="M60,20 H175 L205,205 Q150,235 60,248 Z"/>')
    o.append('<path class="pd-l" d="M175,20 H430 V70 Q340,185 205,205 Z"/>')
    o.append('<path class="pd-g" d="M60,248 Q150,235 205,205 Q340,185 430,70 H520 V250 H60 Z"/>')
    o.append(path("M60,248 Q150,235 205,205 L175,20", "pd-line"))
    o.append(path("M205,205 Q340,185 430,70", "pd-line"))
    o.append(dot(205, 205) + dot(430, 70))
    o.append(t(118, 100, "SOLID (ice)", "pd-h"))
    o.append(t(272, 90, "LIQUID", "pd-h"))
    o.append(t(400, 205, "GAS", "pd-h"))
    o.append(t(475, 40, "supercritical", "pd-t"))
    o.append(t(475, 54, "fluid", "pd-t"))
    o.append(t(212, 224, "triple point", "pd-t", "start"))
    o.append(t(212, 238, "0.0098 &#176;C, 0.006 atm", "fm-note", "start"))
    o.append(t(438, 84, "critical point", "pd-t", "start"))
    o.append(t(438, 98, "374 &#176;C, 218 atm", "fm-note", "start"))
    o.append(line(60, 140, 360, 140, "pd-dash"))
    o.append(t(54, 144, "1 atm", anchor="end"))
    o.append(dot(194.5, 140, "pd-dot2") + dot(360, 140, "pd-dot2"))
    o.append(t(188, 158, "0 &#176;C", anchor="end"))
    o.append(t(368, 158, "100 &#176;C", anchor="start"))
    o.append(t(118, 38, "line leans LEFT", "fm-note"))
    save("pd_water", 560, 292, "Schematic pressure-temperature phase diagram of water with solid, liquid and gas regions. The solid-liquid line leans to the left. The triple point is at 0.0098 degrees Celsius and 0.006 atmospheres and the critical point at 374 degrees Celsius and 218 atmospheres.", "".join(o))


def fig_cuni():
    a = Ax(62, 16, 520, 270, 0, 100, 1000, 1500)
    liq = [(0, 1085), (20, 1180), (30, 1220), (40, 1260), (44, 1275), (50, 1300), (60, 1340), (80, 1410), (100, 1455)]
    sol = [(0, 1085), (10, 1100), (37, 1180), (42, 1200), (57, 1260), (60, 1275), (65, 1300), (75, 1350), (87, 1410), (100, 1455)]
    d = "M" + " L".join("%.1f,%.1f" % (a.X(x), a.Y(y)) for x, y in liq + sol[::-1]) + " Z"
    o = [path(d, "pd-two"), a.poly(liq, "pd-liq"), a.poly(sol, "pd-sol")]
    o.append(a.frame([0, 20, 40, 50, 60, 80, 100], [1000, 1100, 1200, 1300, 1400, 1500], "atomic % Ni (0 = pure Cu, 100 = pure Ni)", "temperature (&#176;C)"))
    o.append(line(a.X(50), a.Y(1500), a.X(50), a.Y(1000), "pd-dash"))
    o.append(line(a.X(40), a.Y(1260), a.X(57), a.Y(1260), "pd-tie"))
    o.append(dot(a.X(40), a.Y(1260), "pd-dot2") + dot(a.X(57), a.Y(1260)) + dot(a.X(50), a.Y(1260), "pd-dot3", 4))
    o.append(t(a.X(25), a.Y(1400), "LIQUID", "pd-h"))
    o.append(t(a.X(78), a.Y(1150), "SOLID &#945;", "pd-h"))
    o.append(line(a.X(84), a.Y(1322), a.X(74), a.Y(1366), "pd-dash"))
    o.append(t(a.X(86), a.Y(1295), "L + &#945; (lens)", "pd-t"))
    o.append(t(a.X(34), a.Y(1274), "C&#8343; = 40", "ec-t", "end"))
    o.append(t(a.X(62), a.Y(1248), "C&#8347; = 57", "pd-t", "start"))
    o.append(t(a.X(51), a.Y(1470), "C&#8320; = 50", "fm-note", "start"))
    o.append(t(a.X(14), a.Y(1230), "liquidus", "ec-t", "end"))
    o.append(t(a.X(48), a.Y(1140), "solidus", "pd-t", "end"))
    save("pd_cuni", 540, 306, "Copper-nickel phase diagram: liquid above the liquidus, solid below the solidus, and a lens-shaped two-phase region between. A tie line at 1260 degrees Celsius runs from liquid with 40 percent nickel to solid with 57 percent nickel for an alloy of 50 percent.", "".join(o))


def fig_pbsn():
    a = Ax(62, 16, 520, 270, 0, 100, 0, 400)
    o = []
    alpha = [(0, 327.5), (8, 285), (14, 235), (19, 183), (13, 150), (7, 100), (3, 40), (2, 0), (0, 0)]
    beta = [(100, 232), (98.7, 205), (97.5, 183), (98.6, 100), (99.6, 13), (100, 13)]
    for pts in (alpha, beta):
        o.append(path("M" + " L".join("%.1f,%.1f" % (a.X(x), a.Y(y)) for x, y in pts) + " Z", "pd-ss"))
    o.append(a.poly([(0, 327.5), (61.9, 183), (100, 232)], "pd-liq"))
    o.append(a.poly([(0, 327.5), (8, 285), (14, 235), (19, 183)], "pd-sol"))
    o.append(a.poly([(100, 232), (98.7, 205), (97.5, 183)], "pd-sol"))
    o.append(a.poly([(19, 183), (97.5, 183)], "pd-sol"))
    o.append(a.poly([(19, 183), (13, 150), (7, 100), (3, 40), (2, 0)], "pd-solv"))
    o.append(a.poly([(97.5, 183), (98.6, 100), (99.6, 13)], "pd-solv"))
    o.append(a.frame([0, 20, 40, 60, 80, 100], [0, 100, 200, 300, 400], "weight % Sn (0 = pure Pb, 100 = pure Sn)", "temperature (&#176;C)"))
    o.append(line(a.X(61.9), a.Y(183), a.X(61.9), a.Y(0), "pd-dash"))
    o.append(dot(a.X(61.9), a.Y(183), "pd-dot2", 5))
    o.append(t(a.X(60), a.Y(340), "LIQUID", "pd-h"))
    o.append(t(a.X(5), a.Y(190), "&#945;", "pd-h"))
    o.append(t(a.X(100) + 9, a.Y(130), "&#946;", "pd-h"))
    o.append(t(a.X(25), a.Y(222), "L + &#945;", "pd-t"))
    o.append(t(a.X(84), a.Y(191), "L + &#946;", "pd-t"))
    o.append(t(a.X(40), a.Y(80), "&#945; + &#946;  (two solids)", "pd-h"))
    o.append(t(a.X(60), a.Y(145), "eutectic: 61.9 % Sn, 183 &#176;C", "ec-t", "end"))
    o.append(t(a.X(20), a.Y(164), "19", anchor="start"))
    o.append(t(a.X(96), a.Y(164), "97.5", anchor="end"))
    o.append(t(a.X(2), a.Y(343), "327 &#176;C", anchor="start"))
    o.append(t(a.X(99), a.Y(246), "232 &#176;C", anchor="end"))
    o.append(t(a.X(33), a.Y(284), "liquidus", "ec-t", "start"))
    o.append(t(a.X(12), a.Y(120), "solvus", "pd-t", "start"))
    save("pd_pbsn", 540, 306, "Lead-tin eutectic phase diagram. Liquid on top, solid solutions alpha on the lead side and beta on the tin side, liquid plus solid regions, and alpha plus beta below 183 degrees Celsius. The eutectic point is 61.9 weight percent tin.", "".join(o))


def fig_cuag():
    a = Ax(62, 16, 520, 270, 0, 100, 400, 1150)
    o = []
    al = [(0, 960.5), (4.5, 870), (8.8, 779), (6, 700), (3.5, 600), (2, 500), (1, 400), (0, 400)]
    be = [(100, 1083), (95.5, 940), (92, 779), (95, 690), (97.5, 580), (98.8, 480), (99.3, 400), (100, 400)]
    for pts in (al, be):
        o.append(path("M" + " L".join("%.1f,%.1f" % (a.X(x), a.Y(y)) for x, y in pts) + " Z", "pd-ss"))
    o.append(a.poly([(0, 960.5), (14, 862), (28, 779), (50, 878), (72, 962), (100, 1083)], "pd-liq"))
    o.append(a.poly([(0, 960.5), (4.5, 870), (8.8, 779), (92, 779), (95.5, 940), (100, 1083)], "pd-sol"))
    o.append(a.poly([(8.8, 779), (6, 700), (3.5, 600), (2, 500), (1, 400)], "pd-solv"))
    o.append(a.poly([(92, 779), (95, 690), (97.5, 580), (98.8, 480), (99.3, 400)], "pd-solv"))
    o.append(a.frame([0, 20, 40, 60, 80, 100], [400, 600, 800, 1000], "weight % Cu (0 = pure Ag, 100 = pure Cu)", "temperature (&#176;C)"))
    o.append(line(a.X(20), a.Y(750), a.X(20), a.Y(1100), "pd-dash"))
    o.append(line(a.X(7.8), a.Y(750), a.X(93), a.Y(750), "pd-tie"))
    o.append(dot(a.X(7.8), a.Y(750), "pd-dot2") + dot(a.X(93), a.Y(750)) + dot(a.X(20), a.Y(750), "pd-dot3", 4))
    o.append(t(a.X(48), a.Y(1050), "LIQUID", "pd-h"))
    o.append(t(a.X(50), a.Y(600), "&#945; + &#946;", "pd-h"))
    o.append(t(a.X(2.5), a.Y(800), "&#945;", "pd-h"))
    o.append(t(a.X(97), a.Y(800), "&#946;", "pd-h"))
    o.append(t(a.X(12), a.Y(815), "L+&#945;", "pd-t"))
    o.append(t(a.X(70), a.Y(850), "L + &#946;", "pd-t"))
    o.append(dot(a.X(28), a.Y(779), "pd-dot2", 4.5) + t(a.X(28), a.Y(660), "eutectic 28 % Cu, 779 &#176;C", "ec-t", "start"))
    o.append(t(a.X(8), a.Y(712), "&#8776;8", "ec-t", "start"))
    o.append(t(a.X(92), a.Y(712), "&#8776;93", "pd-t", "end"))
    o.append(t(a.X(20), a.Y(712), "C&#8320; = 20", "fm-note", "start"))
    o.append(t(a.X(2), a.Y(985), "960.5 &#176;C", anchor="start"))
    o.append(t(a.X(99), a.Y(1102), "1083 &#176;C", anchor="end"))
    save("pd_cuag", 540, 306, "Silver-copper eutectic phase diagram with a tie line at 750 degrees Celsius for an alloy with 20 weight percent copper, running from alpha at about 8 percent copper to beta at about 93 percent copper.", "".join(o))


def fig_fec():
    a = Ax(62, 16, 520, 300, 0, 7, 400, 1600)
    o = []
    aus = [(0, 912), (0.35, 820), (0.77, 727), (1.2, 880), (1.6, 1010), (2.11, 1148), (1.2, 1310), (0.17, 1495), (0, 1394)]
    o.append(path("M" + " L".join("%.1f,%.1f" % (a.X(x), a.Y(y)) for x, y in aus) + " Z", "pd-ss"))
    o.append(a.poly([(0, 1538), (0.53, 1495), (2, 1400), (3, 1310), (4.3, 1148), (5.2, 1190), (6.69, 1227)], "pd-liq"))
    o.append(a.poly([(0.17, 1495), (1.2, 1310), (2.11, 1148), (6.69, 1148)], "pd-sol"))
    o.append(a.poly([(0, 912), (0.35, 820), (0.77, 727), (1.2, 880), (1.6, 1010), (2.11, 1148)], "pd-solv"))
    o.append(a.poly([(0, 912), (0.06, 800), (0.1, 727), (0, 400)], "pd-solv"))
    o.append(a.poly([(0.1, 727), (6.69, 727)], "pd-sol"))
    o.append(a.poly([(0, 1394), (0.17, 1495), (0, 1538)], "pd-solv"))
    o.append(a.poly([(0.17, 1495), (0.53, 1495)], "pd-sol"))
    o.append(line(a.X(6.69), a.Y(400), a.X(6.69), a.Y(1227), "pd-line"))
    o.append(a.frame([0, 1, 2, 3, 4, 5, 6, 7], [400, 727, 912, 1148, 1400, 1600], "weight % carbon", "temperature (&#176;C)"))
    o.append(dot(a.X(0.77), a.Y(727), "pd-dot", 5) + dot(a.X(4.3), a.Y(1148), "pd-dot2", 5))
    o.append(t(a.X(4.4), a.Y(1450), "LIQUID", "pd-h"))
    o.append(t(a.X(0.75), a.Y(1130), "&#947;", "pd-h"))
    o.append(t(a.X(0.75), a.Y(1060), "austenite", "fm-note"))
    o.append(t(a.X(2.15), a.Y(1260), "&#947; + L", "pd-t"))
    o.append(t(a.X(5.95), a.Y(1163), "L + Fe&#8323;C", "pd-t"))
    o.append(t(a.X(3.9), a.Y(930), "&#947; + Fe&#8323;C", "pd-h"))
    o.append(t(a.X(3.4), a.Y(560), "&#945; (ferrite) + Fe&#8323;C (cementite)", "pd-h"))
    o.append(t(a.X(4.3), a.Y(1095), "eutectic 4.30 %, 1148 &#176;C", "ec-t"))
    o.append(t(a.X(0.9), a.Y(678), "eutectoid 0.77 %, 727 &#176;C", "ec-t", "start"))
    o.append(t(a.X(2.2), a.Y(1100), "2.11", anchor="start"))
    o.append(t(a.X(6.62), a.Y(620), "Fe&#8323;C 6.69", "fm-note", "end"))
    o.append(t(a.X(0.2), a.Y(480), "&#945; (up to 0.02 %)", "fm-note", "start"))
    save("pd_fec", 540, 338, "Iron-carbon phase diagram up to cementite at 6.69 weight percent carbon, showing the austenite region, ferrite sliver, the eutectic at 4.30 percent and 1148 degrees Celsius and the eutectoid at 0.77 percent and 727 degrees Celsius.", "".join(o))


for f in (fig_cell, fig_triangle, fig_water, fig_cuni, fig_pbsn, fig_cuag, fig_fec):
    f()
print("wrote figures to", OUT)
