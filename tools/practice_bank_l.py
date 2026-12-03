from practice_lib import *
import math

F = 96485.0
R = 8.314

topic("echem", "Electrochemistry", "unit19", "L29 &middot; Rec 21",
      "Recipe: assign oxidation states &rarr; <b>oxidation at the anode, reduction at the cathode</b>. <b>E = E<sub>cathode</sub> &minus; E<sub>anode</sub></b> using tabulated reduction potentials (never multiply them). "
      "<b>&Delta;G = &minus;nFE</b>, F = 96,485 C/mol. <b>Nernst</b>: E = E&deg; &minus; (0.0591/n) log Q at 298 K; <b>E&deg; = (RT/nF) ln K</b>. Galvanic: E &gt; 0, &Delta;G &lt; 0. Electrolytic: E &lt; 0, &Delta;G &gt; 0.")

mc("echem-1", "echem", 1, "L29 &middot; basics",
   "Which statement is correct for <b>every</b> electrochemical cell, galvanic or electrolytic?",
   ["Oxidation happens at the anode and reduction at the cathode", "The anode is always the negative terminal", "The cathode is where electrons are lost", "The reaction is always spontaneous"],
   "<p>Anode = oxidation and cathode = reduction by definition. The +/&minus; labels swap between galvanic and electrolytic cells, and only galvanic cells run spontaneously.</p>")

num("echem-2", "echem", 1, "Rec 21 &middot; oxidation states",
    "What is the oxidation state of sulfur in SO<sub>4</sub><sup>2&minus;</sup>? (Oxygen is &minus;2.)",
    6, "", "<p>S + 4(&minus;2) = &minus;2 &rArr; S = <b>+6</b>.</p>", atol=0.01, tol=0.001, text="+6")

num("echem-3", "echem", 2, "Rec 21 &middot; oxidation states",
    "What is the oxidation state of Cr in the dichromate ion, Cr<sub>2</sub>O<sub>7</sub><sup>2&minus;</sup>?",
    6, "", "<p>2 Cr + 7(&minus;2) = &minus;2 &rArr; 2 Cr = 12 &rArr; Cr = <b>+6</b>.</p>", atol=0.01, tol=0.001, hint="There are two chromium atoms.", text="+6")

mc("echem-4", "echem", 1, "Rec 21 &middot; OIL RIG",
   "In 2Mg(s) + O<sub>2</sub>(g) &rarr; 2MgO(s), which statement is right?",
   ["Mg is oxidized (0 &rarr; +2) and O is reduced (0 &rarr; &minus;2)", "Mg is reduced and O is oxidized", "Both are oxidized", "Nothing changes oxidation state"],
   "<p>Mg loses electrons (Oxidation Is Losing); O gains them (Reduction Is Gaining).</p>")

mc("echem-5", "echem", 2, "Rec 21 &middot; balancing",
   "Which is the correctly balanced reaction of aluminum metal with Cu<sup>2+</sup> giving Al<sup>3+</sup> and copper?",
   ["2Al + 3Cu<sup>2+</sup> &rarr; 2Al<sup>3+</sup> + 3Cu", "Al + Cu<sup>2+</sup> &rarr; Al<sup>3+</sup> + Cu", "3Al + 2Cu<sup>2+</sup> &rarr; 3Al<sup>3+</sup> + 2Cu", "2Al + Cu<sup>2+</sup> &rarr; 2Al<sup>3+</sup> + Cu"],
   "<p>Al &rarr; Al<sup>3+</sup> + 3e<sup>&minus;</sup> (&times; 2) and Cu<sup>2+</sup> + 2e<sup>&minus;</sup> &rarr; Cu (&times; 3): six electrons each way, and the charge is 6+ on both sides.</p>")

num("echem-6", "echem", 2, "L29 balancing example",
    "How many electrons are transferred in 2Al + 2OH<sup>&minus;</sup> + 6H<sub>2</sub>O &rarr; 2Al(OH)<sub>4</sub><sup>&minus;</sup> + 3H<sub>2</sub>?",
    6, "electrons", "<p>Each Al goes 0 &rarr; +3, and there are two: <b>6 e<sup>&minus;</sup></b>. (Check: 3 H<sub>2</sub> each take 2.)</p>", atol=0.01, tol=0.001, text="6")

