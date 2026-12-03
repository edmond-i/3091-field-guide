#!/usr/bin/env python3
"""Rebuild everything that is generated from the practice-question bank.

    python3 tools/build_practice.py            # from the repo root

Reads tools/practice_bank_*.py and rewrites
  * the "Check yourself" blocks between <!--PQ:begin unitN--> ... <!--PQ:end unitN--> in index.html
  * the shared CSS / JS between the PQ-CSS and PQ-JS markers in index.html
  * quiz-review.html (the stand-alone quiz-prep page, includes every question)

To add a question: append it to the right tools/practice_bank_*.py with num(), mc() or selfq(),
then run this script. See CONTRIBUTING.md.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import practice_lib as L  # noqa: E402

for letter in "abcdefghijklmn":
    exec(compile(open(os.path.join(HERE, "practice_bank_%s.py" % letter)).read(), "practice_bank_%s.py" % letter, "exec"), {"__name__": "bank"})

# ---------------------------------------------------------------- inline subsets for the Field Guide
INLINE = {
    "unit1": ["gas-1", "gas-2", "gas-5", "gas-6", "bohr-1", "bohr-2", "bohr-3", "bohr-6"],
    "unit2": ["config-1", "config-2", "config-3", "config-4", "config-6", "trends-1", "trends-2", "trends-4", "trends-5", "trends-6"],
    "unit3": ["ionic-1", "ionic-2", "ionic-3", "ionic-4", "ionic-5", "ionic-7"],
    "unit4": ["lewis-1", "lewis-2", "lewis-7", "lewis-8"],
    "unit5": ["lewis-3", "lewis-4", "lewis-5", "lewis-9", "vsepr-1", "vsepr-2", "vsepr-3", "vsepr-4", "vsepr-6", "vsepr-7", "vsepr-10", "vsepr-11", "vsepr-12"],
    "unit6": ["hybmo-1", "hybmo-2", "hybmo-3", "hybmo-4", "hybmo-5", "hybmo-6", "hybmo-8", "hybmo-9"],
    "unit7": ["imf-1", "imf-2", "imf-3", "imf-4", "imf-5", "imf-7"],
    "unit8": ["bands-1", "bands-2", "bands-3", "bands-4", "bands-5", "bands-6", "bands-7", "bands-8", "bands-11", "bands-12", "bands-15", "bands-16"],
    "unit9": ["lattice-1", "lattice-2", "lattice-3", "lattice-5", "lattice-7", "lattice-9", "lattice-16", "lattice-17", "miller-1", "miller-3", "miller-5", "miller-7", "miller-9", "miller-14", "miller-15", "miller-16", "miller-17", "miller-19", "miller-21"],
    "unit10": ["defects-1", "defects-2", "defects-3", "defects-4", "defects-6", "defects-7", "defects-8", "defects-9", "defects-15", "defects-16", "defects-17"],
    "unit12": ["kinetics-1", "kinetics-2", "kinetics-3", "kinetics-4", "kinetics-5", "kinetics-6", "kinetics-7", "kinetics-8", "kinetics-9", "kinetics-10", "kinetics-11", "kinetics-12", "kinetics-13", "kinetics-16", "kinetics-17", "kinetics-21", "kinetics-22"],
    "unit13": ["laws-2", "laws-3", "laws-4", "laws-5", "laws-6", "laws-7", "laws-8", "laws-10", "laws-11", "laws-13", "thermo-1", "thermo-2", "thermo-3", "thermo-4", "thermo-5", "thermo-7", "thermo-8", "thermo-10"],
    "unit14": ["equil-1", "equil-2", "equil-3", "equil-4", "equil-6", "equil-7", "equil-9", "equil-10", "equil-12", "equil-14", "equil-15", "equil-17", "equil-19", "equil-20", "equil-22", "equil-23", "equil-26", "equil-28", "equil-29", "equil-33", "equil-34", "equil-36", "equil-37"],
    "unit15": ["catalysis-1", "catalysis-2", "catalysis-4", "catalysis-6", "catalysis-7", "catalysis-8", "catalysis-10", "catalysis-12", "catalysis-13", "catalysis-14", "catalysis-16", "catalysis-17", "catalysis-18", "catalysis-19", "catalysis-24", "catalysis-26", "catalysis-29", "catalysis-31", "catalysis-33"],
    "unit16": ["solutions-1", "solutions-2", "solutions-3", "solutions-4", "solutions-5", "solutions-7", "solutions-9", "solutions-10", "solutions-11", "solutions-13", "solutions-14"],
    "unit17": ["acidbase-1", "acidbase-3", "acidbase-4", "acidbase-5", "acidbase-7", "acidbase-8", "acidbase-11", "acidbase-13", "acidbase-14", "acidbase-16", "acidbase-17", "acidbase-18", "acidbase-21", "acidbase-22", "acidbase-23", "acidbase-24", "acidbase-26", "acidbase-28"],
    "unit18": ["ksp-1", "ksp-2", "ksp-3", "ksp-4", "ksp-5", "ksp-7", "ksp-9", "ksp-10", "ksp-11", "ksp-13", "ksp-15", "ksp-16", "ksp-18", "ksp-19", "ksp-20", "ksp-22", "ksp-25"],
    "unit19": ["echem-%d" % i for i in (1, 3, 5, 6, 8, 9, 10, 11, 12, 15, 16, 19, 21, 23, 25, 27, 30, 33)],
    "unit20": ["phase-%d" % i for i in (1, 3, 4, 6, 7, 8, 9, 10, 12, 14, 16)],
    "unit21": ["binary-%d" % i for i in (3, 5, 7, 9, 12, 13, 14, 15, 16, 18, 20, 23, 24, 25, 26, 31, 32)],
    "unit11": ["diffusion-1", "diffusion-3", "diffusion-4", "diffusion-5", "diffusion-6", "diffusion-7", "diffusion-11", "diffusion-12"],
}
LEADS = {
    "unit1": "Cover the solutions, write your answer on paper first, <em>then</em> press Check. Quiz 1 is exactly this kind of problem.",
    "unit2": "Quiz 2 mixes configurations, quantum numbers and trend arrows. If you miss one, re-read the recipe in the box above and retry tomorrow.",
    "unit3": "Quiz 3: ion charges, the NaCl picture, &ldquo;which structure?&rdquo; and the Born&ndash;Haber steps.",
    "unit4": "Count electrons, then draw. Get these right before moving to shapes.",
    "unit5": "Dipoles, bond strength and the Lewis &rarr; AXE &rarr; shape chain from Quiz 4.",
    "unit6": "Hybridization is a counting recipe; MO bond order is a subtraction. Practise both until they are automatic.",
    "unit7": "One-point quiz questions. Use the decision path: ions, H-bond, polar shape, otherwise dispersion.",
    "unit8": "Quiz 5: match the diagram, say what strain does to the gap, n- or p-type, and convert a gap to a wavelength.",
    "unit9": "Quiz 6 starts here: a from r, packing and density, then Miller indices and Bragg&rsquo;s law.",
    "unit10": "Mostly one-sentence reasons. Say <em>why</em>, because the rubrics award a point for the reason.",
    "unit12": "Rates and mechanisms: do the arithmetic first, then the reasoning questions. Past Quiz 7 (2024) is this kind of question.",
    "unit13": "First the Rec 16 bookkeeping (W = &minus;P&Delta;V, &Delta;H from formation values, entropy and the three laws), then spontaneity: sign table, &Delta;G = &Delta;H &minus; T&Delta;S with correct units, and what &Delta;G does and does not tell you.",
    "unit14": "Equilibrium: write K, compare Q with K, convert &Delta;G&deg; to K, then a RICE table. Quiz 8 (2024) is this kind of question.",
    "unit15": "Catalysis: what a catalyst does and does not change, why Haber&ndash;Bosch is run the way it is, and the three kinds of catalyst. Quiz 8 (2024) asks about catalysts.",
    "unit16": "Solutions: the three-step enthalpy picture, like dissolves like, and unit conversions (molality vs molarity).",
    "unit17": "Acids and bases: definitions, conjugate pairs, pH arithmetic, K<sub>a</sub> and pK<sub>a</sub>, Henderson&ndash;Hasselbalch and titration curves (Rec 19 problems 1&ndash;4 are here).",
    "unit18": "K<sub>sp</sub> and molar solubility, Q vs K<sub>sp</sub>, the common-ion effect, pH and complexation (Rec 20 problems 1&ndash;3 are here).",
    "unit19": "Redox bookkeeping, balancing, cell potentials, &Delta;G = &minus;nFE and the Nernst equation (Rec 21 problems 1&ndash;2 are here).",
    "unit20": "Read the one-component diagram, then count degrees of freedom with F = C &minus; P + Z (Rec 22 problem 1 is here).",
    "unit21": "Tie lines, the lever rule, eutectics and steel. Draw the tie line on paper before you calculate (Rec 22 problems 2&ndash;3 are here).",
    "unit11": "L20 is light on equations; these questions practise the logic (and the standard Arrhenius / &radic;(Dt) forms, tagged extra).",
}
QUIZ_PAGE = "quiz-review.html"

# ---------------------------------------------------------------- quiz-review extras
SLIPS = {
    "gas": ["Using 1 g/mol for H<sub>2</sub> / 16 for O<sub>2</sub> instead of the diatomic molar mass.", "Celsius in PV = nRT.", "Linear conversion factor for a volume (cube it)."],
    "bohr": ["Forgetting to square Z, or using the ion charge instead of Z.", "Swapping n<sub>i</sub> and n<sub>f</sub>: the sign flips.", "Thinking high energy = long wavelength."],
    "config": ["Putting 3d before 4s when removing electrons.", "Pairing electrons before every 3d box has one (Hund).", "Different m<sub>l</sub> for the two electrons in one orbital."],
    "trends": ["Reversing the radius direction.", "Forgetting Be &gt; B and N &gt; O.", "Comparing ions with different electron counts."],
    "ionic": ["Reading the subscript as the charge (K<sub>2</sub>O).", "Mixing up ionization energy (metal) and electron affinity (nonmetal).", "Forgetting the &frac12; for the diatomic."],
    "lewis": ["Missing the extra electrons of a negative charge.", "Expanding the octet of C, N, O or F.", "Calling a bond &ldquo;ionic&rdquo; when it is polar covalent."],
    "vsepr": ["Answering with the electron geometry instead of the shape.", "Counting a double bond as two groups.", "Placing lone pairs next to each other in a 6-group molecule."],
    "hybmo": ["Forgetting the &frac12; in bond order.", "Counting double/triple bonds as several groups for hybridization.", "Antibonding drawn below bonding."],
    "imf": ["Answering &ldquo;covalent bond&rdquo; (that is inside the molecule).", "Answering dipole&ndash;dipole when an N&ndash;H / O&ndash;H / H&ndash;F is present.", "Calling a symmetric molecule (CF<sub>4</sub>) polar."],
    "bands": ["Swapping germanium and diamond (compare gap sizes).", "Reversing n and p.", "eV with joules in &lambda; = hc/E."],
    "lattice": ["Using the wrong touching line (edge / body diagonal / face diagonal).", "Counting atoms instead of lattice points.", "Forgetting &radic;2 in the (110) area."],
    "miller": ["Calculator in radians.", "Using 2&theta; as &theta; (or the reverse).", "Using d = a instead of a/&radic;(h&sup2;+k&sup2;+l&sup2;)."],
    "defects": ["&ldquo;Softer&rdquo; after hammering (confusing it with annealing).", "Substitutional for a small atom like C.", "Thinking glass melts at one temperature."],
    "kinetics": ["Using the stoichiometric coefficients as the rate-law exponents for a reaction that is not elementary.", "Forgetting that 1/[A] vs t has slope +k (not &minus;k).", "kJ vs J with R in the Arrhenius calculation; reading &lsquo;steeper&rsquo; as &lsquo;faster&rsquo;."],
    "thermo": ["Mixing J/K and kJ in &Delta;G = &Delta;H &minus; T&Delta;S.", "Thinking &Delta;G &lt; 0 means the reaction is fast.", "Using Celsius for T."],
    "equil": ["Writing K as reactants over products.", "Comparing Q and K the wrong way round (Q &lt; K goes right).", "Leaving the factor of 2 or the square out, or using kJ with R in J."],
    "laws": ["Getting the sign of W wrong (work done on the system is +).", "Forgetting the stoichiometric coefficient in &Sigma;&Delta;H&deg;<sub>f</sub>, or products &minus; reactants reversed.", "Calling heat or work a state function."],
    "catalysis": ["Saying a catalyst changes K, &Delta;G or the equilibrium yield.", "Mixing up homogeneous (same phase) and heterogeneous (different phase).", "Forgetting that high T lowers K for an exothermic reaction like NH<sub>3</sub> synthesis."],
    "solutions": ["Using kg of solution instead of kg of solvent for molality.", "Saying &Delta;H<sub>soln</sub> &gt; 0 means it cannot dissolve (entropy can pay).", "Assuming solubility always rises (or falls) with T from the sign of &Delta;H alone."],
    "acidbase": ["Reversing the sign in pH = &minus;log[H<sup>+</sup>] or forgetting pOH.", "Putting acid over base in Henderson&ndash;Hasselbalch.", "Assuming every equivalence point is at pH 7."],
    "ksp": ["Reporting x instead of [ion] (3x and 2x for Ca<sub>3</sub>(PO<sub>4</sub>)<sub>2</sub>).", "Comparing K<sub>sp</sub> across different formula types.", "Forgetting to dilute on mixing before computing Q."],
    "echem": ["Multiplying E&deg; by a coefficient.", "Dropping the minus sign in &Delta;G = &minus;nFE.", "Flipping the anode&rsquo;s sign and then subtracting it as well."],
    "phase": ["Using Z = 1 on a pressure&ndash;temperature diagram (it is 2).", "Counting components when the question needs phases.", "Expecting supercooled or supersaturated states on the diagram."],
    "binary": ["Using the near arm instead of the far arm in the lever rule.", "Quoting the overall composition as the composition of a phase.", "Calling a solid &rarr; two solids reaction a eutectic."],
    "diffusion": ["Q in kJ with R in J.", "Reading &ldquo;steeper&rdquo; as &ldquo;faster&rdquo;.", "Forgetting that depth goes as the square root of time."],
}
QUIZMAP = [
    ("Quiz 1", "gas, bohr", "L01&ndash;L03", "PV = nRT &rarr; grams; hydrogen-like Rydberg energy; visible or not (10 pts)"),
    ("Quiz 2", "config, trends", "L04&ndash;L06", "configuration, box diagram, quantum numbers, cation charge, three trend arrows"),
    ("Quiz 3", "ionic, lewis", "L07&ndash;L09", "Lewis dots + oxidation states (K<sub>2</sub>O), NaCl picture, which solid is rock salt, Born&ndash;Haber labels"),
    ("Quiz 4", "vsepr, hybmo, imf", "L10&ndash;L13", "XeF<sub>4</sub> Lewis + AXE + shape; H<sub>2</sub> MO diagram + bond order; strongest IMF"),
    ("Quiz 5", "bands", "L14&ndash;L15", "match bands to Au / Ge / diamond; strained-Si gap; n- or p-type; LED wavelength"),
    ("Quiz 6", "lattice, miller, defects", "L16&ndash;L18", "BCC planar density; equivalent planes; Bragg&rsquo;s law; interstitial vs substitutional; work hardening"),
    ("Quiz 7", "kinetics", "L21&ndash;L22", "label lines on a log k vs 1/T plot by E<sub>a</sub>; what removing a catalyst does; why a cold catalytic converter pollutes; energy balance (J, kJ, MJ)"),
    ("Quiz 8", "equil, thermo, catalysis", "L23&ndash;L25", "RICE table and K; Q vs K and which way it shifts; Le Ch&acirc;telier and the catalyst; K and &Delta;G&deg; (2024: Sabatier volcano, CO vs O<sub>2</sub> in hemoglobin)"),
    ("L26&ndash;L28 topics", "solutions, acidbase, ksp", "L26&ndash;L28", "solutions, pH and K<sub>a</sub>, titration, K<sub>sp</sub> (not one of the past quizzes in the folder)"),
    ("Quiz 9", "phase, binary", "L30&ndash;L31", "iron&ndash;carbon diagram: phases at a point, degrees of freedom, what changes on cooling (2024 also asked about eutectic free-energy curves, which the 2026 lectures here do not cover)"),
    ("L29 topics", "echem", "L29, Rec 21", "oxidation states, balancing, cell potential, &Delta;G = &minus;nFE, Nernst, batteries"),
]

TOPIC_ORDER = ["gas", "bohr", "config", "trends", "ionic", "lewis", "vsepr", "hybmo", "imf", "bands", "lattice", "miller", "defects", "diffusion", "kinetics", "laws", "thermo", "equil", "catalysis", "solutions", "acidbase", "ksp", "echem", "phase", "binary"]
UNIT_OF_TOPIC = {k: v["unit"] for k, v in L.TOPICS.items()}


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f:
        f.write(s)


def replace_between(s, begin, end, new, keep_markers=True):
    i = s.index(begin)
    j = s.index(end, i)
    if keep_markers:
        return s[:i + len(begin)] + new + s[j:]
    return s[:i] + new + s[j + len(end):]


def build_index():
    s = read("index.html")
    byid = {q["id"]: q for q in L.BANK}
    for unit, ids in INLINE.items():
        qs = [byid[i] for i in ids]
        block = L.render_block("Check yourself", LEADS[unit] + ' <a href="%s">All questions on this topic and timed quizzes &rarr;</a>' % QUIZ_PAGE, qs)
        s = replace_between(s, "<!--PQ:begin %s-->" % unit, "<!--PQ:end %s-->" % unit, block)
    css = read("tools/practice.css")
    s = replace_between(s, "/*PQ-CSS-BEGIN*/", "/*PQ-CSS-END*/", "\n" + css + "\n  ")
    js = read("tools/practice.js")
    s = replace_between(s, "<!--PQ-JS-BEGIN-->", "<!--PQ-JS-END-->", "<script>\n" + js + "\n</script>")
    write("index.html", s)
    return len(INLINE), sum(len(v) for v in INLINE.values())


def build_quiz_page():
    idx = read("index.html")
    base_css = re.search(r"<style>(.*?)</style>", idx, re.S).group(1)
    # drop the generated practice css from the base (it is added again below) and the shell grid, which this page does not use
    base_css = re.sub(r"/\*PQ-CSS-BEGIN\*/.*?/\*PQ-CSS-END\*/", "", base_css, flags=re.S)
    css = base_css + "\n" + read("tools/practice.css") + """
  .qr-shell{max-width:880px;margin:0 auto;padding:20px 16px 90px;}
  .qr-shell .hero{margin-bottom:18px;}
  .qr-nav{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px;}
  .qr-nav a{font-family:"IBM Plex Mono",monospace;font-size:12px;padding:5px 11px;border:1px solid var(--line);border-radius:999px;color:var(--ink-soft);text-decoration:none;background:var(--raised);}
  .qr-nav a:hover{border-color:var(--accent);color:var(--accent-ink);}
  .qr-recipe{border-left:4px solid var(--c,var(--accent));padding:8px 14px;background:var(--raised);border-radius:0 10px 10px 0;margin:6px 0 10px;font-size:16px;}
  .qr-slips{font-size:15px;color:var(--ink-soft);margin:0 0 14px;}
  .qr-slips b{color:var(--warn);}
  .qr-map td,.qr-map th{vertical-align:top;}
  .qr-presets{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px;}
