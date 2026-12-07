"""R1 — What is compared: the four papers, the theorems Comparator is given, and the chain that leads from a
statement of a paper to its proof.

Every card is read from the folder at build time (lat.py). Band 1 is the README's table of the papers with the
head of each paper's start file; band 2 follows one statement, EXAMPLE, through the five files that hold it, each
panel a quotation; band 3 counts the same chain for every theorem a comparator configuration names. The build
fails if the counts are not COUNTS, CONFIGS and WHERE, if the README's tables give other numbers, if the example's
arrows are not EXPECTED, or if a link of the chain is missing or doubled for any theorem (lat.py raises)."""
import collections
import json
import re

import lat
from cards import arrows as draw_arrows
from cards import band, columns, lean_lines, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "R1", "compared"

W = 3400
G = 64
S = 13.5

# The statement band 2 follows: a theorem a comparator configuration names. The poster's own choice, the first
# main statement of the paper with the fewest.
EXAMPLE = "QL.P04.theorem_1_2"
# The arrows of band 2, (named, namer): the text of the second names the first.
EXPECTED = [
    ("challenge", "configuration"),
    ("proof", "solution"),
    ("proposition", "challenge"),
    ("proposition", "proof"),
    ("solution", "configuration"),
]
# The theorems of the Challenge files: for each paper, those under a heading "the theorems (`PaperDefs/`)" and
# those under "the details (`PaperDetails/`)"; and the theorems on the machine. README.md's tables must give the
# same numbers.
COUNTS = {1: (81, 104), 2: (24, 35), 3: (19, 35), 4: (8, 16), "machine": 63}
# The names in each comparator configuration.
CONFIGS = {"comparator-machine.json": 63, "comparator-paper1.json": 185, "comparator-papers2to4.json": 137}
# The axioms every configuration permits, in the order the files give.
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
# The folders that hold the theorems of the compared names, the one declaration of each name outside Challenge/.
WHERE = {"proof/CryptoConsistency/Theorems": 63, "proof/QL/Named": 21, "proof/QL/Papers": 301}
# The lines of code, comments left out, that hold the word `sorry`: in Challenge/, and in every other file; and
# those that begin with `axiom`.
N_SORRY = (385, 0)
N_AXIOM = 0
# Two sentences of README.md that band 4 sets beside what was read here.
SAID = ["Only `Challenge/` contains `sorry`.",
        "The last command prints the axioms behind each compared theorem: `propext`, `Classical.choice` and "
        "`Quot.sound`."]