mc("echem-7", "echem", 3, "balancing &middot; acidic",
   "Balance the reduction half-reaction MnO<sub>4</sub><sup>&minus;</sup> &rarr; Mn<sup>2+</sup> in acidic solution.",
   ["MnO<sub>4</sub><sup>&minus;</sup> + 8H<sup>+</sup> + 5e<sup>&minus;</sup> &rarr; Mn<sup>2+</sup> + 4H<sub>2</sub>O", "MnO<sub>4</sub><sup>&minus;</sup> + 8H<sup>+</sup> &rarr; Mn<sup>2+</sup> + 4H<sub>2</sub>O + 5e<sup>&minus;</sup>", "MnO<sub>4</sub><sup>&minus;</sup> + 4H<sup>+</sup> + 5e<sup>&minus;</sup> &rarr; Mn<sup>2+</sup> + 4OH<sup>&minus;</sup>", "MnO<sub>4</sub><sup>&minus;</sup> + 4H<sub>2</sub>O &rarr; Mn<sup>2+</sup> + 8OH<sup>&minus;</sup>"],
   "<p>O with water (4 H<sub>2</sub>O on the right), H with H<sup>+</sup> (8 on the left), then charge: left &minus;1 + 8 = +7, right +2, so add 5 e<sup>&minus;</sup> on the left (Mn +7 &rarr; +2).</p>")

selfq("echem-8", "echem", 3, "balancing &middot; basic",
      "Balance in <b>basic</b> solution: H<sub>2</sub>O<sub>2</sub> + I<sup>&minus;</sup> &rarr; I<sub>2</sub> + OH<sup>&minus;</sup>. Write both half-reactions first.",
      "<p>Oxidation: 2I<sup>&minus;</sup> &rarr; I<sub>2</sub> + 2e<sup>&minus;</sup>. Reduction (acid form H<sub>2</sub>O<sub>2</sub> + 2H<sup>+</sup> + 2e<sup>&minus;</sup> &rarr; 2H<sub>2</sub>O, then add 2 OH<sup>&minus;</sup> to both sides): H<sub>2</sub>O<sub>2</sub> + 2e<sup>&minus;</sup> &rarr; 2OH<sup>&minus;</sup>.</p><p><b>H<sub>2</sub>O<sub>2</sub> + 2I<sup>&minus;</sup> &rarr; I<sub>2</sub> + 2OH<sup>&minus;</sup></b> (charge &minus;2 on both sides).</p>")

mc("echem-9", "echem", 1, "L29 &middot; cells",
   "In a zinc&ndash;copper <b>galvanic</b> cell, which way do electrons move through the wire?",
   ["From the Zn anode to the Cu cathode", "From the Cu cathode to the Zn anode", "Through the salt bridge from Zn to Cu", "They do not move through the wire"],
   "<p>Zinc is oxidized (releases electrons); copper ions take them at the cathode. Only ions travel through the salt bridge.</p>")

mc("echem-10", "echem", 2, "L29 &middot; salt bridge",
   "A NaCl salt bridge connects the two beakers of a galvanic cell. While the cell runs&hellip;",
   ["Cl<sup>&minus;</sup> drifts toward the anode side and Na<sup>+</sup> toward the cathode side", "Na<sup>+</sup> drifts toward the anode side", "electrons flow through it", "nothing moves in it"],
   "<p>The anode beaker is gaining positive metal ions, so it needs anions; the cathode beaker is losing positive ions, so it needs cations.</p>")

mc("echem-11", "echem", 2, "Rec 21 &middot; signs",
   "Which pair of signs describes an <b>electrolytic</b> cell reaction?",
   ["&Delta;G &gt; 0 and E<sub>cell</sub> &lt; 0", "&Delta;G &lt; 0 and E<sub>cell</sub> &gt; 0", "&Delta;G &gt; 0 and E<sub>cell</sub> &gt; 0", "&Delta;G &lt; 0 and E<sub>cell</sub> &lt; 0"],
   "<p>Electrolysis forces a non-spontaneous reaction with an external voltage. &Delta;G = &minus;nFE keeps the two signs opposite.</p>")

