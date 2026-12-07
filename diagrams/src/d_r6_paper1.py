"""R6 — Paper 1, by part: the nine files of PaperDefs/ that state the paper, the `import` lines among them, and the
81 propositions of its main theorems, listed file by file.

Papers 2 to 4 have one start file each, drawn declaration by declaration (R3 to R5, paper.py). Paper 1 has a
start file that declares nothing and eight files under PaperDefs/P01/ with 350 declarations, so this diagram
draws a card for a file, an arrow for an `import` line, and a row of a table for a statement. Everything is read
at build time (lat.py); the records below are what the files are expected to give."""
import collections
import itertools
import re

import lat
import paper
from cards import arrows as draw_arrows
from cards import band, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "R6", "paper1"

W = 3400
G = 64
S = 13.5
VG = 110                  # between two rows of the files: the lane the arrows turn in
NC = 4

PAPER = 1
FILE = "PaperDefs/P01"
NS = "QL.P01."            # the namespace of the statements of the five parts; the tables leave it out

# The nine files: where each is drawn, (row, first column, columns) in a grid of four columns, and its colour. The
# diagram's own. A file stands below every file it imports.
PLACE = {
    "PaperDefs/P01/Notions": (0, 0, 2), "PaperDefs/P01/Hermitian": (0, 2, 1), "PaperDefs/P01/Cases": (0, 3, 1),
    "PaperDefs/P01/PartOne": (1, 0, 1), "PaperDefs/P01/PartTwo": (1, 1, 1), "PaperDefs/P01/PartThree": (1, 2, 1),
    "PaperDefs/P01/PartFour": (1, 3, 1),
    "PaperDefs/P01/PartFive": (2, 3, 1),
    "PaperDefs/P01": (3, 0, 4),
}
ACCENT = {"PaperDefs/P01": "brown", "PaperDefs/P01/Notions": "teal", "PaperDefs/P01/Hermitian": "green",
          "PaperDefs/P01/Cases": "grey", "PaperDefs/P01/PartOne": "blue", "PaperDefs/P01/PartTwo": "violet",
          "PaperDefs/P01/PartThree": "pink", "PaperDefs/P01/PartFour": "amber", "PaperDefs/P01/PartFive": "red"}