"""
    topics = [t for t in TOPIC_ORDER if L.by_topic(t)]
    nav = "".join('<a href="#t-%s">%s</a>' % (t, L.TOPICS[t]["title"]) for t in topics)
    sections = []
    for t in topics:
        info = L.TOPICS[t]
        unit = info["unit"]
        qs = L.by_topic(t)
        slips = "".join("<li>%s</li>" % x for x in SLIPS.get(t, []))
        sections.append(
            '<section class="pq-topic" id="t-%s"><h3 class="topic" style="--c:var(--accent)">%s</h3>'
            '<div class="qr-recipe"><b>%s &middot; the recipe.</b> %s <a href="index.html#%s">Read the full explanation &rarr;</a></div>'
            '<p class="qr-slips"><b>Typical slips:</b></p><ul class="qr-slips">%s</ul>%s</section>' % (
                t, info["title"], info["quiz"], info["recipe"], unit, slips, "".join(L.render_question(q) for q in qs)))
    qmap_rows = "".join(
        '<tr><td><b>%s</b></td><td>%s</td><td class="wrap">%s</td></tr>' % (
            q, ", ".join('<a href="#t-%s">%s</a>' % (x.strip(), x.strip()) for x in tp.split(",")), desc + " <span class=\"small\">(" + lec + ")</span>")
        for q, tp, lec, desc in QUIZMAP)
    topic_checks = "".join('<label><input type="checkbox" value="%s"> %s</label>' % (t, L.TOPICS[t]["title"].split(":")[0]) for t in topics)
    topic_chips = '<button class="pq-chip on" data-f="topic" data-v="all" type="button">all</button>' + "".join(
        '<button class="pq-chip" data-f="topic" data-v="%s" type="button">%s</button>' % (t, t) for t in topics)
    total = len(L.BANK)
    nnum = sum(1 for q in L.BANK if q["kind"] != "self")
    body = """