mc("echem-12", "echem", 2, "L29 &middot; notation",
   "What is the cell notation for the cell running Mg + 2Ag<sup>+</sup> &rarr; Mg<sup>2+</sup> + 2Ag?",
   ["Mg(s) | Mg<sup>2+</sup>(aq) || Ag<sup>+</sup>(aq) | Ag(s)", "Ag(s) | Ag<sup>+</sup>(aq) || Mg<sup>2+</sup>(aq) | Mg(s)", "Mg(s) || Mg<sup>2+</sup>(aq) | Ag<sup>+</sup>(aq) || Ag(s)", "Mg<sup>2+</sup>(aq) | Mg(s) || Ag(s) | Ag<sup>+</sup>(aq)"],
   "<p>Anode (oxidation, Mg) on the left, cathode on the right; | marks a phase boundary and || the salt bridge.</p>")

mc("echem-13", "echem", 1, "L29 &middot; SHE",
   "What defines the standard hydrogen electrode?",
   ["Pt electrode, 1 M H<sup>+</sup>, H<sub>2</sub> at 1 atm; assigned E&deg; = 0 V", "Solid hydrogen in pure water; E&deg; = 1.23 V", "A zinc rod in 1 M acid; E&deg; = 0 V", "Any electrode at 0 &deg;C"],
   "<p>Only differences of potential can be measured, so this half-reaction (2H<sup>+</sup> + 2e<sup>&minus;</sup> &rlarr; H<sub>2</sub>) is chosen as zero.</p>")

num("echem-14", "echem", 1, "L29 &middot; cell potential",
    "E&deg;(Ag<sup>+</sup>/Ag) = +0.80 V and E&deg;(Ni<sup>2+</sup>/Ni) = &minus;0.26 V. What is the standard potential (V) of the galvanic cell made from them?",
    1.06, "V", "<p>Higher E&deg; is the cathode (Ag). E = 0.80 &minus; (&minus;0.26) = <b>1.06 V</b>.</p>", atol=0.005, text="1.06 V")

num("echem-15", "echem", 2, "Rec 21 problem 2b",
    "For Mg(s) + 2Ag<sup>+</sup> &rarr; Mg<sup>2+</sup> + 2Ag(s), with E&deg;(Mg<sup>2+</sup>/Mg) = &minus;2.38 V and E&deg;(Ag<sup>+</sup>/Ag) = 0.80 V, find E&deg;<sub>cell</sub> (V).",
    3.18, "V", "<p>E = 0.80 &minus; (&minus;2.38) = <b>3.18 V</b>. The coefficient 2 in front of Ag<sup>+</sup> does <em>not</em> double its potential.</p>", atol=0.005, hint="Do not multiply a potential by a coefficient.", text="3.18 V")

mc("echem-16", "echem", 2, "reading the table",
   "Using E&deg;(Cu<sup>2+</sup>/Cu) = +0.34 V, E&deg;(Zn<sup>2+</sup>/Zn) = &minus;0.76 V and E&deg;(H<sup>+</sup>/H<sub>2</sub>) = 0: which metal dissolves spontaneously in 1 M strong acid, giving off H<sub>2</sub>?",
   ["Zinc only", "Copper only", "Both", "Neither"],
   "<p>With H<sup>+</sup> as the cathode: Zn gives E = 0 &minus; (&minus;0.76) = +0.76 V (spontaneous); Cu gives 0 &minus; 0.34 = &minus;0.34 V (not).</p>")

mc("echem-17", "echem", 2, "L29 table",
   "Which of these is the strongest <b>oxidizing agent</b> under standard conditions? F<sub>2</sub> (E&deg; = 2.87 V), Ag<sup>+</sup> (0.80), Cu<sup>2+</sup> (0.34), Zn<sup>2+</sup> (&minus;0.76).",
   ["F<sub>2</sub>", "Ag<sup>+</sup>", "Cu<sup>2+</sup>", "Zn<sup>2+</sup>"],
   "<p>An oxidizing agent takes electrons, so it is itself reduced: the more positive the reduction potential, the stronger.</p>")

g = -2 * F * 1.10 / 1000
num("echem-18", "echem", 2, "L29 &Delta;G = &minus;nFE",
    "The Zn + Cu<sup>2+</sup> cell has E&deg; = 1.10 V. What is &Delta;G&deg; in kJ/mol? (F = 96,485 C/mol)",
    g, "kJ/mol", "<p>n = 2. &Delta;G&deg; = &minus;(2)(96485)(1.10) J = <b>%s kJ/mol</b>.</p>" % fmt(g, 3), hint="C &times; V = J.", text="%s kJ/mol" % fmt(g, 3))

