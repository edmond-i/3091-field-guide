from practice_lib import *


def lever_far(c0, c_other, c_this):
    """fraction of the phase at c_this, given the other tie-line end c_other"""
    return abs(c_other - c0) / abs(c_other - c_this)


topic("binary", "Binary phase diagrams", "unit21", "L31 &middot; Rec 22",
      "Recipe: (1) in a two-phase region draw a <b>horizontal tie line</b>; (2) its <b>ends are the compositions</b>; (3) <b>lever rule</b>: fraction of a phase = <b>opposite arm / whole line</b>. "
      "<b>F = 3 &minus; P</b> at fixed pressure. <b>Eutectic</b>: L &rarr; &alpha; + &beta;. <b>Eutectoid</b>: solid &rarr; two solids. Fe&ndash;C: eutectoid 0.77% C at 727 &deg;C, eutectic 4.30% at 1148 &deg;C, Fe<sub>3</sub>C at 6.69%.")

mc("binary-1", "binary", 1, "Rec 22 &middot; lines",
   "Above which line is an alloy completely liquid?",
   ["The liquidus", "The solidus", "The solvus", "The tie line"],
   "<p>Liquidus: all liquid above. Solidus: all solid below. Between them, liquid and solid coexist.</p>")

mc("binary-2", "binary", 1, "Rec 22 &middot; lines",
   "What does a <b>solvus</b> line separate?",
   ["A single solid solution from a mixture of two solid phases", "Liquid from gas", "Liquid from liquid + solid", "Two liquids from a gas"],
   "<p>It is a solubility limit inside the solid state: cross it on cooling and a second solid precipitates.</p>")

f = lever_far(50, 57, 40)
num("binary-3", "binary", 2, "L31 Cu&ndash;Ni tie line",
    "A Cu&ndash;Ni alloy with 50 at.% Ni is held at 1260 &deg;C. The tie line ends are liquid at 40% Ni and solid at 57% Ni. What fraction (0 to 1) is <b>liquid</b>?",
    f, "", "<p>f<sub>l</sub> = (57 &minus; 50)/(57 &minus; 40) = 7/17 = <b>%.2f</b>. Use the arm on the far (solid) side.</p>" % f, atol=0.01, hint="Opposite arm over the whole tie line.", text="%.2f" % f)

f = lever_far(50, 60, 44)
num("binary-4", "binary", 2, "L31 Cu&ndash;Ni tie line",
    "Same 50% Ni alloy at 1275 &deg;C: liquid 44% Ni, solid 60% Ni. Fraction liquid?",
    f, "", "<p>(60 &minus; 50)/(60 &minus; 44) = 10/16 = <b>%.3f</b> (about 62%% liquid).</p>" % f, atol=0.01, text="%.3f" % f)

mc("binary-5", "binary", 2, "L31 cooling",
   "As a 50% Ni liquid cools through the two-phase region, what happens to the Ni content of the liquid and of the solid?",
   ["Both decrease", "Both increase", "The solid&rsquo;s increases and the liquid&rsquo;s decreases", "Neither changes"],
   "<p>Both slide down their curves toward the Cu side (first solid &asymp; 65% Ni, last liquid &asymp; 33% Ni), while the proportion of solid grows so that the average stays 50%.</p>")

f = lever_far(70, 60, 75)
num("binary-6", "binary", 2, "lever rule (new numbers)",
    "At some temperature a tie line runs from liquid (60% B) to solid (75% B). For an alloy of 70% B, what fraction is <b>solid</b>?",
    f, "", "<p>f<sub>s</sub> = (70 &minus; 60)/(75 &minus; 60) = 10/15 = <b>%.3f</b>.</p>" % f, atol=0.01, text="%.3f" % f)

f = lever_far(67, 60, 80)
num("binary-7", "binary", 2, "Rec 22 problem 3",
    "In a lens diagram at temperature T<sub>3</sub>, the liquid end is at 60% B and the solid end at 80% B. For an overall composition of 67% B, what fraction is <b>liquid</b>?",
    f, "", "<p>f<sub>l</sub> = (80 &minus; 67)/(80 &minus; 60) = <b>%.2f</b>, about two thirds: the composition is closer to the liquid end.</p>" % f, atol=0.01, text="%.2f" % f)