<div class="qr-shell">
  <header class="hero">
    <div class="hero-eyebrow"><span class="dot"></span> MIT 3.091 &middot; Fall 2026 &middot; quiz prep</div>
    <h1>Quiz Review: <em>the page to open before any quiz</em></h1>
    <p class="sub">%d practice questions with worked solutions, grouped by what the quizzes actually ask. Every answer can be checked instantly, wrong answers go on your retry list, and a timed mode runs a 10-minute mock quiz drawn from the topics you choose. Modelled on the past quizzes in your Drive folder (Fall 2024, Q1&ndash;Q9) and on the recitations. The questions are written for this guide with new numbers (a few are close variants of a recitation problem and say so in their tag).</p>
    <div class="hero-stats"><span class="stat-pill"><b>%d</b> questions</span><span class="stat-pill"><b>%d</b> auto-checked</span><span class="stat-pill"><b>%d</b> topics</span><a class="stat-pill stat-link" href="exam3-prep.html">&#9733; Exam 3 prep</a><a class="stat-pill stat-link" href="exam2-prep.html">&#9733; Exam 2 prep</a><a class="stat-pill stat-link" href="index.html">&larr; the Field Guide</a></div>
  </header>

  <div class="pq-intro">
    <h3 class="topic" style="--c:var(--accent)">How a 3.091 quiz works (and how to score)</h3>
    <ul>
      <li><b>10 minutes, about 10 points, 4&ndash;5 parts.</b> Most parts are worth 1&ndash;3 points. Lowest quiz is dropped, but you do not know which one yet.</li>
      <li><b>Rubrics give points for steps</b>: &ldquo;identify the values&rdquo;, &ldquo;correct equation&rdquo;, &ldquo;answer&rdquo;. A wrong final answer with the right steps still scores. <b>Write the formula and the numbers, even if you are unsure.</b></li>
      <li><b>About half the points are recall in one line</b>: AXE number, shape, n- or p-type, strongest force, interstitial or substitutional, harder or softer. These are the cheapest points; drill them first.</li>
      <li>&ldquo;Briefly explain&rdquo; parts need a <em>reason</em>, not only the answer (strained Si has a smaller gap <em>because</em> longer bonds are weaker).</li>
      <li>Three habits fix most lost points: (1) units in every line, (2) degrees mode and &theta; vs 2&theta;, (3) answer exactly what was asked (shape vs electron geometry; charge vs subscript).</li>
    </ul>
    <h4>The past quizzes at a glance</h4>
    <div class="tscroll"><table class="data qr-map"><thead><tr><th>Quiz</th><th>Topics here</th><th class="wrap">What was asked</th></tr></thead><tbody>%s</tbody></table></div>
    <p class="small">The Fall 2024 files also contain a few answer-key slips (Quiz 2 &ldquo;half-full 3d&rdquo; for Co<sup>2+</sup>, Quiz 6 d<sub>110</sub>); the questions below flag them.</p>
  </div>

  <div class="pq-quizbox" id="pq-quiz">
    <h3>Timed mock quiz</h3>
    <p style="margin:0 0 6px">Random questions from the topics you tick (only auto-checked ones), solutions hidden until you submit or the clock ends. Real quizzes give you 10 minutes.</p>
    <div class="qr-presets"><button class="pq-chip" type="button" data-preset="gas,bohr">Quiz 1 style</button><button class="pq-chip" type="button" data-preset="config,trends">Quiz 2 style</button><button class="pq-chip" type="button" data-preset="ionic,lewis">Quiz 3 style</button><button class="pq-chip" type="button" data-preset="vsepr,hybmo,imf">Quiz 4 style</button><button class="pq-chip" type="button" data-preset="bands">Quiz 5 style</button><button class="pq-chip" type="button" data-preset="lattice,miller,defects">Quiz 6 style</button><button class="pq-chip" type="button" data-preset="kinetics,laws,thermo">Kinetics &amp; thermo</button><button class="pq-chip" type="button" data-preset="thermo,equil,catalysis">Quiz 8 style: equilibrium &amp; catalysis</button><button class="pq-chip" type="button" data-preset="solutions,acidbase,ksp">Solutions, acids &amp; K<sub>sp</sub></button><button class="pq-chip" type="button" data-preset="echem">Electrochemistry</button><button class="pq-chip" type="button" data-preset="phase,binary">Quiz 9 style: phase diagrams</button><button class="pq-chip" type="button" data-preset="kinetics,laws,thermo,equil,catalysis,solutions,acidbase,ksp" data-n="14" data-min="50">&#9733; Exam 3 mock (L21&ndash;L28)</button><button class="pq-chip" type="button" data-preset="lewis,vsepr,hybmo,imf,bands,lattice,miller,defects,diffusion" data-n="12" data-min="40">&#9733; Exam 2 mock (L10&ndash;L20)</button><button class="pq-chip" type="button" data-preset="all">everything</button></div>
    <div class="qz-row"><div id="qz-topics">%s</div></div>
    <div class="qz-row"><label>Questions <select id="qz-n"><option>4</option><option selected>5</option><option>8</option><option>10</option></select></label><label>Minutes <select id="qz-min"><option>5</option><option selected>10</option><option>15</option><option>20</option></select></label><button class="pq-btn" id="qz-start" type="button">Start</button><span id="qz-msg" class="small"></span></div>
  </div>

  <div class="qz-bar" id="pq-stage"><b id="qz-clock">10:00</b><span>Write each answer, then press Check. Solutions appear after you submit.</span><button class="pq-btn" id="qz-submit" type="button">Submit</button><button class="pq-btn" id="qz-quit" type="button">Quit</button></div>
  <div id="qz-result" hidden></div>

  <div class="pq-filters" id="pq-filters" data-topic="all" data-diff="all" data-state="all">
    <div class="pq-fgroup"><span class="pq-flabel">topic</span>%s</div>
    <div class="pq-fgroup"><span class="pq-flabel">level</span><button class="pq-chip on" data-f="diff" data-v="all" type="button">all</button><button class="pq-chip" data-f="diff" data-v="1" type="button">&#9679;&#9675;&#9675; warm-up</button><button class="pq-chip" data-f="diff" data-v="2" type="button">&#9679;&#9679;&#9675; quiz level</button><button class="pq-chip" data-f="diff" data-v="3" type="button">&#9679;&#9679;&#9679; harder</button></div>
    <div class="pq-fgroup"><span class="pq-flabel">show</span><button class="pq-chip on" data-f="state" data-v="all" type="button">all</button><button class="pq-chip" data-f="state" data-v="todo" type="button">not yet done</button><button class="pq-chip" data-f="state" data-v="retry" type="button">to retry</button></div>
  </div>
  <div class="qr-nav pq-nav"><span class="pq-flabel" style="align-self:center">jump to</span>%s</div>
  %s
  <p class="small">Progress is saved in this browser only (nothing is sent anywhere). The &ldquo;My practice&rdquo; button, bottom right, shows your progress by topic and your retry list.</p>