g2 = -2 * F * 3.18 / 1000
num("echem-19", "echem", 2, "Rec 21 problem 2c",
    "Calculate &Delta;G&deg; (kJ/mol) for Mg + 2Ag<sup>+</sup> &rarr; Mg<sup>2+</sup> + 2Ag, E&deg; = 3.18 V.",
    g2, "kJ/mol", "<p>&Delta;G&deg; = &minus;nFE&deg; = &minus;(2)(96485)(3.18) = <b>%s kJ/mol</b>. Negative, as it must be for a galvanic cell (the posted Rec 21 solution drops the minus sign).</p>" % fmt(g2, 3), hint="Watch the sign.", text="%s kJ/mol" % fmt(g2, 3))

dg = 1250 - 1200 * 0.751
num("echem-20", "echem", 2, "Rec 21 problem 1b",
    "Per mole of Al made from alumina and carbon at 1200 K, &Delta;H = 1250 kJ and &Delta;S = 751 J/K. What is &Delta;G (kJ)?",
    dg, "kJ", "<p>&Delta;G = &Delta;H &minus; T&Delta;S = 1250 &minus; (1200)(0.751) = <b>%.1f kJ</b>. Positive: it must be driven electrically.</p>" % dg, hint="Convert &Delta;S to kJ/K.", text="%.1f kJ" % dg)

e_h = -dg * 1000 / (3 * F)
num("echem-21", "echem", 3, "Rec 21 problem 1c",
    "For that aluminum process (&Delta;G = +%.1f kJ per mol Al, Al<sup>3+</sup> &rarr; Al), what is the cell potential E (V)?" % dg,
    e_h, "V", "<p>n = 3 per Al. E = &minus;&Delta;G/(nF) = &minus;%d/(3 &times; 96485) = <b>%s V</b>. At least this much voltage must be supplied.</p>" % (round(dg * 1000), fmt(e_h, 4)), atol=0.01, hint="n is 3; keep the sign.", text="%s V" % fmt(e_h, 4))

lnk = 2 * F * 1.10 / (R * 298)
num("echem-22", "echem", 3, "L29 &middot; E&deg; and K",
    "For the Zn&ndash;Cu cell (E&deg; = 1.10 V, n = 2) at 298 K, what is ln K?",
    lnk, "", "<p>E&deg; = (RT/nF) ln K &rArr; ln K = nFE&deg;/RT = (2)(96485)(1.10)/(8.314 &times; 298) = <b>%s</b>, so K &asymp; 10<sup>37</sup>: essentially complete.</p>" % fmt(lnk, 3), text=fmt(lnk, 3))

en = 1.10 - (0.0591 / 2) * math.log10(1.0 / 0.010)
num("echem-23", "echem", 2, "Nernst",
    "A Zn&ndash;Cu cell (E&deg; = 1.10 V) at 298 K has [Zn<sup>2+</sup>] = 1.0 M and [Cu<sup>2+</sup>] = 0.010 M. What is E (V)?",
    en, "V", "<p>Zn + Cu<sup>2+</sup> &rarr; Zn<sup>2+</sup> + Cu: Q = [Zn<sup>2+</sup>]/[Cu<sup>2+</sup>] = 100. E = 1.10 &minus; (0.0591/2)(2) = <b>%.3f V</b>.</p>" % en, atol=0.005, tol=0.003, hint="Solids are left out of Q.", text="%.3f V" % en)

q = 0.10 / 0.010 ** 2
en2 = 3.18 - (0.0591 / 2) * math.log10(q)
num("echem-24", "echem", 3, "Nernst",
    "For Mg + 2Ag<sup>+</sup> &rarr; Mg<sup>2+</sup> + 2Ag (E&deg; = 3.18 V) at 298 K, [Mg<sup>2+</sup>] = 0.10 M and [Ag<sup>+</sup>] = 0.010 M. Find E (V).",
    en2, "V", "<p>Q = [Mg<sup>2+</sup>]/[Ag<sup>+</sup>]&sup2; = 0.10/10<sup>&minus;4</sup> = 1000. E = 3.18 &minus; (0.0591/2)(3) = <b>%.3f V</b>.</p>" % en2, atol=0.005, tol=0.003, hint="Ag<sup>+</sup> is squared.", text="%.3f V" % en2)