num("binary-8", "binary", 1, "phase rule",
    "On a binary T&ndash;composition diagram at fixed pressure, how many degrees of freedom are there in a <b>two-phase</b> region?",
    1, "", "<p>F = C &minus; P + Z = 2 &minus; 2 + 1 = <b>1</b>: pick T and both phase compositions follow.</p>", atol=0.01, tol=0.001, text="1")

num("binary-9", "binary", 2, "phase rule",
    "How many degrees of freedom at a binary <b>eutectic</b> point (fixed pressure)?",
    0, "", "<p>Three phases (L, &alpha;, &beta;): F = 2 &minus; 3 + 1 = <b>0</b>.</p>", atol=0.01, tol=0.001, text="0")

mc("binary-10", "binary", 1, "L31 eutectic",
   "Which reaction is a <b>eutectic</b> (written on cooling)?",
   ["L &rarr; &alpha; + &beta;", "&gamma; &rarr; &alpha; + &beta;", "L + &alpha; &rarr; &beta;", "&alpha; + &beta; &rarr; L (on cooling)"],
   "<p>One liquid gives two solids. If the parent is a solid it is a eutectoid.</p>")

mc("binary-11", "binary", 1, "L31 eutectoid",
   "In iron&ndash;carbon, &gamma; &rarr; &alpha; + Fe<sub>3</sub>C at 0.77% C and 727 &deg;C is a&hellip;",
   ["eutectoid", "eutectic", "azeotrope", "miscibility gap"],
   "<p>A <em>solid</em> splits into two solids.</p>")

mc("binary-12", "binary", 2, "L31 cooling",
   "A Pb&ndash;Sn liquid of exactly the eutectic composition (61.9% Sn) is cooled. It&hellip;",
   ["stays liquid down to 183 &deg;C, then freezes entirely at that temperature into &alpha; + &beta;", "grows Pb-rich crystals from 327 &deg;C on", "freezes over a wide temperature range", "never fully freezes"],
   "<p>No solid appears above T<sub>E</sub>, and the whole liquid solidifies there.</p>")

mc("binary-13", "binary", 2, "L31 cooling",
   "A 40 wt% Sn alloy is cooled from the liquid. Which solid appears <b>first</b>?",
   ["&alpha;, the Pb-rich solid solution", "&beta;, the Sn-rich solid solution", "The eutectic mixture", "Pure tin"],
   "<p>40% Sn is on the Pb side of the eutectic, so the path meets the L + &alpha; region first.</p>")

f = lever_far(40, 19, 61.9)
num("binary-14", "binary", 3, "L31 Pb&ndash;Sn (my numbers)",
    "40 wt% Sn alloy just <b>above</b> 183 &deg;C: &alpha; has 19% Sn and the liquid 61.9%. What mass fraction is liquid?",
    f, "", "<p>f<sub>L</sub> = (40 &minus; 19)/(61.9 &minus; 19) = <b>%.2f</b>.</p>" % f, atol=0.01, text="%.2f" % f)

f = lever_far(40, 97.5, 19)
num("binary-15", "binary", 3, "L31 Pb&ndash;Sn (my numbers)",
    "The same 40 wt% Sn alloy just <b>below</b> 183 &deg;C: &alpha; (19% Sn) and &beta; (97.5% Sn). What mass fraction is &alpha;?",
    f, "", "<p>f<sub>&alpha;</sub> = (97.5 &minus; 40)/(97.5 &minus; 19) = <b>%.2f</b>.</p>" % f, atol=0.01, text="%.2f" % f)

f = lever_far(20, 93, 8)
num("binary-16", "binary", 2, "Rec 22 problem 2c",
    "An 80 wt% Ag / 20 wt% Cu alloy is cooled to 750 &deg;C, where &alpha; has 8 wt% Cu and &beta; 93 wt% Cu. What fraction is &alpha;?",
    f, "", "<p>f<sub>&alpha;</sub> = (93 &minus; 20)/(93 &minus; 8) = 73/85 = <b>%.2f</b>.</p>" % f, atol=0.01, hint="Axis is wt% Cu.", text="%.2f" % f)

