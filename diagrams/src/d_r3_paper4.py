"""R3 — Paper 4, statement by statement: the eight propositions of PaperDefs/P04.lean that state the paper's main
results, and the 22 notions of the same file they are written in.

Every card is a declaration of the file, read at build time (lat.py): its text whole, its docstring whole. An
arrow from A to B says that the text of B names A, as lat.Proof.resolve reads a name. The build fails if the
file's declarations are not the keys of PLACE, if its headings are not SECTIONS, if the names read are not
EXPECTED, if the propositions under the last two headings are not STATED or are not the propositions of the
paper's main theorems in the Challenge file, or if docs/INDEX.md lists the file's declarations under other
printed numbers than INDEXED."""
import collections
import re

import lat
from cards import arrows as draw_arrows
from cards import band, columns, lean_lines, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "R3", "paper4"

W = 3400
G = 64
S = 13.5
VG = 132                  # between two rows of the graph: the lane the arrows turn in

PAPER = 4
FILE = "PaperDefs/P04"
NS = "QL.P04."            # the namespace of every declaration of the file; the cards and the records leave it out

# The headings of the file after its title, (level, title, accent) in the file's order. The accents are the
# diagram's own; a card takes the accent of the last heading above its declaration.
SECTIONS = [
    (2, "Programs that solve a lattice problem with a test for decision LWE as their oracle", "teal"),
    (3, "Reductions with a large modulus", "blue"),
    (3, "Polynomial-time algorithms for GapSVP", "green"),
    (3, "Polynomial moduli", "violet"),
    (2, "Regev's encryption scheme (Definition 8.1)", "pink"),
    (2, "Main theorems", "brown"),
    (2, "Further theorems", "amber"),
]
# The propositions under the last two headings, in the file's order: the eight statements.
STATED = {
    "Main theorems": ["Theorem_1_2", "Theorem_1_3", "Corollary_1_4a", "Corollary_1_4b", "Corollary_8_3",
                      "Abstract_polynomialModuli"],
    "Further theorems": ["Statement_secondReduction", "Corollary_8_4"],
}
# Where each declaration of the file is drawn: (row, first column, columns), in a grid of six columns. The
# diagram's own. Rows 0 to 3 are the notions, rows 4 to 6 the statements, each two columns wide.
PLACE = {
    "Parameters": (0, 0, 1), "Parameters.α": (0, 1, 1), "DecidesWith": (0, 2, 1),
    "PublicKey": (0, 3, 1), "Ciphertext": (0, 4, 1), "sampleCount": (0, 5, 1),
    "Parameters.Bounded": (1, 0, 1), "Parameters.Distinguishes": (1, 1, 1), "Parameters.input": (1, 2, 1),
    "keyPair": (1, 3, 1), "encryption": (1, 4, 1), "decryption": (1, 5, 1),
    "PolynomialOnBases": (2, 0, 1), "Parameters.Decides": (2, 1, 1), "SolvesGapSVP": (2, 2, 1),
    "cpaAdvantage": (2, 3, 1), "decryptionError": (2, 4, 1), "noiseRate": (2, 5, 1),
    "Parameters.factor": (3, 0, 1), "largestExponent": (3, 1, 1), "HardInDimension": (3, 2, 2),
    "EncryptionFromGapSVP": (3, 4, 2),
    "Theorem_1_2": (4, 0, 2), "Theorem_1_3": (4, 2, 2), "Corollary_1_4a": (4, 4, 2),
    "Statement_secondReduction": (5, 0, 2), "Corollary_8_4": (5, 2, 2), "Corollary_1_4b": (5, 4, 2),
    "Corollary_8_3": (6, 0, 2), "Abstract_polynomialModuli": (6, 2, 2),
}
# The arrows, (named, namer): the text of the second names the first. 29 between two notions, 23 from a notion
# to a statement; no statement names another.
EXPECTED = [
    ("Ciphertext", "EncryptionFromGapSVP"), ("Ciphertext", "cpaAdvantage"), ("Ciphertext", "decryption"),
    ("Ciphertext", "encryption"),
    ("DecidesWith", "Parameters.Decides"), ("DecidesWith", "SolvesGapSVP"),
    ("EncryptionFromGapSVP", "Corollary_1_4a"), ("EncryptionFromGapSVP", "Corollary_1_4b"),
    ("HardInDimension", "Abstract_polynomialModuli"), ("HardInDimension", "Corollary_8_3"),
    ("Parameters", "Corollary_8_4"), ("Parameters", "Statement_secondReduction"), ("Parameters", "Theorem_1_2"),
    ("Parameters", "Theorem_1_3"),
    ("Parameters.Bounded", "Corollary_8_4"), ("Parameters.Bounded", "Statement_secondReduction"),
    ("Parameters.Bounded", "Theorem_1_2"), ("Parameters.Bounded", "Theorem_1_3"),
    ("Parameters.Decides", "Corollary_8_4"), ("Parameters.Decides", "Statement_secondReduction"),
    ("Parameters.Decides", "Theorem_1_2"), ("Parameters.Decides", "Theorem_1_3"),
    ("Parameters.Distinguishes", "Parameters.Decides"),
    ("Parameters.factor", "Corollary_8_4"), ("Parameters.factor", "Statement_secondReduction"),
    ("Parameters.factor", "Theorem_1_2"), ("Parameters.factor", "Theorem_1_3"),
    ("Parameters.input", "Parameters.Decides"),
    ("Parameters.α", "Parameters.Bounded"), ("Parameters.α", "Parameters.Distinguishes"),
    ("Parameters.α", "Parameters.factor"),
    ("PolynomialOnBases", "EncryptionFromGapSVP"), ("PolynomialOnBases", "HardInDimension"),
    ("PublicKey", "EncryptionFromGapSVP"), ("PublicKey", "cpaAdvantage"), ("PublicKey", "encryption"),
    ("PublicKey", "keyPair"),
    ("SolvesGapSVP", "EncryptionFromGapSVP"), ("SolvesGapSVP", "HardInDimension"),
    ("cpaAdvantage", "EncryptionFromGapSVP"),
    ("decryption", "decryptionError"),
    ("decryptionError", "EncryptionFromGapSVP"),
    ("encryption", "cpaAdvantage"), ("encryption", "decryptionError"),
    ("keyPair", "cpaAdvantage"), ("keyPair", "decryptionError"),
    ("largestExponent", "Abstract_polynomialModuli"), ("largestExponent", "Corollary_1_4b"),
    ("largestExponent", "Corollary_8_3"),
    ("noiseRate", "EncryptionFromGapSVP"),
    ("sampleCount", "EncryptionFromGapSVP"), ("sampleCount", "noiseRate"),
]
# The printed numbers under which docs/INDEX.md lists a declaration of the file, by declaration. The document
# calls its lists a selection: 14 of the file's 30 declarations are in one, 16 in none.
INDEXED = {
    "Abstract_polynomialModuli": ["Corollary 8.3"],
    "Corollary_1_4a": ["Corollary 1.4"],
    "Corollary_1_4b": ["Corollary 1.4"],
    "Corollary_8_3": ["Corollary 1.4", "Corollary 8.3"],
    "Corollary_8_4": ["Theorem 1.3", "Corollary 8.4"],
    "EncryptionFromGapSVP": ["Table 1.1"],
    "Parameters": ["Theorem 1.2"],
    "SolvesGapSVP": ["Definition 1.1"],
    "Statement_secondReduction": ["Theorem 1.2"],
    "Theorem_1_2": ["Theorem 1.2"],
    "Theorem_1_3": ["Theorem 1.3"],
    "cpaAdvantage": ["Definition 8.1"],
    "encryption": ["Definition 8.1"],
    "keyPair": ["Definition 8.1"],
}
# The files of other libraries' folders whose declarations the file's text names, with the number of names.
OUTSIDE = {"PaperDefs/Common/Encodings": 3, "PaperDefs/Common/Lattices": 5, "PaperDefs/Common/Probability": 7,
           "PaperDefs/Common/Programs": 6}
