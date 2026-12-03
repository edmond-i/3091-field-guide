from practice_lib import *
import math

topic("phase", "Phase diagrams &amp; the phase rule", "unit20", "L30 &middot; Rec 22",
      "Recipe: a <b>region</b> is one phase, a <b>line</b> is two phases together, the <b>triple point</b> is three. <b>F = C &minus; P + Z</b>, with Z = 2 on a one-component P&ndash;T diagram and Z = 1 on a binary diagram at fixed pressure. "
      "Diagrams show <b>equilibrium</b> only: supercooled liquids and supersaturated solutions are metastable and not drawn.")

mc("phase-1", "phase", 1, "L30 &middot; reading",
   "On a one-component pressure&ndash;temperature diagram, a point lying exactly <b>on a boundary line</b> means&hellip;",
   ["two phases can coexist there in equilibrium", "only one phase exists", "three phases coexist", "the substance decomposes"],
   "<p>Regions: one phase. Lines: two. Triple point: three.</p>")

mc("phase-2", "phase", 1, "Rec 22 &middot; critical point",
   "Beyond the critical temperature and pressure a substance is&hellip;",
   ["a supercritical fluid with properties of both liquid and gas", "a solid", "at its triple point", "two separate liquids"],
   "<p>The liquid&ndash;gas boundary ends at the critical point; past it there is no distinction between the two.</p>")

mc("phase-3", "phase", 2, "L30 &middot; water",
   "Water&rsquo;s solid&ndash;liquid line leans toward lower temperature as pressure rises. What does that mean for ice just below 0 &deg;C?",
   ["Squeezing it hard enough can melt it", "Squeezing it makes it sublime", "Pressure has no effect", "Squeezing it raises its melting point"],
   "<p>Moving straight up (higher P) from just left of the line crosses into the liquid region, because the liquid is denser than ice.</p>")

mc("phase-4", "phase", 2, "L30 &middot; metastable",
   "Very clean water is cooled to &minus;5 &deg;C at 1 atm and stays liquid. Why is this not shown on the phase diagram?",
   ["It is a metastable (supercooled) state; the diagram shows only equilibrium, where ice is stable", "The diagram is wrong below 0 &deg;C", "Liquid water is the stable phase at &minus;5 &deg;C", "It is a supercritical fluid"],
   "<p>A barrier to nucleating the first stable crystal keeps the liquid around. A seed or a disturbance lets it freeze.</p>")

mc("phase-5", "phase", 1, "L30 &middot; nucleation",
   "Why does dropping a tiny crystal into a supersaturated solution trigger rapid crystallization?",
   ["The seed gives the solid a ready surface to grow on, skipping the slow nucleation step", "It lowers K<sub>sp</sub> to zero", "It heats the solution", "It makes the solution unsaturated"],
   "<p>Thermodynamics already favours the solid (Q &gt; K<sub>sp</sub>); what was missing was a stable nucleus.</p>")

num("phase-6", "phase", 1, "Rec 22 problem 1",
    "For pure CO<sub>2</sub> at a point <b>inside the liquid region</b> of its P&ndash;T diagram, how many degrees of freedom F are there?",
    2, "", "<p>F = C &minus; P + Z = 1 &minus; 1 + 2 = <b>2</b>: T and P can both be varied.</p>", atol=0.01, tol=0.001, text="2")

num("phase-7", "phase", 2, "Rec 22 problem 1",
    "How many degrees of freedom does pure water have where <b>ice and vapor</b> coexist?",
    1, "", "<p>F = 1 &minus; 2 + 2 = <b>1</b>: choosing T fixes the pressure.</p>", atol=0.01, tol=0.001, text="1")

num("phase-8", "phase", 2, "Rec 22 problem 1",
    "How many degrees of freedom are there at the <b>triple point</b> of a pure substance?",
    0, "", "<p>F = 1 &minus; 3 + 2 = <b>0</b>: both T and P are fixed.</p>", atol=0.01, tol=0.001, text="0")