f = lever_far(50, 93, 8)
num("binary-17", "binary", 2, "Rec 22 (new composition)",
    "For a 50 wt% Cu Ag&ndash;Cu alloy at 750 &deg;C (&alpha; 8% Cu, &beta; 93% Cu), what fraction is &alpha;?",
    f, "", "<p>(93 &minus; 50)/85 = <b>%.2f</b>.</p>" % f, atol=0.01, text="%.2f" % f)

mc("binary-18", "binary", 1, "L31 eutectic",
   "Why is the eutectic composition of Al&ndash;Si (12.6 wt% Si, 577 &deg;C) attractive for casting?",
   ["It melts at a lower temperature than either pure element and freezes at a single temperature", "It is the hardest possible composition", "It never solidifies", "Silicon dissolves completely in solid aluminum there"],
   "<p>Al melts at 660 &deg;C and Si at 1414 &deg;C; the mixture melts at 577 &deg;C.</p>")

mc("binary-19", "binary", 2, "L31 Al&ndash;Si",
   "Cooling a liquid with 20 wt% Si (eutectic at 12.6%), what crystallizes first?",
   ["Silicon-rich solid", "Aluminum-rich &alpha;", "The eutectic mixture", "Nothing until 577 &deg;C"],
   "<p>20% Si lies on the Si side of the eutectic composition.</p>")

mc("binary-20", "binary", 1, "L31 water&ndash;ethanol",
   "Why can ordinary fractional distillation not get ethanol&ndash;water beyond about 95.6 mass% ethanol?",
   ["That is an azeotrope: vapor and liquid have the same composition", "Ethanol decomposes", "Water has the lower boiling point", "The two stop being miscible"],
   "<p>Each distillation step relies on the vapor having a different composition from the liquid. At the azeotrope (78.2 &deg;C) it does not.</p>")

mc("binary-21", "binary", 2, "Rec 22 &middot; miscibility",
   "In a <b>miscibility gap</b>, a homogeneous solution cooled into the dome&hellip;",
   ["separates into two phases of the same kind of structure but different compositions", "boils", "turns into a compound of fixed formula", "becomes a glass"],
   "<p>Examples: ethanol&ndash;dodecane liquids, the two feldspars, gold&ndash;nickel solids.</p>")

f = lever_far(0.60, 0.34, 0.86)
num("binary-22", "binary", 3, "L31 ethanol&ndash;dodecane (read from slide)",
    "At about 4 &deg;C the two ethanol&ndash;dodecane liquids have ethanol mole fractions 0.34 and 0.86. For an overall mole fraction of 0.60, what fraction (by moles) is the ethanol-rich liquid?",
    f, "", "<p>(0.60 &minus; 0.34)/(0.86 &minus; 0.34) = <b>%.2f</b>.</p>" % f, atol=0.01, text="%.2f" % f)

mc("binary-23", "binary", 2, "steel &middot; Quiz 9 style",
   "At 0.5 wt% C and 600 &deg;C, which phases are present at equilibrium in iron&ndash;carbon?",
   ["&alpha; (ferrite) and Fe<sub>3</sub>C (cementite)", "&gamma; (austenite) only", "Liquid and &gamma;", "&alpha; only"],
   "<p>Below 727 &deg;C, any composition between about 0.02% and 6.69% C is ferrite + cementite.</p>")

num("binary-24", "binary", 2, "steel &middot; Quiz 9 style",
    "How many degrees of freedom does the iron&ndash;carbon alloy have inside the &alpha; + Fe<sub>3</sub>C region at 1 atm?",
    1, "", "<p>F = 2 &minus; 2 + 1 = <b>1</b>.</p>", atol=0.01, tol=0.001, text="1")