# Lines of the file that open an `instance` without a name: declarations this diagram does not draw.
N_UNNAMED = 1
# The bullets of docs/departures.md under "Paper 4".
N_DEPARTURES = 3


def build():
    p = lat.load()
    f = p.files[FILE]
    paper = next(x for x in p.papers if x["n"] == PAPER)
    if paper["start"] != FILE:
        raise ValueError(f"R3: README.md says paper {PAPER} starts at {paper['start']}, the diagram reads {FILE}")
    decls = {d.name[len(NS):]: d for d in f.decls if d.name.startswith(NS)}
    if len(decls) != len(f.decls):
        raise ValueError(f"R3: a declaration of {FILE}.lean is outside the namespace {NS[:-1]}: "
                         f"{sorted(d.name for d in f.decls if not d.name.startswith(NS))}")
    order = {k: i for i, k in enumerate(decls)}

    # ---------------------------------------------------------------------------------- what the file holds
    if set(decls) != set(PLACE):
        raise ValueError(f"R3: the declarations of {FILE}.lean and the cards of PLACE differ: "
                         f"{sorted(set(decls) ^ set(PLACE))}")
    heads = [(lv, t) for _, lv, t in f.headings() if lv > 1]
    if heads != [(lv, t) for lv, t, _ in SECTIONS]:
        raise ValueError(f"R3: the headings of {FILE}.lean are {heads}; the diagram says "
                         f"{[(lv, t) for lv, t, _ in SECTIONS]}")
    accent_of = {t: a for _, t, a in SECTIONS}
    section_of = {k: f.under(d)[-1] for k, d in decls.items()}
    stated = {t: [k for k in decls if section_of[k] == t] for t in STATED}
    if stated != STATED:
        raise ValueError(f"R3: under its last two headings {FILE}.lean declares {stated}; the diagram says {STATED}")
    statements = [k for t in STATED for k in STATED[t]]
    notions = [k for k in decls if k not in statements]
    for k in statements:
        if decls[k].kind != "def" or not re.search(r":\s*Prop\s*:=", p.text_of(decls[k])):
            raise ValueError(f"R3: {k} is no longer a `def … : Prop`")
    main = p.compared(PAPER, "main")
    if [s["prop"].name for s in main] != [NS + k for k in statements]:
        raise ValueError(f"R3: the main theorems of paper {PAPER} in the Challenge file state "
                         f"{[s['prop'].name for s in main]}; the file's statements are {statements}")
    chain = {s["prop"].name[len(NS):]: s for s in main}
    n_unnamed = sum(1 for ln in f.code if re.match(r"\s*instance\s*:", ln))
    if n_unnamed != N_UNNAMED:
        raise ValueError(f"R3: {n_unnamed} lines of {FILE}.lean open an instance without a name; the diagram says "
                         f"{N_UNNAMED}")

    # ---------------------------------------------------------------------------------- the names
    own = {d.name for d in decls.values()}
    edges, outside = [], collections.defaultdict(set)
    for k, d in decls.items():
        for n in p.named_in(d):
            if n in own:
                edges.append((n[len(NS):], k))
            else:
                where = sorted({x.file for x in p.by_name[n] if x.file in p.visible(FILE)})
                if len(where) != 1:
                    raise ValueError(f"R3: {k} names {n}, which {where} declare")
                outside[k].add((where[0], n))
    if sorted(edges) != sorted(EXPECTED):
        raise ValueError(f"R3: the arrows and the names read from {FILE}.lean differ: "
                         f"{sorted(set(edges) ^ set(EXPECTED))}")
    by_file = collections.defaultdict(set)
    for k, ns in outside.items():
        for path, n in ns:
            by_file[path].add(n)
    if {k: len(v) for k, v in sorted(by_file.items())} != OUTSIDE:
        raise ValueError(f"R3: the file names declarations of {({k: len(v) for k, v in sorted(by_file.items())})}; "
                         f"the diagram says {OUTSIDE}")
    for a, b in EXPECTED:
        if PLACE[a][0] >= PLACE[b][0]:
            raise ValueError(f"R3: PLACE draws {a} in row {PLACE[a][0]}, not above {b}, which names it")
    n_in = sum(1 for a, b in EXPECTED if b in statements)
    n_var = sum(1 for k, d in decls.items() if re.search(r"\bx\s*:\s*Parameters\b", d.variables)
                and ("Parameters", k) not in EXPECTED)
    if any(a in statements for a, _ in EXPECTED):
        raise ValueError("R3: a statement names another; the header and band 2 say that none does")

    # ---------------------------------------------------------------------------------- the index
    indexed = collections.defaultdict(list)
    for item, files in p.index(PAPER):
        for n in files.get(FILE, []):
            if n not in decls:
                raise ValueError(f"R3: docs/INDEX.md lists {n} under {item} for {FILE}, which does not declare it")
            indexed[n].append(item)
    if dict(sorted(indexed.items())) != INDEXED:
        raise ValueError(f"R3: docs/INDEX.md lists the declarations of {FILE} as {dict(sorted(indexed.items()))}; "
                         f"the diagram says {INDEXED}")
    dep = [ln[2:].strip() for ln in lat.section(p.doc("docs/departures.md"), f"Paper {PAPER}",
                                                 "docs/departures.md").split("\n") if ln.startswith("- ")]
    if len(dep) != N_DEPARTURES:
        raise ValueError(f"R3: docs/departures.md has {len(dep)} bullets under Paper {PAPER}; the diagram says "
                         f"{N_DEPARTURES}")
    further = p.compared(PAPER, "further")

    c = Canvas(ID, f"Paper {PAPER}, statement by statement: the eight propositions of `{FILE}.lean` and the "
               f"{len(notions)} notions they are written in",
               f"Paper {PAPER} of the folder `{lat.FOLDER}/` is “{lat.plain(paper['title'])}”. The folder's README "
               f"counts {paper['main']} main statements for it and names `{FILE}.lean` as the place to start. "
               f"That file declares {len(decls)} names: {len(statements)} propositions, each a `def … : Prop` that "
               f"states a printed result, and {len(notions)} notions, the definitions the propositions are written "
               "in. This diagram draws all of them, each with its text and its docstring whole, and an arrow "
               "wherever the text of one names another. Under a statement stands the chain of diagram R1: the "
               "theorem that states it with `sorry`, the configuration that names that theorem, and the theorem "
               "of the same name in the proofs. **No Lean was built** for this diagram, and it does not compare a "
               "proposition with the paper: the paper is a PDF file, which the diagram links and does not read. "
               "The docstrings are the file's own account of what each proposition says.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `{FILE}.lean` for every card, its "
               "headings and its head; `README.md` for the paper's title and counts; `Challenge/`, the "
               "`comparator-*.json` and the files of `proof/` for the chain under a statement; `docs/INDEX.md` for "
               "the printed numbers; `docs/departures.md`; `PaperDetails/` for the further statements. The arrows, "
               "the placing and the colours are the diagram's own; the arrows are read from the text as the header "
               "of band 2 says.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    c.aliases = {k: d.name for k, d in decls.items()}

    def at(d, short=False):
        name = d.file.rsplit("/", 1)[-1] if short else d.file
        return linked(p.decl_url(d), code(f"{name}.lean:{d.line}", 60))

    # ---------------------------------------------------------------------------------- band 1: the file
    y = band(c, X0, c.y, f"1 · The file `{FILE}.lean`",
             f"{f.n_lines} lines. Left: its headings, with the declarations under each; the colours are the key to "
             "band 2. Then three paragraphs of the comment at its head, quoted whole: what the paper proves, the "
             "conventions of the statements, and where the rest of the paper is stated.")
    proves, conv, where = (f.said("What the paper proves"), f.said("Conventions"), f.said("Where things are"))
    assumed = f.said("What is assumed")
    if not (proves and conv and where and assumed):
        raise ValueError(f"R3: the head of {FILE}.lean no longer has “What the paper proves”, “What is assumed”, "
                         "“Conventions” and “Where things are”")
    tw = [560, 130, 110]
    rows = []
    for lv, t, a in SECTIONS:
        ks = [k for k in decls if section_of[k] == t]
        rows.append({"cells": [("    " if lv == 3 else "") + t, str(len(ks)),
                               str(sum(1 for k in ks if k in statements)) if t in STATED else ""], "accent": a})
    rows.append({"cells": ["All", str(len(decls)), str(len(statements))], "accent": "grey"})
    ht = c.table(X0, y, [("Heading of the file", tw[0]), ("Declarations", tw[1]), ("Statements", tw[2])], rows,
                 size=S)
    orow = [[f"`{path}`", ", ".join(f"`{n}`" for n in sorted(ns)),
             str(sum(1 for k in decls if any(q == path for q, _ in outside[k])))]
            for path, ns in sorted(by_file.items())]
    ow = [250, 430, 120]
    c.text(X0, y + ht + 34 + 15, "Names of other files in the text of the declarations", 15, "muted", bold=True)
    ht2 = c.table(X0, y + ht + 34 + 30, [("File", ow[0]), ("Declarations the text names", ow[1]),
                                        ("Named by", ow[2])], orow, size=S)
    left_h = ht + 34 + 30 + ht2
    lw = sum(tw)
    qx = X0 + lw + G
    qw = (X1 - qx - 2 * G) / 3
    items = [rich(t) for t in paragraphs(proves)]
    src = linked(p.file_url(FILE), code(FILE + ".lean", 60))
    quoted = [
        dict(name="What the paper proves", accent=lat.PAPER_ACCENT[PAPER], pill="quoted", formula=[],
             say=items[0], bullets=items[1:], foot=[f"{src}, the head, “What the paper proves” · "
                                                    f"**What is assumed.** {rich(assumed)}"]),
        dict(name="Conventions", accent="grey", pill="quoted", formula=[], say=rich(conv),
             bullets=[f"**The README**, on all four papers: {rich(t)}" for t in paragraphs(
                 p.readme_section("Not formalized, or formalized weaker than printed"))[:1]],
             foot=[f"{src}, the head, “Conventions”; "
                   f"{linked(p.doc_url('README.md'), code(lat.FOLDER + '/README.md'))}, “Not formalized, or "
                   "formalized weaker than printed”"]),
        dict(name="Where things are, and the paper", accent="grey", pill="quoted", formula=[], say=rich(where),
             bullets=[f"**The paper** {linked(p.doc_url(paper['pdf']), code(paper['pdf'], 70))}, a PDF file this "
                      "diagram does not read.",
                      f"**The file's eight statements** are the README's {paper['main']} main statements of the "
                      f"paper: {len(STATED['Main theorems'])} under the file's heading “Main theorems” and "
                      f"{len(STATED['Further theorems'])} under “Further theorems”. The README's "
                      f"{paper['further']} further statements are propositions of `PaperDetails/`, listed in band 3."],
             foot=[f"{src}, the head, “Where things are”"]),
    ]
    hh = max([node(c, 0, 0, qw, draw=False, **kw) for kw in quoted] + [left_h])
    for i, kw in enumerate(quoted):
        node(c, qx + i * (qw + G), y, qw, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the graph
    y = band(c, X0, y, f"2 · The {len(notions)} notions and the {len(statements)} statements",
             "A card is a declaration: its name without the namespace `QL.P04`, its text whole, comments left out, "
             "and its docstring whole in italics. Rows 1 to 4 are the notions, placed so that a card stands below "
             "all it names; the last three rows are the statements, placed by the notions they name and not in the "
             "file's order. **An arrow from A to B** says that the text of B names A: "
             f"{len(EXPECTED) - n_in} between two notions, {n_in} from a notion to a statement; no statement names "
             "another. A name is read as the text writes it: under the namespaces around the declaration and those "
             "it opens, and `x.Bounded` as `Parameters.Bounded` where the text binds `x : Parameters`. That is a "
             "reading of the text, not Lean's resolution of the name; each arrow was also read against the file "
             "by eye when it was recorded. The names of Mathlib and of Lean are not read, and the fields of the "
             f"structure `Parameters` (`x.n`, `x.k`) are not cards. {n_var} declarations of the namespace "
             "`Parameters` take `x : Parameters` from a `variable` line above them, which is not in their text: "
             "no arrow runs from `Parameters` to them.")
    y += c.legend(X0, y, [("box", a, t) for _, t, a in SECTIONS]
                  + [("arrow", "muted", "A → B: the text of B names A (the arrow takes A's colour)")],
                  title="Legend") + 26 + 40
    NC = 6
    CW = (WW - (NC - 1) * G) / NC

    def colx(i):
        return X0 + i * (CW + G)

    def wid(k):
        return PLACE[k][2] * CW + (PLACE[k][2] - 1) * G

    def other(k):
        cnt = collections.Counter(path for path, _ in outside[k])
        return ", ".join(f"`{path}` {n}" for path, n in sorted(cnt.items()))

    cards = {}
    for k, d in decls.items():
        acc = accent_of[section_of[k]]
        cols = columns(wid(k))
        formula = lean_lines(f.body(d), cols, 60)
        say = " ".join(rich(t) for t in paragraphs(d.doc)) if d.doc else None
        foot = [f"**Lean** {at(d, short=True)}"
                + (" · **Index** " + ", ".join(INDEXED[k]) if k in INDEXED else "")
                + (f" · **Names of** {other(k)}" if outside[k] else "")]
        bullets = []
        if k in statements:
            s = chain[k]
            cfg = next(q for q in p.configs if q["file"] == s["config"])
            bullets = [
                f"**With `sorry`** `{s['challenge'].name}`, {at(s['challenge'])}, under the heading "
                f"“{rich(s['heading'])}”: theorem {cfg['names'].index(s['name']) + 1} of the "
                f"{len(cfg['names'])} that {linked(p.doc_url(cfg['file']), code(cfg['file'], 60))} names.",
                f"**Proved** by the theorem of the same name at {at(s['proof'])}, "
                f"{len(p.files[s['proof'].file].body(s['proof']))} lines of code with its statement.",
            ]
        cards[k] = dict(name=k, accent=acc, formula=formula, say=say, bullets=bullets, foot=foot,
                        pill=section_of[k] if k in statements else d.kind, title_mono=True, anchor=d.name)
    byrow = collections.defaultdict(list)
    for k, (r, col, span) in PLACE.items():
        byrow[r].append(k)
    if sorted(byrow) != list(range(len(byrow))):
        raise ValueError(f"R3: the rows of PLACE are {sorted(byrow)}")
    pos, rowof = {}, {}
    slot = None
    for r in sorted(byrow):
        ks = sorted(byrow[r], key=lambda k: PLACE[k][1])
        taken = [i for k in ks for i in range(PLACE[k][1], PLACE[k][1] + PLACE[k][2])]
        if len(taken) != len(set(taken)) or max(taken) >= NC:
            raise ValueError(f"R3: PLACE sets two cards of row {r} on one column, or one outside the grid")
        hh = max(node(c, 0, 0, wid(k), draw=False, **cards[k]) for k in ks)
        for k in ks:
            node(c, colx(PLACE[k][1]), y, wid(k), h=hh, **cards[k])
            pos[k], rowof[k] = (colx(PLACE[k][1]), y, wid(k), hh), r
        free = [i for i in range(NC) if i not in taken]
        if r == max(byrow) and free == [4, 5]:
            slot = (colx(4), y, 2 * CW + G, hh)
        y += hh + (VG if r < max(byrow) else 0)
    if slot is None:
        raise ValueError("R3: the last row of PLACE no longer leaves columns 5 and 6 free for the key")
    c.card(slot[0], slot[1], slot[2], "Read: the last three rows", [
        f"**Left and middle, rows 5 and 6:** the four statements on a reduction with a large modulus. Each names "
        "the same four notions, `Parameters`, `Parameters.Bounded`, `Parameters.Decides` and `Parameters.factor`, "
        "and differs in the two properties the algorithm decides between and in the time it is given.",
        "**Right, rows 5 and 6:** the two parts of Corollary 1.4, each `EncryptionFromGapSVP` at one choice of "
        "`k` and of the factor.",
        "**Row 7:** Corollary 8.3 and the statement of the abstract, each `HardInDimension` at one dimension and "
        "one factor.",
        "The pill of a statement is the heading of the file it stands under. The grouping is the diagram's own, "
        "read off the arrows.",
    ], "grey", h=slot[3], size=S, tint=False)
    draw_arrows(c, pos, rowof, sorted(EXPECTED, key=lambda e: (order[e[0]], order[e[1]])),
                lambda a: cards[a]["accent"], VG, G, X0, X1, NC, colx)
    y += 80

    # ---------------------------------------------------------------------------------- band 3: beside the file
    y = band(c, X0, y, f"3 · The {len(further)} further statements, and what the folder says differs from the paper",
             f"The README counts {paper['further']} further statements for paper {PAPER}: propositions of "
             "`PaperDetails/` that a theorem of the Challenge file states under the heading "
             f"“{rich(further[0]['heading'])}”. The table lists them in the Challenge file's order; no card "
             "draws them.")
    fw = [420, 330, 900, 330, 330]
    frow = []
    for s in further:
        d = s["prop"]
        doc = [rich(t) for t in paragraphs(d.doc)] if d.doc else []
        frow.append([f"`{d.name[len(NS):] if d.name.startswith(NS) else d.name}`", at(d),
                     abridge(doc[0], 230) if doc else "", at(s["challenge"]), at(s["proof"])])
    ht = c.table(X0, y, [("Proposition, without `QL.P04.`", fw[0]), ("Stated at", fw[1]),
                         ("Its docstring, first paragraph, abridged where marked …", fw[2]),
                         ("Stated with `sorry` at", fw[3]), ("Proved at", fw[4])], frow, size=S)
    rx = X0 + sum(fw) + G
    rw = X1 - rx
    dsrc = linked(p.doc_url("docs/departures.md"), code(lat.FOLDER + "/docs/departures.md", 60))
    h1 = c.card(rx, y, rw, f"Where the Lean statements differ from paper {PAPER}, quoted",
                [rich(t) for t in dep] + [f"{dsrc}, section “Paper {PAPER}”, whole. Its section “In all papers” "
                                          "applies as well and is not quoted here."],
                "amber", size=S)
    c.card(rx, y + h1 + 30, rw, "Read: this diagram", [
        f"**Checked at build time:** that `{FILE}.lean` declares these {len(decls)} names under these headings; "
        f"that the names read from its text are the {len(EXPECTED)} arrows, no more and no fewer; that its eight "
        f"propositions are, in order, those of the eight main theorems of paper {PAPER} in "
        f"`{main[0]['challenge'].file}.lean`, each with one theorem of the same name in the proofs; that "
        "`docs/INDEX.md` lists the file's declarations under the printed numbers the cards give.",
        "**Not checked:** that a proposition says what the paper prints, that a docstring describes its "
        "proposition, or that a proof is accepted. No Lean was built and Comparator was not run. "
        f"{N_UNNAMED} declaration of the file is not drawn: an `instance` without a name, in the namespace "
        "`Parameters`.",
    ], "red", size=S, h=max(ht - h1 - 30, 0) or None)
    return c