# The `import` lines among the nine files, (imported, importer). Exact: each is a line of the importer.
EXPECTED = [
    ("PaperDefs/P01/Cases", "PaperDefs/P01"), ("PaperDefs/P01/Hermitian", "PaperDefs/P01/PartThree"),
    ("PaperDefs/P01/Notions", "PaperDefs/P01/PartFour"), ("PaperDefs/P01/Notions", "PaperDefs/P01/PartOne"),
    ("PaperDefs/P01/Notions", "PaperDefs/P01/PartThree"), ("PaperDefs/P01/Notions", "PaperDefs/P01/PartTwo"),
    ("PaperDefs/P01/PartFive", "PaperDefs/P01"), ("PaperDefs/P01/PartFour", "PaperDefs/P01/PartFive"),
    ("PaperDefs/P01/PartOne", "PaperDefs/P01"), ("PaperDefs/P01/PartThree", "PaperDefs/P01"),
    ("PaperDefs/P01/PartTwo", "PaperDefs/P01"),
]
# The other files of the folder that each of the nine imports.
OUTSIDE = {
    "PaperDefs/P01": [],
    "PaperDefs/P01/Cases": ["CryptoDefs/Blocks", "CryptoDefs/Foundations", "CryptoDefs/Problem"],
    "PaperDefs/P01/Hermitian": ["PaperDefs/Common/Lattices"],
    "PaperDefs/P01/Notions": ["PaperDefs/Common/Lattices", "PaperDefs/Common/Programs"],
    "PaperDefs/P01/PartFive": [],
    "PaperDefs/P01/PartFour": ["PaperDefs/Common/Circuits"],
    "PaperDefs/P01/PartOne": [],
    "PaperDefs/P01/PartThree": [],
    "PaperDefs/P01/PartTwo": [],
}
# For each file: its declarations, those that a main theorem of the paper states, and the modules of Mathlib and
# other packages it imports.
COUNTS = {
    "PaperDefs/P01": (0, 0, 0),
    "PaperDefs/P01/Cases": (66, 8, 17),
    "PaperDefs/P01/Hermitian": (37, 0, 4),
    "PaperDefs/P01/Notions": (51, 0, 5),
    "PaperDefs/P01/PartFive": (69, 26, 8),
    "PaperDefs/P01/PartFour": (21, 7, 1),
    "PaperDefs/P01/PartOne": (7, 7, 0),
    "PaperDefs/P01/PartThree": (19, 6, 0),
    "PaperDefs/P01/PartTwo": (80, 27, 10),
}
# The propositions of the paper's 81 main theorems, by file, in the order of the Challenge file, which takes the
# files in this order. Without the namespace QL.P01 where they have it; those of Cases are in QL.Minimal.
STATED = {
    "PaperDefs/P01/PartOne": [
        "Theorem_1_1", "Theorem_1_4a", "Theorem_1_4b", "Theorem_1_4c", "Theorem_1_4d", "Corollary_1_5",
        "Remark_1_6b"],
    "PaperDefs/P01/PartTwo": [
        "Theorem_A", "GaussianOraclesExist", "Corollary_9_9", "Corollary_24_8", "Corollary_24_9", "Theorem_Ba",
        "Theorem_Bb", "Theorem_Bc", "Theorem_Bd", "Theorem_9_1", "Theorem_C", "Theorem_C_invertible", "Theorem_Da",
        "Theorem_Db", "Theorem_D_NTRU", "Abstract_smallRanks", "Abstract_allNoiseRates", "Abstract_densestSubmodule",
        "Abstract_moduleLWE", "Abstract_moduleSIS", "Theorem_10_1", "Corollary_11_4c", "FiltrationOraclesExist",
        "Statement_listDecoding", "Corollary_12_2", "Proposition_13_5a", "Proposition_13_5b"],
    "PaperDefs/P01/PartThree": [
        "Theorem_14_1", "Theorem_25_1a", "Theorem_25_1b", "Corollary_15_14", "Remark_24_10a", "Corollary_25_17"],
    "PaperDefs/P01/PartFour": [
        "Theorem_26_1a", "Theorem_26_1b", "ElementaryGatesExist", "Theorem_26_3", "Abstract_ideals",
        "Proposition_30_5", "Proposition_30_6"],
    "PaperDefs/P01/PartFive": [
        "Theorem_31_1", "Theorem_31_2a", "Theorem_31_2b", "Theorem_31_4", "Theorem_31_5",
        "Abstract_moduleIsometries", "Corollary_39_8", "Theorem_31_7a", "Theorem_31_7b", "Theorem_31_7c",
        "BarnesWallLatticesExist", "Abstract_barnesWall", "Theorem_38_3a", "Theorem_38_3b", "Theorem_38_3c",
        "Theorem_38_3d", "Corollary_38_4", "Theorem_38_5", "Abstract_lowerBoundsFail", "Statement_smallerBounds",
        "Theorem_40_3a", "Theorem_40_3b", "Theorem_40_3c", "Proposition_42_1", "Corollary_42_4", "Corollary_42_6a"],
    "PaperDefs/P01/Cases": [
        "QL.Minimal.RotationTheorem", "QL.Minimal.UnitVectorsFromGramTheorem", "QL.Minimal.ModuleSISTheorem",
        "QL.Minimal.ModuleLWEGeneral.AllRanksTheorem", "QL.Minimal.ModuleLWETheorem",
        "QL.Minimal.MLDSALike.KeyRecoveryInFamiliesTheorem", "QL.Minimal.MLKEMLike.KeyRecoveryInFamiliesTheorem",
        "QL.Minimal.MLKEMLike.MessageRecoveryInFamiliesTheorem"],
}
# The heading of level 2 a file's statements stand under, with how many under each.
SECTIONS = {
    "PaperDefs/P01/Cases": {"Further theorems": 4, "Main theorems, in short cases": 4},
    "PaperDefs/P01/PartFive": {"Further theorems": 7, "Main theorems": 19},
    "PaperDefs/P01/PartFour": {"Further theorems": 2, "Main theorems": 5},
    "PaperDefs/P01/PartOne": {"Further theorems": 1, "Main theorems": 6},
    "PaperDefs/P01/PartThree": {"Further theorems": 3, "Main theorems": 3},
    "PaperDefs/P01/PartTwo": {"Further theorems": 7, "Main theorems": 20},
}
# How many of a file's statements docs/INDEX.md lists under a printed number.
INDEXED = {"PaperDefs/P01/Cases": 0, "PaperDefs/P01/PartFive": 24, "PaperDefs/P01/PartFour": 6,
           "PaperDefs/P01/PartOne": 7, "PaperDefs/P01/PartThree": 6, "PaperDefs/P01/PartTwo": 22}