</div>
""" % (total, total, nnum, len(topics), qmap_rows, topic_checks, topic_chips, nav, "\n".join(sections))
    preset_js = """
(function(){
  var presets=document.querySelectorAll('[data-preset]');
  Array.prototype.forEach.call(presets,function(b){b.addEventListener('click',function(){
    var v=b.getAttribute('data-preset'),all=v==='all',set=v.split(',');
    Array.prototype.forEach.call(document.querySelectorAll('#qz-topics input'),function(i){i.checked=all?false:set.indexOf(i.value)>-1;});
    var n=document.getElementById('qz-n');var want=b.getAttribute('data-n')||'5';if(!Array.prototype.some.call(n.options,function(o){return o.value===want;})){var o=document.createElement('option');o.value=want;o.textContent=want;n.appendChild(o);}n.value=want;var m=document.getElementById('qz-min');var wm=b.getAttribute('data-min')||'10';if(!Array.prototype.some.call(m.options,function(o){return o.value===wm;})){var o2=document.createElement('option');o2.value=wm;o2.textContent=wm;m.appendChild(o2);}m.value=wm;document.getElementById('qz-start').click();
  });});
})();
"""
    page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>3.091 Quiz Review</title>\n'
            + re.search(r"(<link[^>]*fonts[^>]*>\s*)+", idx).group(0) +
            '<style>' + css + '</style>\n</head>\n<body>\n' + body +
            '<script>\n' + read("tools/practice.js") + '\n' + preset_js + '</script>\n</body>\n</html>\n')
    write("quiz-review.html", page)
    return total


if __name__ == "__main__":
    nb, nq = build_index()
    total = build_quiz_page()
    print("index.html: %d check-yourself blocks, %d inline questions" % (nb, nq))
    print("quiz-review.html: %d questions in %d topics" % (total, len([t for t in TOPIC_ORDER if L.by_topic(t)])))