mc("binary-25", "binary", 3, "steel &middot; Quiz 9 style",
   "An alloy in the &alpha; + Fe<sub>3</sub>C region is cooled slowly from 700 &deg;C to 450 &deg;C. The solubility of carbon in &alpha; falls on cooling. What happens?",
   ["&alpha; holds less carbon and the fraction of Fe<sub>3</sub>C rises slightly", "&alpha; holds more carbon and Fe<sub>3</sub>C dissolves", "Fe<sub>3</sub>C changes its carbon content strongly", "Nothing changes at all"],
   "<p>The &alpha; end of the tie line follows the solvus toward lower carbon; Fe<sub>3</sub>C stays at 6.69%. The expelled carbon forms a little more cementite.</p>")

f = lever_far(0.77, 0.02, 6.69)
num("binary-26", "binary", 3, "pearlite",
    "Pearlite: for 0.77 wt% C just below 727 &deg;C (&alpha; 0.02% C, Fe<sub>3</sub>C 6.69% C), what mass fraction is cementite?",
    f, "", "<p>f(Fe<sub>3</sub>C) = (0.77 &minus; 0.02)/(6.69 &minus; 0.02) = <b>%.3f</b>.</p>" % f, atol=0.005, text="%.3f" % f)

f = lever_far(0.40, 0.77, 0.02)
num("binary-27", "binary", 3, "steel (new numbers)",
    "A 0.40 wt% C steel just <b>above</b> 727 &deg;C is ferrite (0.02% C) + austenite (0.77% C). What fraction is ferrite?",
    f, "", "<p>f<sub>&alpha;</sub> = (0.77 &minus; 0.40)/(0.77 &minus; 0.02) = <b>%.2f</b>.</p>" % f, atol=0.01, text="%.2f" % f)

mc("binary-28", "binary", 1, "L31 Fe&ndash;C",
   "Which phase of iron&ndash;carbon is FCC iron with dissolved carbon?",
   ["Austenite (&gamma;)", "Ferrite (&alpha;)", "Cementite", "Pearlite"],
   "<p>Austenite takes up to 2.11% C; BCC ferrite only about 0.02%. Pearlite is a two-phase layered mixture.</p>")

mc("binary-29", "binary", 1, "Rec 22",
   "By the Rec 22 convention, an iron&ndash;carbon alloy with 3.5 wt% C is a&hellip;",
   ["cast iron", "steel", "pure ferrite", "pure cementite"],
   "<p>Below about 2% C: steel. About 2% to 6.7%: cast iron.</p>")

mc("binary-30", "binary", 2, "L31 &middot; metallic glass",
   "What surprised the Ti&ndash;Cu metallic-glass study described in L31?",
   ["Ti<sub>50</sub>Cu<sub>50</sub> formed glass more easily than the lower-melting eutectic Ti<sub>27</sub>Cu<sub>73</sub>", "The eutectic could not be melted", "Faster cooling produced more crystals", "Metallic glasses showed sharp XRD peaks"],
   "<p>The 50:50 alloy became fully amorphous at a slower wheel speed (35 m/s versus 43 m/s), attributed to more varied local atomic arrangements.</p>")

selfq("binary-31", "binary", 2, "L31 slides 9&ndash;10",
      "Describe what you would see cooling (a) a eutectic-composition liquid and (b) an off-eutectic liquid slowly to room temperature in a simple eutectic system.",
      "<p>(a) All liquid until T<sub>E</sub>; there it freezes completely at constant temperature into a fine mixture of both solids.</p><p>(b) At the liquidus, crystals of one solid appear and grow; the liquid composition slides along the liquidus toward the eutectic; at T<sub>E</sub> the remaining liquid freezes as eutectic mixture around the early crystals. Two stages instead of one.</p>")

selfq("binary-32", "binary", 3, "Rec 22 problem 3a",
      "In a lens-shaped diagram you heat an alloy at fixed composition from deep in the solid to deep in the liquid. List the regions crossed and say what happens to the composition of each phase while both exist.",
      "<p>Solid &rarr; (cross the solidus) solid + liquid &rarr; (cross the liquidus) liquid. While both exist, each phase&rsquo;s composition follows its own curve as T rises: the first liquid is rich in the low-melting component, the last solid is rich in the high-melting one, and the lever rule shifts from all solid to all liquid.</p>")