mc("phase-9", "phase", 2, "Rec 22 problem 1",
   "CO<sub>2</sub>&rsquo;s triple point is at 5.11 atm and &minus;56.4 &deg;C. What happens when dry ice warms at <b>1 atm</b>?",
   ["It sublimes directly to gas", "It melts, then boils", "It becomes a supercritical fluid", "Nothing until 31 &deg;C"],
   "<p>1 atm is below the triple-point pressure, where no liquid region exists.</p>")

mc("phase-10", "phase", 3, "reading (new numbers)",
   "Same CO<sub>2</sub> (triple point 5.11 atm, &minus;56.4 &deg;C; critical point 73 atm, 31.1 &deg;C). Solid CO<sub>2</sub> is warmed from &minus;90 &deg;C to 40 &deg;C at a constant <b>20 atm</b>. What is seen?",
   ["It melts to a liquid, then the liquid boils to a gas", "It sublimes", "It stays solid", "It passes straight into a supercritical fluid"],
   "<p>20 atm is above the triple-point pressure but below the critical pressure, so the path crosses the melting line and then the boiling line.</p>")

mc("phase-11", "phase", 2, "reading (new numbers)",
   "What is CO<sub>2</sub> at 100 atm and 50 &deg;C? (Critical point 73 atm, 31.1 &deg;C.)",
   ["A supercritical fluid", "A solid", "A liquid in equilibrium with gas", "At its triple point"],
   "<p>Both T and P exceed the critical values.</p>")

mc("phase-12", "phase", 3, "phase rule",
   "Can four phases of a single pure substance be in equilibrium at once?",
   ["No: F = 1 &minus; 4 + 2 = &minus;1, which is impossible", "Yes, at the critical point", "Yes, at any triple point", "Only at 0 K"],
   "<p>Degrees of freedom cannot be negative, so at most three phases of one component coexist.</p>")

mc("phase-13", "phase", 1, "L30 &middot; MOFs",
   "What is a metal&ndash;organic framework (MOF)?",
   ["A porous crystal of metal nodes joined by organic linker molecules", "A metal alloy with carbon in the gaps", "A glassy metal", "A mixture of two molecular liquids"],
   "<p>Changing the node, the linker or the synthesis conditions changes the structure and the pores.</p>")

d = 1.5406 / (2 * math.sin(math.radians(4.0)))
num("phase-14", "phase", 2, "L30 &middot; Bragg link",
    "A MOF&rsquo;s strongest powder XRD peak is at 2&theta; = 8.0&deg; with Cu K&alpha; (&lambda; = 1.5406 &Aring;). What plane spacing d (&Aring;) produces it (n = 1)?",
    d, "&Aring;", "<p>&theta; = 4.0&deg;. d = &lambda;/(2 sin &theta;) = 1.5406/(2 sin 4.0&deg;) = <b>%s &Aring;</b>.</p>" % fmt(d, 3), hint="Halve 2&theta; first.", text="%s &Aring;" % fmt(d, 3))

mc("phase-15", "phase", 2, "L30 &middot; synthesis",
   "In the L30 example, the same zinc salt and acid gave two different MOFs. What was changed?",
   ["The solvent, temperature and time of the synthesis", "The metal", "The X-ray wavelength", "Nothing; it is random"],
   "<p>DEF at 100 &deg;C for 1 h versus DMF at 120 &deg;C for 16 h. In the second, solvent molecules bind to zinc.</p>")

selfq("phase-16", "phase", 2, "explain",
      "Sketch (or describe) the P&ndash;T diagram of water and mark: the three regions, the triple point, the critical point, and the path of heating ice at 1 atm.",
      "<p>Solid on the left, gas along the bottom right, liquid between them above the triple point. The solid&ndash;liquid line leans left; the liquid&ndash;gas curve rises from the triple point (0.0098 &deg;C, 0.006 atm) and stops at the critical point (about 374 &deg;C, 218 atm). Heating at 1 atm is a horizontal line: it crosses solid&rarr;liquid at 0 &deg;C and liquid&rarr;gas at 100 &deg;C.</p>")