def build():
    p = lat.load()
    stm = p.statements
    lib_of = {x["name"]: x for x in p.libs}

    # ---------------------------------------------------------------------------------- the counts
    counts = {x["n"]: (len(p.compared(x["n"], "main")), len(p.compared(x["n"], "further"))) for x in p.papers}
    counts["machine"] = len(p.compared(tier="machine"))
    if counts != COUNTS:
        raise ValueError(f"R1: the Challenge files give {counts}, the diagram says {COUNTS}; re-read the headings "
                         "of Challenge/*.lean")
    said = {x["n"]: (x["main"], x["further"]) for x in p.papers}
    if said != {k: v for k, v in COUNTS.items() if k != "machine"}:
        raise ValueError(f"R1: README.md's table of the papers gives {said}, the Challenge files {counts}")
    n_main = sum(a for a, _ in said.values())
    n_further = sum(b for _, b in said.values())
    rows_said = [lat.number(r["what"], "README.md, “What is formalized”") for r in p.formalized[:3]]
    if rows_said != [n_main, n_further, COUNTS["machine"]] or len(p.formalized) != 4:
        raise ValueError(f"R1: README.md's table “What is formalized” gives {rows_said} in its first three rows of "
                         f"{len(p.formalized)}, the Challenge files {[n_main, n_further, COUNTS['machine']]}")
    configs = {c["file"]: len(c["names"]) for c in p.configs}
    if configs != CONFIGS:
        raise ValueError(f"R1: the comparator configurations name {configs}, the diagram says {CONFIGS}")
    for c in p.configs:
        if c["axioms"] != AXIOMS:
            raise ValueError(f"R1: {c['file']} permits {c['axioms']}, the diagram says {AXIOMS}")
    where = collections.Counter("/".join(s["proof"].file.split("/")[:3]) for s in stm.values())
    if dict(sorted(where.items())) != WHERE:
        raise ValueError(f"R1: the compared theorems are proved in {dict(sorted(where.items()))}, the diagram says "
                         f"{WHERE}")
    challenge = p.in_lib("Challenge")
    n_sorry = (p.count_code(r"\bsorry\b", challenge),
               p.count_code(r"\bsorry\b", [q for q in p.files if q not in challenge]))
    n_axiom = p.count_code(r"^(?:\w+\s+)*axiom\b")
    if n_sorry != N_SORRY or n_axiom != N_AXIOM:
        raise ValueError(f"R1: {n_sorry} lines of code hold `sorry` in Challenge/ and elsewhere and {n_axiom} begin "
                         f"with `axiom`; the diagram says {N_SORRY} and {N_AXIOM}")
    readme = " ".join(p.readme.split())
    for s in SAID:
        if s not in readme:
            raise ValueError(f"R1: README.md no longer has the sentence {s!r}")
    total = len(stm)
    n_direct = sum(1 for s in stm.values() if s["direct"])
    n_named = sum(1 for s in stm.values() if s["prop"] and p.names(s["prop"], s["proof"]))
    # the same, as a build records it (lean-refs.json): the type of the theorem is that proposition and no more
    states = {x["theorem"]: x["is"] for x in lat.read_refs()["theorems"]}
    wrong = sorted(n for n, s in stm.items() if states[n] != (s["prop"].name if s["prop"] else None))
    if wrong:
        raise ValueError(f"R1: by src/lean-refs.json the type of {wrong[:4]} is not the proposition the text pairs "
                         "it with and nothing else (for a theorem on the machine: is one proposition)")
    if n_named != n_main + n_further:
        raise ValueError(f"R1: of the {n_main + n_further} theorems of the papers, the text of {n_named} proofs "
                         "names the proposition")

    # ---------------------------------------------------------------------------------- the example
    if EXAMPLE not in stm:
        raise ValueError(f"R1: no comparator configuration names {EXAMPLE}")
    ex = stm[EXAMPLE]
    cfg = next(c for c in p.configs if c["file"] == ex["config"])
    prop, chal, proof = ex["prop"], ex["challenge"], ex["proof"]
    if prop is None:
        raise ValueError(f"R1: {EXAMPLE} is a theorem on the machine; band 2 follows a statement of a paper")
    edges = []
    if re.search(r"_root_\." + re.escape(prop.name) + r"\b", p.text_of(chal)):
        edges.append(("proposition", "challenge"))
    if p.names(prop, proof):
        edges.append(("proposition", "proof"))
    if EXAMPLE in cfg["names"] and cfg["challenge"] == chal.file:
        edges.append(("challenge", "configuration"))
    if cfg["solution"] in p.files:
        edges.append(("solution", "configuration"))
    if proof.file in p.files[cfg["solution"]].imports:
        edges.append(("proof", "solution"))
    if sorted(edges) != EXPECTED:
        raise ValueError(f"R1: the arrows of band 2 and what the files of {EXAMPLE} name differ: "
                         f"{sorted(set(edges) ^ set(EXPECTED))}")

    c = Canvas(ID, "What is compared: four papers, the theorems Comparator is given, and the chain from a statement "
               "to its proof",
               f"The folder `{lat.FOLDER}/` of `{lat.REPO}` holds four papers on lattice problems and lattice-based "
               f"cryptography and a Lean 4 formalization of their results: {len(p.files):,} Lean files. Its README "
               f"counts {n_main} main statements, {n_further} further statements and {COUNTS['machine']} theorems "
               f"on its machine, {total} in all, and says that the tool Comparator checks them. This diagram draws "
               "what that rests on in the files: the papers, the three lists of theorem names Comparator is given, "
               "and the chain of five files that every name runs through, from a proposition that states a "
               "printed result to the theorem that proves it. Band 2 follows one statement; band 3 counts all "
               f"{total}. **No Lean is built and Comparator is not run** to draw this diagram: it reads the text of "
               "the files and says where a statement stands and that a theorem of the same name stands in a file "
               "the solution imports. It does not say that a proof is accepted; diagram F7 draws what one build "
               "of the folder and one run of Comparator showed. And it does not compare a "
               "statement with its paper: the papers are PDF files, which this diagram links and does not read.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `README.md` for the tables of the papers, "
               "of what is formalized and for the quoted paragraphs; `lakefile.toml` for the libraries; the three "
               "`comparator-*.json`; `Challenge/`, `Solution/`, `PaperDefs/`, `PaperDetails/` and the files of "
               "`proof/` that declare a compared name, for the chain; the head of each paper's start file. The "
               "counts, the arrows and the abridgements are the diagram's own, computed or cut as marked.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    # ---------------------------------------------------------------------------------- band 1: the papers
    y = band(c, X0, c.y, "1 · The four papers",
             "A card is a paper as the folder's README lists it. The line in italics is its title; the bullets are "
             "the opening of the head of its start file, the paragraphs under “What the paper proves” and “What is "
             "assumed”, abridged where marked with …. The footer counts its theorems in the Challenge files.")
    NC = len(p.papers)
    CW = (WW - (NC - 1) * G) / NC
    cards = []
    for x in p.papers:
        f = p.files[x["start"]]
        proves, assumed = f.said("What the paper proves"), f.said("What is assumed")
        if not proves or not assumed:
            raise ValueError(f"R1: the head of {x['start']}.lean no longer has “What the paper proves” and “What is "
                             "assumed”")
        items = [rich(t) for t in paragraphs(proves)]
        bullets = ["**What the paper proves.** " + abridge(items[0], 420)] + [abridge(t, 250) for t in items[1:7]]
        if len(items) > 7:
            bullets.append(f"… and {len(items) - 7} more items under “What the paper proves”.")
        bullets.append("**What is assumed.** " + abridge(rich(assumed), 300))
        m, fu = COUNTS[x["n"]]
        cfg_of = sorted({s["config"] for s in p.compared(x["n"])})
        foot = [f"**Compared** {m} theorems stated in `PaperDefs/`, the README's main statements, and {fu} stated "
                f"in `PaperDetails/`, its further statements · named by " + ", ".join(f"`{k}`" for k in cfg_of),
                f"**Start at** {linked(p.file_url(x['start']), code(x['start'] + '.lean', 60))} · **the paper** "
                f"{linked(p.doc_url(x['pdf']), code(x['pdf'], 60))}"]
        cards.append(dict(anchor=f"paper-{x['n']}", name=f"Paper {x['n']}", accent=lat.PAPER_ACCENT[x["n"]],
                          pill=f"{m} main · {fu} further", formula=[], say=rich(x["title"]), bullets=bullets,
                          foot=foot))
    hh = max(node(c, 0, 0, CW, draw=False, **kw) for kw in cards)
    for i, kw in enumerate(cards):
        node(c, X0 + i * (CW + G), y, CW, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the chain
    y = band(c, X0, y, "2 · The chain, on one statement",
             f"`{prop.name}` is the first main statement of paper {ex['paper']}. Read from left to right: the "
             "proposition, the theorem that states it with `sorry` for a proof, the configuration that names that "
             "theorem, the file Comparator is to take the proofs from, and the theorem of the same name that file "
             "imports. Each panel quotes its file; a line in grey italics marks what is left out. **An arrow from "
             "A to B** says that the text of B names A.")
    y += c.legend(X0, y, [("box", lat.LIB_ACCENT["PaperDefs"], "`PaperDefs`"),
                          ("box", lat.LIB_ACCENT["Challenge"], "`Challenge` and the configuration"),
                          ("box", lat.LIB_ACCENT["Solution"], "`Solution`"),
                          ("box", lat.LIB_ACCENT["QL"], "`QL`, the proofs"),
                          ("arrow", "muted", "A → B: the text of B names A (the arrow takes A's colour)")],
                  title="Legend") + 26 + 70
    N5 = 5
    CW5 = (WW - (N5 - 1) * G) / N5
    cols = columns(CW5)

    def colx(i):
        return X0 + i * (CW5 + G)

    def trust(name):
        t = lib_of[name]["trust"]
        return f"{name} · {t.lower()}" if t else name

    def first(d):
        paras = [rich(t) for t in paragraphs(d.doc)] if d.doc else []
        return abridge(paras[0], 420) if paras else None

    ch_file, sol_file = p.files[chal.file], p.files[cfg["solution"]]
    at = cfg["names"].index(EXAMPLE)
    cfg_panel = [(0, "{", False),
                 (2, f'"challenge_module": "{ch_file.module}",', False),
                 (2, f'"solution_module": "{sol_file.module}",', False),
                 (2, '"theorem_names": [', False),
                 (4, f"… {at} names", True),
                 (4, f'"{EXAMPLE}",', False),
                 (4, f"… {len(cfg['names']) - at - 1} names", True),
                 (2, "],", False),
                 (2, '"permitted_axioms": ' + json.dumps(cfg["axioms"]) + ",", False),
                 (2, '"enable_nanoda": ' + json.dumps(cfg["nanoda"]), False),
                 (0, "}", False)]
    sol_at = sol_file.imports.index(proof.file)
    sol_panel = [(0, f"… {sol_at} import lines", True),
                 (0, f"import {p.files[proof.file].module}", False),
                 (0, f"… {len(sol_file.imports) - sol_at - 1} import lines", True)]
    n_proof = len(p.files[proof.file].body(proof))
    proof_panel = lean_lines(proof.sig, cols, 6) + [(2, f"… the proof, {n_proof - len(proof.sig)} more lines", True)]
    chain = collections.OrderedDict()
    chain["proposition"] = dict(
        name="1 · The proposition", accent=lat.LIB_ACCENT["PaperDefs"], pill=trust("PaperDefs"),
        formula=lean_lines(p.files[prop.file].body(prop), cols, 14), say=first(prop),
        bullets=[f"`{prop.name}`, a definition of type `Prop`: what the paper's result says, in Lean. The line in "
                 "italics is its docstring, first paragraph.",
                 f"Diagram R3 draws it with the {len(p.compared(ex['paper'], 'main')) - 1} other main statements "
                 f"of paper {ex['paper']} and the notions they are written in."],
        foot=[f"**Lean** {linked(p.decl_url(prop), code(prop.file + '.lean:' + str(prop.line), 60))}"])
    chain["challenge"] = dict(
        name="2 · The theorem, with `sorry`", accent=lat.LIB_ACCENT["Challenge"], pill=trust("Challenge"),
        formula=lean_lines(ch_file.body(chal), cols, 8), say=first(chal),
        bullets=[f"One of the {len(cfg['names'])} theorems of `{chal.file}.lean`, each stated as a proposition "
                 "named from `_root_` and proved by `sorry`.",
                 "The file imports " + ", ".join(f"`{p.files[q].module}`" for q in ch_file.imports)
                 + (" and " + ", ".join(f"`{m}`" for m in ch_file.outside) if ch_file.outside else "")
                 + ": statements, and no proof."],
        foot=[f"**Lean** {linked(p.decl_url(chal), code(chal.file + '.lean:' + str(chal.line), 60))}"])
    chain["configuration"] = dict(
        name="3 · The configuration", accent=lat.LIB_ACCENT["Challenge"], pill="what Comparator is given",
        formula=cfg_panel, say=None,
        bullets=[f"`{cfg['file']}` names the theorems of the Challenge file in the file's order, the "
                 f"{at + 1}th of them this one, and the module to take their proofs from.",
                 "It permits " + ", ".join(f"`{a}`" for a in cfg["axioms"]) + " and no other axiom."],
        foot=[f"{linked(p.doc_url(cfg['file']), code(cfg['file'], 60))} · set here as its JSON reads, the list "
              "cut"])
    chain["solution"] = dict(
        name="4 · The Solution file", accent=lat.LIB_ACCENT["Solution"], pill=trust("Solution"),
        formula=sol_panel, say=rich(sol_file.head) if sol_file.head else None,
        bullets=[f"`{sol_file.path}.lean` declares nothing: {len(sol_file.imports)} `import` lines and a comment, "
                 "the line in italics.",
                 "One of the files it imports declares the theorem of the same name."],
        foot=[f"**Lean** {linked(p.file_url(sol_file.path), code(sol_file.path + '.lean', 60))}"])
    chain["proof"] = dict(
        name="5 · The proof", accent=lat.LIB_ACCENT["QL"], pill=trust("QL"),
        formula=proof_panel, say=None,
        bullets=[f"`{proof.name}`: the one declaration of this name outside `Challenge/`, stated with "
                 f"`{prop.last}` in the namespace `{'.'.join(proof.scope)}`.",
                 "Whether this term proves the proposition is Lean's to say, and Comparator's whether it is the "
                 "proposition of the Challenge file. Neither is run to draw this diagram; F7 draws what a build "
                 "and a run of Comparator showed."],
        foot=[f"**Lean** {linked(p.decl_url(proof), code(proof.file + '.lean:' + str(proof.line), 60))}"])
    hh = max(node(c, 0, 0, CW5, draw=False, **kw) for kw in chain.values())
    pos, rowof = {}, {}
    for i, (k, kw) in enumerate(chain.items()):
        node(c, colx(i), y, CW5, h=hh, **kw)
        pos[k], rowof[k] = (colx(i), y, CW5, hh), 0
    draw_arrows(c, pos, rowof, sorted(edges), lambda a: chain[a]["accent"], 70, G, X0, X1, N5, colx)
    y += hh + 80

    # ---------------------------------------------------------------------------------- band 3: all of them
    y = band(c, X0, y, f"3 · The same chain, for all {total} theorems",
             "The reader of this diagram walks the chain for every name in the three configurations and stops the "
             "build at a link that is missing or doubled. The tables count what it found, beside what the README "
             "says.")
    tw = [330, 250, 250, 250, 250, 360, 360]
    c.text(X0, y + 15, "By paper", 15, "muted", bold=True)
    prow = []
    by_paper_where = collections.defaultdict(collections.Counter)
    for s in stm.values():
        by_paper_where[s["paper"] or "machine"]["/".join(s["proof"].file.split("/")[:3])] += 1
    for x in p.papers:
        m, fu = COUNTS[x["n"]]
        cfg_of = sorted({s["config"] for s in p.compared(x["n"])})
        prow.append({"cells": [f"Paper {x['n']}", str(x["main"]), str(m), str(x["further"]), str(fu),
                               ", ".join(f"`{k}`" for k in cfg_of),
                               ", ".join(f"`{k}` {n}" for k, n in sorted(by_paper_where[x["n"]].items()))],
                     "accent": lat.PAPER_ACCENT[x["n"]]})
    mcfg = sorted({s["config"] for s in p.compared(tier="machine")})
    prow.append({"cells": ["The machine", "", "", "", f"{COUNTS['machine']} theorems, none of a paper",
                           ", ".join(f"`{k}`" for k in mcfg),
                           ", ".join(f"`{k}` {n}" for k, n in sorted(by_paper_where["machine"].items()))],
                 "accent": "grey"})
    prow.append({"cells": ["All", str(n_main), str(n_main), str(n_further), str(n_further),
                           f"{len(p.configs)} configurations, {total} names",
                           ", ".join(f"`{k}` {n}" for k, n in WHERE.items())], "accent": "grey"})
    ht = c.table(X0, y + 30, [("", tw[0]), ("Main statements, README", tw[1]),
                              ("Theorems under “the theorems (`PaperDefs/`)”", tw[2]),
                              ("Further statements, README", tw[3]),
                              ("Theorems under “the details (`PaperDetails/`)”", tw[4]),
                              ("Named by", tw[5]), ("Proved in, by folder", tw[6])], prow, size=S)
    lw = sum(tw)
    y2 = y + 30 + ht + 34
    c.text(X0, y2 + 15, "By configuration", 15, "muted", bold=True)
    crow = []
    for k in p.configs:
        sol = p.files[k["solution"]]
        n_dir = sum(1 for n in k["names"] if stm[n]["direct"])
        crow.append([f"`{k['file']}`", f"`{k['challenge']}.lean`", str(len(k["names"])),
                     f"`{k['solution']}.lean`, {len(sol.imports)} `import` line{'s' if len(sol.imports) != 1 else ''}",
                     f"{n_dir} in a file it imports, {len(k['names']) - n_dir} through other files",
                     ", ".join(f"`{a}`" for a in k["axioms"]), "on" if k["nanoda"] else "off"])
    cw = [330, 300, 130, 420, 400, 340, 130]
    ht2 = c.table(X0, y2 + 30, [("Configuration", cw[0]), ("Challenge file", cw[1]), ("Theorems", cw[2]),
                                ("Solution file", cw[3]), ("The theorems of the same names", cw[4]),
                                ("Permitted axioms", cw[5]), ("`enable_nanoda`", cw[6])], crow, size=S)
    rx = X0 + lw + 70
    rw = X1 - rx
    c.card(rx, y + 30, rw, "What the reader of this diagram checks, for every name", [
        "**The configuration and the Challenge file.** The names of a configuration are the theorems of its "
        "Challenge file, in order, and the file declares nothing else; the Solution file is the file of the same "
        "name and declares nothing.",
        f"**The proposition.** A theorem under a heading of a paper is stated as `theorem N : _root_.P := by "
        f"sorry`, and `P` is defined exactly once in `PaperDefs/` and `PaperDetails/`, as a `def … : Prop`, in "
        f"the folder the heading names. That holds for {n_main + n_further} theorems; the {COUNTS['machine']} on "
        "the machine are stated in full in their Challenge file.",
        f"**The proof.** Each name is declared exactly once outside `Challenge/`, as a theorem, in a file the "
        f"Solution file imports: for {n_direct} directly, for {total - n_direct} through other files. For all "
        f"{n_named} theorems of the papers the text of that theorem names the proposition, and by a build of "
        "the folder, read once (`lean-refs.json`, diagram F7), the compiled type of each is that proposition and "
        "nothing else.",
        f"**The words.** {n_sorry[0]} lines of code hold the word `sorry`, all in `Challenge/`, one for each "
        f"theorem; {n_sorry[1]} lines elsewhere do, and {n_axiom} lines begin with `axiom`. This is a search of "
        "the text, comments left out, not a check by Lean.",
    ], "grey", size=S, tint=False, h=ht + 34 + 30 + ht2)
    y = y2 + 30 + ht2 + 70

    # ---------------------------------------------------------------------------------- band 4: what is said
    y = band(c, X0, y, "4 · What the folder says has been checked, quoted")
    how = paragraphs(p.readme_section("How to check it"))
    if len(how) != 5 or not how[3].startswith("**What a reader has to trust:**") or \
            not how[2].startswith("The fuller check is"):
        raise ValueError("R1: README.md's section “How to check it” is no longer five paragraphs, the third on "
                         "Comparator and the fourth on what a reader has to trust")
    src = f"{linked(p.doc_url('README.md'), code(lat.FOLDER + '/README.md'))}, section “How to check it”"
    qw = (WW - 3 * G) / 4
    quoted = [
        dict(name="The build, `sorry` and the axioms", accent="teal", pill="quoted", formula=[], say=rich(how[1]),
             foot=[src + ", second paragraph"]),
        dict(name="Comparator", accent="teal", pill="quoted", formula=[], say=rich(how[2]),
             foot=[src + ", third paragraph"]),
        dict(name="What a reader has to trust", accent="amber", pill="quoted", formula=[],
             say=rich(how[3].split(":**", 1)[1]), foot=[src + ", fourth paragraph, after its opening words"]),
    ]
    own = [
        "The checks quoted beside this card are the folder's account of the formalization. This diagram repeats "
        "none of them: it builds no Lean and runs neither Comparator nor a kernel. It says what the files state, "
        "and where. Diagram F7 draws what one build of the folder and one run of Comparator, made by hand at this "
        "commit, showed.",
        "What it adds is narrow. Read from the text, the README's counts are the counts of the Challenge files, "
        "every compared name has one proposition and one theorem behind it, and `sorry` stands where the README "
        "says it does.",
        "Whether a proposition says what its paper prints is for the reader to judge, as the README has it. "
        "`docs/departures.md` lists the differences the folder itself records; diagram F1 draws it.",
    ]
    hh = max([node(c, 0, 0, qw, draw=False, **kw) for kw in quoted]
             + [c.card(0, 0, qw, "Read: this diagram", own, draw=False, size=S)])
    for i, kw in enumerate(quoted):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    c.card(X0 + 3 * (qw + G), y, qw, "Read: this diagram", own, "red", h=hh, size=S)
    return c