mc("echem-25", "echem", 2, "Nernst &middot; concept",
   "A battery is completely &ldquo;dead&rdquo;. Which is true?",
   ["E = 0 and Q = K (equilibrium)", "E&deg; = 0", "&Delta;G&deg; = 0", "Q = 1"],
   "<p>At equilibrium there is no driving force: &Delta;G = 0, so E = 0. E&deg; is a fixed property of the reaction and does not change.</p>")

mc("echem-26", "echem", 1, "L29 &middot; batteries",
   "While a rechargeable battery is being <b>charged</b>, it behaves as&hellip;",
   ["an electrolytic cell", "a galvanic cell", "a fuel cell", "a salt bridge"],
   "<p>Charging uses outside electricity to drive the reaction backwards (non-spontaneous). Discharging is galvanic.</p>")

mc("echem-27", "echem", 2, "L29 &middot; fuel cell",
   "In the hydrogen fuel cell, what happens at the anode?",
   ["2H<sub>2</sub> &rarr; 4H<sup>+</sup> + 4e<sup>&minus;</sup>", "O<sub>2</sub> + 4H<sup>+</sup> + 4e<sup>&minus;</sup> &rarr; 2H<sub>2</sub>O", "2H<sub>2</sub>O &rarr; 2H<sub>2</sub> + O<sub>2</sub>", "4H<sup>+</sup> + 4e<sup>&minus;</sup> &rarr; 2H<sub>2</sub>"],
   "<p>The fuel is oxidized at the anode; oxygen is reduced at the cathode.</p>")

mc("echem-28", "echem", 2, "L29 &middot; fuel cell",
   "Why does a real hydrogen fuel cell give about 0.9 V instead of 1.23 V?",
   ["Reducing oxygen is slow (a kinetic barrier)", "Hydrogen is not a fuel", "Faraday&rsquo;s constant changes", "The standard value is wrong"],
   "<p>Thermodynamics allows 1.23 V; kinetics (the slow O<sub>2</sub> reduction) costs part of it. Electrolysing water likewise needs extra, about 1.5 V.</p>")

num("echem-29", "echem", 2, "L29 &middot; batteries (practice numbers)",
    "In a lead&ndash;acid cell the cathode half-reaction has E&deg; = 1.69 V (PbO<sub>2</sub> &rarr; PbSO<sub>4</sub>) and the anode couple PbSO<sub>4</sub>/Pb has E&deg; = &minus;0.36 V. What is E&deg;<sub>cell</sub> (V)?",
    2.05, "V", "<p>1.69 &minus; (&minus;0.36) = <b>2.05 V</b>. (Extra: six cells in series make a 12 V car battery.)</p>", atol=0.005, text="2.05 V")

num("echem-30", "echem", 1, "L29 &middot; iron&ndash;air",
    "A grid battery must deliver 10 MW continuously for 100 hours. How much energy must it store, in MWh?",
    1000, "MWh", "<p>Duration = stored energy &divide; power, so energy = 10 MW &times; 100 h = <b>1000 MWh</b> (ignoring losses).</p>", text="1000 MWh")

mc("echem-31", "echem", 1, "L29 &middot; iron&ndash;air",
   "In an iron&ndash;air battery during <b>discharge</b>&hellip;",
   ["iron is oxidized and oxygen from air is reduced", "iron is reduced and oxygen is released", "electricity is consumed", "&Delta;G is positive"],
   "<p>Discharge is the spontaneous direction: the iron &ldquo;rusts&rdquo;. Charging reverses it and regenerates iron.</p>")

mc("echem-32", "echem", 2, "L29 &middot; electroplating",
   "To gold-plate a ring in an electrolytic bath, the ring must be the&hellip;",
   ["cathode, so that gold ions are reduced onto it", "anode, so that it is oxidized", "salt bridge", "reference electrode"],
   "<p>Au<sup>+</sup> + e<sup>&minus;</sup> &rarr; Au happens at the cathode. The gold anode is oxidized and replenishes the solution.</p>")

selfq("echem-33", "echem", 2, "explain",
      "A classmate says: &ldquo;I wrote the equation twice as large, so the cell voltage doubles.&rdquo; Explain what actually doubles and what does not.",
      "<p><b>E does not change</b>: voltage is energy <em>per coulomb</em>. Doubling the equation doubles <b>n</b> (electrons) and therefore doubles <b>&Delta;G = &minus;nFE</b>, the total energy. K is squared, consistent with E&deg; = (RT/nF) ln K.</p>")