# The names read from the nine files that are not references Lean records (src/lean-refs.json, read from a
# build), (named, namer): misreadings of the reader, which NAMED counts all the same. And how many pairs the text
# of the nine files gives with a declaration of the graph's libraries, and how many references Lean records from
# the nine files that the text does not name.
NOT_RECORDED = [
    ("Crypto.Prog.length", "QL.P01.Theorem_Ba"), ("Crypto.qubits", "QL.LasVegasOn"),
    ("Crypto.uniform", "QL.P01.ModuleLWE.Numbers.Sampled"),
    ("Crypto.uniform", "QL.P01.ModuleLWE.Numbers.SampledForRounding"), ("QL.Negacyclic.map", "QL.P01.Theorem_D_NTRU"),
    ("QL.P01.form", "QL.P01.Approximates"), ("QL.P01.form", "QL.P01.Approximation"),
    ("QL.P01.form", "QL.P01.SamplingInstance"),
]
N_PAIRS = (1174, 792)
# How many declarations of each file the text of a file's declarations names, as lat.Proof.resolve reads a name:
# namer -> named -> count. Not read by eye.
NAMED = {
    "PaperDefs/P01/Cases": {"CryptoDefs/Blocks": 3, "CryptoDefs/Foundations": 4, "CryptoDefs/Probability": 2,
        "CryptoDefs/Problem": 4, "PaperDefs/P01/Cases": 58},
    "PaperDefs/P01/Hermitian": {"PaperDefs/Common/Encodings": 1, "PaperDefs/Common/Lattices": 2,
        "PaperDefs/P01/Hermitian": 25},
    "PaperDefs/P01/Notions": {"CryptoDefs/Foundations": 6, "PaperDefs/Common/Encodings": 2,
        "PaperDefs/Common/Lattices": 4, "PaperDefs/Common/Programs": 14, "PaperDefs/P01/Notions": 32},
    "PaperDefs/P01/PartFive": {"CryptoDefs/Foundations": 1, "PaperDefs/Common/Circuits": 2,
        "PaperDefs/Common/Encodings": 2, "PaperDefs/Common/Lattices": 2, "PaperDefs/P01/Notions": 21,
        "PaperDefs/P01/PartFive": 43, "PaperDefs/P01/PartFour": 7},
    "PaperDefs/P01/PartFour": {"CryptoDefs/Foundations": 2, "PaperDefs/Common/Circuits": 5,
        "PaperDefs/Common/Encodings": 3, "PaperDefs/Common/Lattices": 7, "PaperDefs/Common/Programs": 2,
        "PaperDefs/P01/Notions": 12, "PaperDefs/P01/PartFour": 14},
    "PaperDefs/P01/PartOne": {"PaperDefs/Common/Lattices": 1, "PaperDefs/P01/Notions": 15},
    "PaperDefs/P01/PartThree": {"PaperDefs/Common/Encodings": 2, "PaperDefs/Common/Lattices": 1,
        "PaperDefs/Common/Programs": 2, "PaperDefs/P01/Hermitian": 20, "PaperDefs/P01/Notions": 3,
        "PaperDefs/P01/PartThree": 13},
    "PaperDefs/P01/PartTwo": {"CryptoDefs/Foundations": 3, "CryptoDefs/Probability": 1,
        "PaperDefs/Common/Encodings": 3, "PaperDefs/Common/Lattices": 20, "PaperDefs/Common/Programs": 8,
        "PaperDefs/P01/Notions": 12, "PaperDefs/P01/PartTwo": 53},
}
# The bullets of docs/departures.md under "Paper 1".
N_DEPARTURES = 5


def build():
    p = lat.load()
    nine = [k for k in p.files if k == FILE or k.startswith(FILE + "/")]
    if set(nine) != set(PLACE):
        raise ValueError(f"R6: the files {FILE}.lean and {FILE}/*.lean are {sorted(nine)}; PLACE has {sorted(PLACE)}")
    nine = sorted(PLACE, key=lambda k: PLACE[k][:2])
    files = {k: p.files[k] for k in nine}
    info = next(x for x in p.papers if x["n"] == PAPER)
    if info["start"] != FILE:
        raise ValueError(f"R6: README.md says paper {PAPER} starts at {info['start']}, the diagram reads {FILE}")

    def short(name):
        return name[len(NS):] if name.startswith(NS) else name

    def base(k):
        return k.rsplit("/", 1)[-1]

    # ---------------------------------------------------------------------------------- what the files hold
    imports = sorted((a, b) for b in nine for a in files[b].imports if a in PLACE)
    if imports != sorted(EXPECTED):
        raise ValueError(f"R6: the import lines among the nine files and EXPECTED differ: "
                         f"{sorted(set(imports) ^ set(EXPECTED))}")
    beyond = {b: [a for a in files[b].imports if a not in PLACE] for b in sorted(PLACE)}
    if beyond != OUTSIDE:
        raise ValueError(f"R6: beyond the nine, the files import {beyond}; the diagram says {OUTSIDE}")
    for a, b in EXPECTED:
        if PLACE[a][0] >= PLACE[b][0]:
            raise ValueError(f"R6: PLACE draws {a} in row {PLACE[a][0]}, not above {b}, which imports it")
    main = p.compared(PAPER, "main")
    further = p.compared(PAPER, "further")
    stated = [(k, [short(s["prop"].name) for s in g]) for k, g in itertools.groupby(main, key=lambda s: s["prop"].file)]
    if stated != list(STATED.items()):
        raise ValueError(f"R6: the main theorems of paper {PAPER} in the Challenge file state, file by file, "
                         f"{stated}; the diagram says {STATED}")
    props = {s["prop"].name for s in main}
    counts = {k: (len(f.decls), sum(1 for d in f.decls if d.name in props), len(f.outside))
              for k, f in sorted(files.items())}
    if counts != COUNTS:
        raise ValueError(f"R6: the nine files have (declarations, statements, modules of other packages) {counts}; "
                         f"the diagram says {COUNTS}")
    if info["main"] != len(main) or sum(n for _, n, _ in COUNTS.values()) != len(main):
        raise ValueError(f"R6: README.md counts {info['main']} main statements; the Challenge file has {len(main)}")
    for s in main:
        d = s["prop"]
        if d.kind != "def" or not re.search(r":\s*Prop\s*:=", p.text_of(d)):
            raise ValueError(f"R6: {d.name} is no longer a `def … : Prop`")
    # which files keep the Challenge file's order
    reordered = [k for k, ks in STATED.items()
                 if [short(d.name) for d in files[k].decls if d.name in props] != ks]
    # the names, as the reader reads them
    named = {}
    between = []                 # (named statement, namer statement)
    for k in nine:
        seen = p.visible(k) | {k}
        cnt = collections.defaultdict(set)
        for d in files[k].decls:
            for n in p.named_in(d):
                for x in p.by_name[n]:
                    if x.file in seen:
                        cnt[x.file].add(n)
                if n in props and d.name in props:
                    between.append((n, d.name))
        if cnt:
            named[k] = {a: len(v) for a, v in sorted(cnt.items())}
    if named != NAMED:
        raise ValueError(f"R6: the names the reader finds, file by file, are {named}; the diagram says {NAMED}")
    if between:
        raise ValueError(f"R6: a statement names another, {between}; the header of band 3 says that none does")
    # the same names, as a build records them (lean-refs.json; no Lean is built here)
    graph = lat.read_refs()["graph"]
    mine = {d.name for k in nine for d in files[k].decls}
    if mine - set(graph):
        raise ValueError(f"R6: src/lean-refs.json's graph has no {sorted(mine - set(graph))[:4]}: add the nine files "
                         "to `graph` in tools/meta-lean-refs.json and run tools/lean-refs.py")
    text = {(n, d.name) for k in nine for d in files[k].decls for n in p.named_in(d) if n in graph and n != d.name}
    lean = {(a, b) for b in mine for a in graph[b]}
    if sorted(text - lean) != NOT_RECORDED or (len(text), len(lean - text)) != N_PAIRS:
        raise ValueError(f"R6: of the names read from the nine files, {sorted(text - lean)} are not references of "
                         f"src/lean-refs.json, and (pairs read, references not read) are {(len(text), len(lean - text))}; "
                         f"the diagram says NOT_RECORDED and N_PAIRS {N_PAIRS}")
    listed = collections.defaultdict(list)
    for e in p.index(PAPER):             # the reader raises on a name the file does not declare
        for fl, ns in e["files"].items():
            if fl in PLACE:
                for n in ns:
                    listed[e["found"][(fl, n)][0].name].append(e["item"])
    indexed = {k: sum(1 for n in ks if (NS + n if NS + n in props else n) in listed) for k, ks in sorted(STATED.items())}
    if indexed != INDEXED:
        raise ValueError(f"R6: docs/INDEX.md lists {indexed} statements of each file; the diagram says {INDEXED}")
    unlisted = [s["prop"] for s in main if s["prop"].name not in listed]
    sections = collections.defaultdict(collections.Counter)
    for s in main:
        sections[s["prop"].file][files[s["prop"].file].under(s["prop"])[1]] += 1
    sections = {k: dict(sorted(v.items())) for k, v in sorted(sections.items())}
    if sections != SECTIONS:
        raise ValueError(f"R6: the statements stand under the headings {sections}; the diagram says {SECTIONS}")
    if any(not (h == "Further theorems" or h.startswith("Main theorems")) for v in SECTIONS.values() for h in v):
        raise ValueError("R6: a heading of statements is neither “Main theorems …” nor “Further theorems”; the "
                         "header of band 3 counts the two")
    n_under_further = sum(v.get("Further theorems", 0) for v in SECTIONS.values())
    proved = collections.Counter(s["proof"].file.rsplit("/", 1)[0] if "/Papers/" not in s["proof"].file
                                 else s["proof"].file.split("/Papers/")[0] + f"/Papers/P{PAPER:02d}" for s in main)
    dep = [ln[2:].strip() for ln in lat.section(p.doc("docs/departures.md"), f"Paper {PAPER}",
                                                 "docs/departures.md").split("\n") if ln.startswith("- ")]
    if len(dep) != N_DEPARTURES:
        raise ValueError(f"R6: docs/departures.md has {len(dep)} bullets under Paper {PAPER}; the diagram says "
                         f"{N_DEPARTURES}")
    start = files[FILE]
    proves, assumed, howto, where = (start.said("What the paper proves"), start.said("What is assumed"),
                                     start.said("How to read"), start.said("Where things are"))
    if not (proves and assumed and howto and where):
        raise ValueError(f"R6: the head of {FILE}.lean no longer has “What the paper proves”, “What is assumed”, "
                         "“How to read” and “Where things are”")
    items = [rich(t) for t in paragraphs(proves)]
    told = [t.split("`")[1] for t in paragraphs(proves)[1:] if t.startswith("`")]
    if len(told) != len(items) - 1 or sorted(told) != sorted(base(k) for k in STATED):
        raise ValueError(f"R6: the items of “What the paper proves” in {FILE}.lean open with {told}; the files with "
                         f"statements are {sorted(base(k) for k in STATED)}")
    n_decls = sum(n for n, _, _ in COUNTS.values())
    bare = [k for k in nine if k != FILE and not COUNTS[k][1]]
    direct = [a for a, b in EXPECTED if b == FILE]
    indirect = [k for k in nine if k != FILE and k not in direct]

    def names(ks):
        ks = [f"`{base(k)}.lean`" for k in ks]
        return ", ".join(ks[:-1]) + (" and " if len(ks) > 1 else "") + ks[-1]

    c = Canvas(ID, f"Paper {PAPER}, by part: the nine files of `PaperDefs/` that state it, what imports what, and the "
               f"{len(main)} propositions of its main theorems",
               f"Paper {PAPER} of the folder `{lat.FOLDER}/` is “{lat.plain(info['title'])}”. The folder's README "
               f"counts {info['main']} main statements for it and names `{FILE}.lean` as the place to start. That "
               f"file declares nothing: it has a comment and {len(direct)} `import` lines. The statements are in "
               f"{paper.num(len(STATED))} of the {paper.num(len(nine) - 1)} files of `{FILE}/`; {names(bare)} hold "
               f"definitions alone. The eight files declare {n_decls} names, too many to draw as diagrams R3 to R5 "
               "draw the other papers, so this diagram has a card for a file, an arrow for an `import` line, and a "
               "row of a table for a statement, with the chain of diagram R1 in the row: the theorem that states it "
               "with `sorry` and the theorem of the same name in the proofs. **No Lean is built** to draw this "
               "diagram; band 4 sets its reading of names beside the references a build of the folder recorded "
               "once (`lean-refs.json`). It does not compare a proposition with the paper: the paper is a PDF "
               "file, which the diagram links and does not read. The docstrings are the files' own account of what each proposition says.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `{FILE}.lean` and the files of "
               f"`{FILE}/` for the cards, the `import` lines and the statements; `README.md` for the paper's title "
               "and counts; `Challenge/` and the files of `proof/` for the chain of a statement; `docs/INDEX.md` for "
               "the printed numbers; `docs/departures.md`. The placing and the colours are the diagram's own; the "
               "counts of names in band 4 are a reading of the text, as its header says.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    def at(d, short_=True):
        name = d.file.rsplit("/", 1)[-1] if short_ else d.file
        return linked(p.decl_url(d), code(f"{name}.lean:{d.line}", 60))

    def src(k):
        return linked(p.file_url(k), code(k + ".lean", 60))

    # ---------------------------------------------------------------------------------- band 1: the start file
    y = band(c, X0, c.y, f"1 · The start file `{FILE}.lean`",
             f"{start.n_lines} lines and no declaration. Four paragraphs of the comment at its head, quoted whole: "
             "what the paper proves, with an item for each file that has statements; what is assumed; how to read a "
             "statement; and where the rest is.")
    pw = round((WW - 2 * G) * 0.5)
    qw = (WW - 2 * G - pw) / 2
    quoted = [
        (pw, dict(name="What the paper proves", accent=lat.PAPER_ACCENT[PAPER], pill="quoted", formula=[],
                  say=items[0], bullets=items[1:],
                  foot=[f"{src(FILE)}, the head, “What the paper proves” · **What is assumed.** {rich(assumed)}"])),
        (qw, dict(name="How to read", accent="grey", pill="quoted", formula=[], say=rich(howto),
                  bullets=[f"**The README**, on all four papers: {rich(t)}" for t in paragraphs(
                      p.readme_section("Not formalized, or formalized weaker than printed"))[:1]],
                  foot=[f"{src(FILE)}, the head, “How to read”; "
                        f"{linked(p.doc_url('README.md'), code(lat.FOLDER + '/README.md'))}, “Not formalized, or "
                        "formalized weaker than printed”"])),
        (qw, dict(name="Where things are, and the paper", accent="grey", pill="quoted", formula=[], say=rich(where),
                  bullets=[f"**The paper** {linked(p.doc_url(info['pdf']), code(info['pdf'], 70))}, a PDF file this "
                           "diagram does not read.",
                           f"**The README's {info['main']} main statements** of the paper are the propositions that "
                           f"band 3 lists. Its {info['further']} further statements are propositions of "
                           f"`PaperDetails/P01/`, counted file by file on the cards of band 2 and not listed here."],
                  foot=[f"{src(FILE)}, the head, “Where things are”"])),
    ]
    hh = max(node(c, 0, 0, w, draw=False, **kw) for w, kw in quoted)
    x = X0
    for w, kw in quoted:
        node(c, x, y, w, h=hh, **kw)
        x += w + G
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the files
    y = band(c, X0, y, f"2 · The nine files, and the {len(EXPECTED)} `import` lines among them",
             "A card is a file: its title, the `# ` line of the comment at its head, and under it the opening "
             "paragraph of that comment, both quoted in italics; then what the reader counts in it. **An arrow from "
             "A to B** says that B has the line `import A`; these are exact, read from the `import` lines and not "
             f"from the text of declarations. {names([FILE])} imports {names(direct)}, and reaches "
             f"{names(indirect)} through them. A file stands below every file it imports. "
             + (f"{names(['PaperDefs/P01/Cases'])} imports none of the other eight: its head says that it reads the "
                "machine and Mathlib only." if not any(b == "PaperDefs/P01/Cases" for _, b in EXPECTED)
                and "reads the machine and Mathlib only" in files["PaperDefs/P01/Cases"].head else ""))
    y += c.legend(X0, y, [("box", ACCENT[k], f"`{base(k)}.lean`") for k in nine]
                  + [("arrow", "muted", "A → B: B has the line `import A` (the arrow takes A's colour)")],
                  title="Legend") + 26 + 40
    CW = (WW - (NC - 1) * G) / NC

    def colx(i):
        return X0 + i * (CW + G)

    def wid(k):
        return PLACE[k][2] * CW + (PLACE[k][2] - 1) * G

    by_further = collections.Counter(s["prop"].file for s in further)
    cards = {}
    for k in nine:
        f = files[k]
        n, n_st, n_out = COUNTS[k]
        kinds = collections.Counter(d.kind for d in f.decls)
        own = f.said("What the paper proves")
        opening = paragraphs(own)[0] if own else (f.paragraphs()[0] if k != FILE and f.paragraphs() else None)
        say = f"{rich(f.title)}." + (f" {rich(opening)}" if opening else "")
        heads = [t for _, lv, t in f.headings() if lv > 1]
        bullets = [
            (f"**{n} declarations** in {f.n_lines} lines, {f.code_lines} of them code: "
             + ", ".join(f"{m} `{w}`" for w, m in sorted(kinds.items(), key=lambda t: (-t[1], t[0])))
             + f", under {len(heads)} headings. "
             + (f"**{n_st} of them state main theorems** of the paper; band 3 lists them."
                if n_st else "None states a main theorem.")) if n else
            f"**No declaration** in {f.n_lines} lines, {f.code_lines} of them code: the `import` lines and `module`.",
        ]
        outs = OUTSIDE[k]
        ins = [a for a, b in EXPECTED if b == k]
        bullets.append(
            "**Imports** " + (", ".join(f"`{base(a)}`" for a in ins) if ins else "none of the nine")
            + ("; of the folder's other files, " + ", ".join(src(a) for a in outs) if outs else "")
            + (f"; and {n_out} module{'s' if n_out > 1 else ''} of other packages." if n_out
               else "; no module of another package."))
        if k in NAMED:
            other = {a: m for a, m in NAMED[k].items() if a != k}
            bullets.append(
                f"**Names**, as band 4 counts them: {NAMED[k].get(k, 0)} declarations of its own"
                + "".join(f", {m} of `{base(a)}`" for a, m in other.items() if a in PLACE)
                + f", {sum(m for a, m in other.items() if a not in PLACE)} of files outside the nine.")
        det = "PaperDetails/" + k[len("PaperDefs/"):]
        if by_further.get(det):
            bullets.append(f"**Further statements:** {by_further[det]} of the README's {info['further']} are "
                           f"propositions of {src(det)}.")
        cards[k] = dict(name=k + ".lean", accent=ACCENT[k], formula=[], say=say, bullets=bullets,
                        pill=f"{n_st} statements" if n_st else ("start file" if k == FILE else "definitions"),
                        title_mono=True, anchor=k.replace("/", "."),
                        foot=[f"**Lean** {src(k)}"
                              + (f" · the head has “What the paper proves” with {len(paragraphs(own)) - 1} items, "
                                 "not quoted here" if own and k != FILE and len(paragraphs(own)) > 1 else "")
                              + (" · its head is quoted in band 1" if k == FILE else "")])
    if set(by_further) - {"PaperDetails/" + k[len("PaperDefs/"):] for k in nine}:
        raise ValueError(f"R6: further statements of paper {PAPER} stand in {sorted(by_further)}, not all beside a "
                         "file of the nine")
    byrow = collections.defaultdict(list)
    for k, (r, _, _) in PLACE.items():
        byrow[r].append(k)
    pos, rowof = {}, {}
    for r in sorted(byrow):
        ks = sorted(byrow[r], key=lambda k: PLACE[k][1])
        hh = max(node(c, 0, 0, wid(k), draw=False, **cards[k]) for k in ks)
        for k in ks:
            node(c, colx(PLACE[k][1]), y, wid(k), h=hh, **cards[k])
            pos[k], rowof[k] = (colx(PLACE[k][1]), y, wid(k), hh), r
        y += hh + (VG if r < max(byrow) else 0)
    order = {k: i for i, k in enumerate(nine)}
    draw_arrows(c, pos, rowof, sorted(EXPECTED, key=lambda e: (order[e[0]], order[e[1]])),
                lambda a: ACCENT[a], VG, G, X0, X1, NC, colx)
    y += 80

    # ---------------------------------------------------------------------------------- band 3: the statements
    cfgs = {q["file"]: q for q in p.configs}
    # the statements the index gives no printed number: a file all of whose statements are such, then the names
    # that begin `Abstract_`, then the rest by name
    whole = [k for k in STATED if INDEXED[k] == 0]
    rest = [d for d in unlisted if d.file not in whole]
    abstract = [d for d in rest if short(d.name).startswith("Abstract_")]
    n_abstract = sum(1 for s in main if short(s["prop"].name).startswith("Abstract_"))
    parts = [f"the {len(STATED[k])} of `{base(k)}.lean`" for k in whole]
    if abstract:
        parts.append(f"{len(abstract)} of the {n_abstract} whose name begins `Abstract_`")
    parts += [f"`{short(d.name)}`" for d in rest if d not in abstract]
    unlisted_said = ", ".join(parts[:-1]) + (" and " if len(parts) > 1 else "") + parts[-1]
    y = band(c, X0, y, f"3 · The {len(main)} statements, file by file",
             f"The propositions that the {len(main)} main theorems of paper {PAPER} state, in the order of "
             f"`{main[0]['challenge'].file}.lean`, which takes the files in the order "
             + ", ".join(f"`{base(k)}`" for k in STATED)
             + (" and, within each file but " + names(reordered) + ", the file's own order"
                if reordered else " and within each file the file's own order")
             + ". Each is a `def … : Prop`. A row has the heading of its file the proposition stands under, the "
             "printed numbers `docs/INDEX.md` lists it under, the first paragraph of its docstring, the line of the "
             "theorem that states it with `sorry` and its number among the "
             f"{len(cfgs[main[0]['config']]['names'])} that `{main[0]['config']}` names, and the line of the theorem "
             "of the same name in the proofs. No text of a statement names another statement, as the reader reads "
             f"the names. **{len(main) - n_under_further} of the {len(main)} stand under a heading that begins "
             f"“Main theorems” and {n_under_further} under “Further theorems”**: the README counts both as main "
             f"statements. The index lists {len(main) - len(unlisted)} under a printed number; the "
             f"{len(unlisted)} it does not are " + unlisted_said + ". The theorems of the same name are in "
             + " and ".join(f"`{k}/` ({n})" for k, n in sorted(proved.items(), key=lambda kv: (-kv[1], kv[0]))) + ".")
    tw = [470, 250, 330, 250, 0, 300, 380]
    tw[4] = WW - sum(tw)
    rows = []
    for k, ks in STATED.items():
        f = files[k]
        rows.append({"group": f"`{k}.lean` · {len(ks)} statements, {INDEXED[k]} of them with a printed number in "
                              "the index", "accent": ACCENT[k]})
        for s in main:
            d = s["prop"]
            if d.file != k:
                continue
            doc = [rich(t) for t in paragraphs(d.doc)] if d.doc else []
            cfg = cfgs[s["config"]]
            rows.append({"cells": [
                f"`{short(d.name)}`", at(d), " · ".join(rich(t) for t in f.under(d)[1:]),
                ", ".join(listed.get(d.name, [])), abridge(doc[0], 420) if doc else "",
                f"{at(s['challenge'], False)}, {cfg['names'].index(s['name']) + 1}", at(s["proof"], False)],
                "accent": ACCENT[k]})
    y += c.table(X0, y, [(f"Proposition, without `{NS}`", tw[0]), ("Stated at", tw[1]),
                         ("Under the heading", tw[2]), ("Index", tw[3]),
                         ("Its docstring, first paragraph, abridged where marked …", tw[4]),
                         ("Stated with `sorry` at, and its number", tw[5]), ("Proved at", tw[6])], rows, size=S) + 80

    # ---------------------------------------------------------------------------------- band 4: beside the files
    y = band(c, X0, y, "4 · Names between the files, and what the folder says differs from the paper",
             "Left: for each file, how many declarations of each file the text of its own declarations names. A name "
             "is read as the text writes it, under the namespaces around a declaration and those it opens: a reading "
             "of the text, not Lean's resolution of the name, and **not read against the files by eye**, as the "
             "arrows of diagrams R3 to R5 were. A file can name a declaration of a file it does not import itself, "
             "through a file that does. An empty cell is none. **A count can be short:** a name after a dot that "
             "follows no name, as in `(f x).coefficients`, and a name on a variable bound without a type, as "
             "`semistable.InNP` after `let semistable := …`, are not read. The names of Mathlib and of Lean are "
             f"not read. **Against a build.** The text of the nine files gives {N_PAIRS[0]:,} pairs of a declaration "
             "and a declaration of the folder's statement libraries it names. By `lean-refs.json`, read once from a "
             f"build of the folder at this commit (diagram F7), {N_PAIRS[0] - len(NOT_RECORDED):,} of them are "
             f"references Lean records and {len(NOT_RECORDED)} are misreadings, counted here all the same: "
             + "; ".join(f"`{short(a)}` in `{short(b)}`" for a, b in NOT_RECORDED)
             + f". Lean records {N_PAIRS[1]:,} references more, where the text does not write the name.")
    groups = [("its own", lambda a, k: a == k), ("the other eight", lambda a, k: a != k and a in PLACE),
              ("`PaperDefs/Common/`", lambda a, k: a.startswith("PaperDefs/Common/")),
              ("`CryptoDefs/`", lambda a, k: a.startswith("CryptoDefs/"))]
    if any(not any(g(a, k) for _, g in groups) for k, v in NAMED.items() for a in v):
        raise ValueError("R6: a file names a declaration of a folder the table of band 4 has no column for")
    nrows = []
    for k in nine:
        if k not in NAMED:
            continue
        cells = [f"`{base(k)}.lean`"]
        for label, g in groups:
            part = {a: m for a, m in NAMED[k].items() if g(a, k)}
            cells.append(str(part[k]) if label == "its own" and part else
                         ", ".join(f"`{base(a)}` {m}" for a, m in part.items()))
        cells.append(str(sum(NAMED[k].values())))
        nrows.append({"cells": cells, "accent": ACCENT[k]})
    nw = [230, 110, 330, 520, 480, 90]
    ht = c.table(X0, y, [("File", nw[0]), ("Of " + groups[0][0], nw[1]), ("Of " + groups[1][0], nw[2]),
                         ("Of " + groups[2][0], nw[3]), ("Of " + groups[3][0], nw[4]), ("All", nw[5])],
                 nrows, size=S)
    rx = X0 + sum(nw) + G
    rw = (X1 - rx - G) / 2
    dsrc = linked(p.doc_url("docs/departures.md"), code(lat.FOLDER + "/docs/departures.md", 60))
    h1 = c.card(rx, y, rw, f"Where the Lean statements differ from paper {PAPER}, quoted",
                [rich(t) for t in dep] + [f"{dsrc}, section “Paper {PAPER}”, whole. Its section “In all papers” "
                                          "applies as well and is not quoted here."],
                "amber", size=S, draw=False)
    body2 = [
        f"**Checked at build time:** that `{FILE}.lean` and `{FILE}/` are these nine files; that the `import` "
        f"lines among them are the {len(EXPECTED)} arrows, no more and no fewer; that each file has the "
        f"declarations the cards count; that the propositions of the {len(main)} main theorems of paper {PAPER} in "
        f"`{main[0]['challenge'].file}.lean` are, in order, those of band 3, each with one theorem of the same "
        "name in the proofs; that `docs/INDEX.md` lists as many of them as the table says; that the counts of "
        "names are the reader's.",
        "**Not checked:** that a proposition says what the paper prints, that a docstring describes its "
        "proposition, or that a proof is accepted. The counts of names were not read against the files by eye. No "
        "Lean is built to draw this diagram and it runs no Comparator; what a build and a run of Comparator "
        "showed is on diagram F7.",
    ]
    h2 = c.card(rx + rw + G, y, rw, "Read: this diagram", body2, "red", size=S, draw=False)
    hh = max(ht, h1, h2)
    c.card(rx, y, rw, f"Where the Lean statements differ from paper {PAPER}, quoted",
           [rich(t) for t in dep] + [f"{dsrc}, section “Paper {PAPER}”, whole. Its section “In all papers” "
                                     "applies as well and is not quoted here."],
           "amber", size=S, h=hh)
    c.card(rx + rw + G, y, rw, "Read: this diagram", body2, "red", size=S, h=hh)
    return c
