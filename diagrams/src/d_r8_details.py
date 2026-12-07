"""R8 — The further statements: the 190 propositions of PaperDetails/ that the Challenge files state beside the
main theorems, paper by paper, and the 54 whose name ends `_detailed`, each beside the statement it details.

The README counts 132 main statements in PaperDefs/ and 190 "intermediate theorems, remarks and detailed forms" in
PaperDetails/. This diagram has a row of a table for each of the 190, with the heading of its file, the printed
number docs/INDEX.md lists it under, the first paragraph of its docstring and the chain under it; and a row for each
`X_detailed` beside its `X`. Everything is read at build time (lat.py); the records below are what the files are
expected to give."""
import collections
import re

import lat
from cards import band, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "R8", "details"

W = 3400
G = 64
S = 13.5
ROOT = "PaperDetails"
SUFFIX = "_detailed"

# The files of PaperDetails/ by the folder under it: (files, declarations). A start file `PaperDetails/P0n.lean`
# is counted with its folder `P0n/`, `Common/Alg/` with `Common/`; "" is the root file `PaperDetails.lean`.
FOLDERS = {"": (1, 0), "Common": (86, 439), "P01": (50, 564), "P02": (11, 112), "P03": (14, 111), "P04": (8, 229)}
# The keywords of the 1,455 declarations of the 170 files.
KINDS = {"abbrev": 120, "class": 9, "def": 1188, "inductive": 12, "instance": 28, "structure": 81, "theorem": 17}
# paper -> (further statements, those whose name ends `_detailed`).
COUNTS = {1: (104, 16), 2: (35, 18), 3: (35, 16), 4: (16, 4)}
# The files that declare a further statement, in the order of the Challenge files: (declarations, statements).
FILES = {
    "PaperDetails/P01/PartOne": (12, 12), "PaperDetails/P01/PartTwo": (33, 32),
    "PaperDetails/P01/PartThree": (15, 15), "PaperDetails/P01/PartFour": (11, 10),
    "PaperDetails/P01/PartFive": (33, 33), "PaperDetails/P01/Cases": (14, 2),
    "PaperDetails/P02": (41, 34), "PaperDetails/P02/QuantumStep": (23, 1),
    "PaperDetails/P03": (35, 35),
    "PaperDetails/P04": (15, 15), "PaperDetails/P04/Choices": (19, 1),
}
# The heading of level 2 each statement stands under in its file, with how many; "" is no heading.
SECTIONS = {
    "PaperDetails/P01/PartOne": {
        "Isometries that act trivially on `J♯ / 2J`": 2, "The class state": 2,
        "Generators of `H`, and the unimodular summands": 2,
        "The decoder, Gaussian sampling and short dual vectors": 5, "Qubits": 1},
    "PaperDetails/P01/PartTwo": {
        "Section 10: slopes": 3, "Euclidean lattices and module lattices": 3, "The program Verify of Theorem A": 2,
        "Algorithms with a filtration oracle": 6, "Module-LWE": 8, "Short and close vectors, rank two, NTRU": 10},
    "PaperDetails/P01/PartThree": {
        "The terms of the canonical filtration": 1, "Sections 15 to 17": 4, "Sections 20 and 21": 5,
        "Sections 22 and 23": 2, "Section 24": 2, "Section 25": 1},
    "PaperDetails/P01/PartFour": {"Widths; the circuits for Gaussian states": 3, "Ideals": 7},
    "PaperDetails/P01/PartFive": {
        "Section 31 and the abstract": 8, "Stabilizers, class states, generators (Sections 32 to 37)": 13,
        "Decoding, samples, short vectors (Sections 38 and 39)": 7,
        "The groups `P(L, X)`, Barnes-Wall lattices; isometries given modulo `c`; random codes (Sections 41 and "
        "42)": 5},
    "PaperDetails/P01/Cases": {"The statements": 2},
    "PaperDetails/P02": {
        "Filtrations": 1, "Part 1: SIS": 9, "Algorithms over a subroutine (Sections 4, 6 and 8)": 4,
        "Part 2: dimension-preserving reductions": 11, "Part 3: quantum reductions": 9},
    "PaperDetails/P02/QuantumStep": {"": 1},
    "PaperDetails/P03": {
        "Part 1: the text after Theorem A": 6, "Part 1: LWE": 5,
        "Part 1: decoding, lower bounds for the number of calls, entropy": 7, "Part 2: SIVP and LWE": 12,
        "Part 2: reductions linear in the number of gates": 5},
    "PaperDetails/P04": {
        "Theorems 1.2 and 1.3 by the two reductions": 8, "The two reductions for general parameters": 5,
        "The smoothing parameter": 1, "Encryption": 1},
    "PaperDetails/P04/Choices": {"The choices": 1},
}
# paper -> (further statements docs/INDEX.md lists under a printed number, those of them named `_detailed`).
INDEXED = {1: (96, 15), 2: (33, 17), 3: (31, 15), 4: (15, 4)}
# paper -> the folder of the files that hold the theorems of the same names -> how many.
WHERE = {1: {"proof/QL/Named": 12, "proof/QL/Papers/P01": 92}, 2: {"proof/QL/Papers": 35},
         3: {"proof/QL/Papers": 35}, 4: {"proof/QL/Papers": 16}}
# The statements `X_detailed` for which no main statement of the paper is named `X`.
UNPAIRED = ["QL.P02.Proposition_23_1_detailed"]
# For the pairs of each paper, as lat.Proof.named_in reads the names: (declarations the texts of the X name, summed
# over the pairs; those the texts of the X_detailed name; those both texts of a pair name). Not read by eye.
NAMED = {1: (135, 120, 78), 2: (133, 110, 73), 3: (163, 173, 123), 4: (25, 35, 17)}
# Sentences of the folder's documents that the diagram's own sentences rest on: each must still be there.
SAID = {
    "README.md": "Intermediate theorems, remarks and detailed forms: 190 statements",
    "PaperDetails/P02": "A statement `X_detailed` refines the statement `X` of `PaperDefs/P02`.",
    "PaperDetails/P03": "their detailed forms (`_detailed`;",
}


def build():
    p = lat.load()
    mine = sorted(k for k in p.files if k == ROOT or k.startswith(ROOT + "/"))

    def part(k):
        ps = k.split("/")
        return ps[1] if len(ps) > 1 else ""

    def base(k):
        return k.rsplit("/", 1)[-1]

    def last(name):
        return name.rsplit(".", 1)[-1]

    folders = {}
    for k in mine:
        a = folders.setdefault(part(k), [0, 0])
        a[0] += 1
        a[1] += len(p.files[k].decls)
    folders = {k: tuple(v) for k, v in sorted(folders.items())}
    if folders != FOLDERS:
        raise ValueError(f"R8: the files of {ROOT}/ are, by folder, (files, declarations) {folders}; the diagram "
                         f"says {FOLDERS}")
    kinds = dict(sorted(collections.Counter(d.kind for k in mine for d in p.files[k].decls).items()))
    if kinds != KINDS:
        raise ValueError(f"R8: the declarations of {ROOT}/ are, by keyword, {kinds}; the diagram says {KINDS}")
    theorems = [d for k in mine for d in p.files[k].decls if d.kind in ("theorem", "lemma")]
    if any("sorry" in p.text_of(d) for d in theorems):
        raise ValueError(f"R8: a theorem of {ROOT}/ has `sorry` in its text; band 2 says that none has")
    row = next((x for x in p.formalized if lat.codes(x["where"]) == [ROOT + "/"]), None)
    if row is None or SAID["README.md"] not in row["what"]:
        raise ValueError(f"R8: README.md, “What is formalized”, no longer says of {ROOT}/: {SAID['README.md']!r}")
    for k in ("PaperDetails/P02", "PaperDetails/P03"):
        if SAID[k] not in " ".join(p.files[k].head.split()):
            raise ValueError(f"R8: the head of {k}.lean no longer says {SAID[k]!r}")
    said_n = int(re.search(r":\s*(\d+) statements", row["what"]).group(1))
    lib = next(x for x in p.libs if x["name"] == ROOT)
    lay = {cell: text for cell, text in p.layout}
    if f"`{ROOT}/`" not in lay:
        raise ValueError(f"R8: README.md, “How the files are laid out”, no longer has a row for `{ROOT}/`")
    root = p.files[ROOT]
    starts = {x["n"]: f"{ROOT}/P{x['n']:02d}" for x in p.papers}
    if sorted(root.imports) != sorted(starts.values()) or root.decls:
        raise ValueError(f"R8: {ROOT}.lean imports {root.imports} and declares {len(root.decls)}; band 2 says that "
                         f"it imports the four start files {sorted(starts.values())} and declares nothing")
    cfg_of = {c_["file"]: c_ for c_ in p.configs}

    # ---------------------------------------------------------------------------------- the statements
    papers, counts, files, sections, indexed, where, named = {}, {}, {}, {}, {}, {}, {}
    listed, unpaired, pairs = {}, [], {}
    for info in p.papers:
        n = info["n"]
        fs = p.compared(n, "further")
        main = {s["prop"].name: s for s in p.compared(n, "main")}
        props = {s["prop"].name for s in fs}
        papers[n] = fs
        det = [s for s in fs if s["prop"].name.endswith(SUFFIX)]
        counts[n] = (len(fs), len(det))
        if info["further"] != len(fs):
            raise ValueError(f"R8: README.md counts {info['further']} further statements of paper {n}; the "
                             f"Challenge file has {len(fs)}")
        ls = collections.defaultdict(list)
        for e in p.index(n):
            for fl, ns in e["files"].items():
                for nm in ns:
                    ls[e["found"][(fl, nm)][0].name].append(e["item"])
        listed[n] = ls
        indexed[n] = (sum(1 for s in fs if s["prop"].name in ls), sum(1 for s in det if s["prop"].name in ls))
        where[n] = dict(sorted(collections.Counter(s["proof"].file.rsplit("/", 1)[0] for s in fs).items()))
        order = []
        for s in fs:
            d = s["prop"]
            f = p.files[d.file]
            if d.kind != "def" or not re.search(r":\s*Prop\s*:=", p.text_of(d)):
                raise ValueError(f"R8: {d.name} is no longer a `def … : Prop`")
            if not d.file.startswith(ROOT + "/"):
                raise ValueError(f"R8: {d.name}, a further statement, is in {d.file}, not in {ROOT}/")
            if part(d.file) != f"P{n:02d}":
                raise ValueError(f"R8: {d.name}, a further statement of paper {n}, is in {d.file}")
            u = f.under(d)[1 if f.title else 0:]
            sec = sections.setdefault(d.file, {})
            sec[u[0] if u else ""] = sec.get(u[0] if u else "", 0) + 1
            if d.file not in order:
                order.append(d.file)
            both = p.named_in(d) & (set(main) | props)
            if both - {"QL.P02.QuantumStep"} or (both and d.name != "QL.P02.Theorem_19_6"):
                raise ValueError(f"R8: {d.name} names the statements {sorted(both)}; the header of band 3 says "
                                 "that one further statement names another and none names a main statement")
        for k in order:
            files[k] = (len(p.files[k].decls), sum(1 for d in p.files[k].decls if d.name in props))
        if [s["prop"].name for s in fs] != [d.name for k in order for d in p.files[k].decls if d.name in props]:
            raise ValueError(f"R8: the Challenge file no longer takes the further statements of paper {n} file by "
                             "file in each file's order; the header of band 3 says that it does")
        pairs[n] = []
        tot = [0, 0, 0]
        for s in det:
            d = s["prop"]
            x = main.get(d.name[:-len(SUFFIX)])
            if x is None:
                unpaired.append(d.name)
                continue
            x = x["prop"]
            nx, nd = p.named_in(x), p.named_in(d)
            if x.name in nd:
                raise ValueError(f"R8: the text of {d.name} names {x.name}; the header of band 4 says that no "
                                 "detailed form names its statement")
            tot = [tot[0] + len(nx), tot[1] + len(nd), tot[2] + len(nx & nd)]
            pairs[n].append((s, x, nx, nd))
        named[n] = tuple(tot)
    for got, want, what in ((counts, COUNTS, "has (further statements, `_detailed`) by paper"),
                            (files, FILES, "has the statements in the files (declarations, statements)"),
                            (sections, SECTIONS, "has the statements under the headings"),
                            (indexed, INDEXED, "has, by paper, (statements, `_detailed`) in docs/INDEX.md"),
                            (where, WHERE, "has the theorems of the same names in the folders"),
                            (unpaired, UNPAIRED, f"has, with no main statement `X`, the `X{SUFFIX}`"),
                            (named, NAMED, "has, for the pairs, (names of X, names of X_detailed, both)")):
        if got != want or (isinstance(got, dict) and list(got) != list(want)):
            raise ValueError(f"R8: the folder {what} {got}; the diagram says {want}")
    lone = {}        # an unpaired `X_detailed` -> (the index items that list it with a main statement `X…`, that one)
    for u in UNPAIRED:
        n = int(u[4:6])
        mains = {s["prop"].name for s in p.compared(n, "main") if s["prop"].name.startswith(u[:-len(SUFFIX)])}
        items = [(e["item"], {d.name for d, _ in e["found"].values()}) for e in p.index(n)]
        items = [(item, got & mains) for item, got in items if u in got and got & mains]
        if not items or len(set().union(*(m for _, m in items))) != 1:
            raise ValueError(f"R8: docs/INDEX.md no longer lists {u} under an item with one main statement whose "
                             "name begins as its does; the header of band 4 names both")
        lone[u] = ([item for item, _ in items], min(items[0][1]))
    n_all = sum(a for a, _ in COUNTS.values())
    n_det = sum(b for _, b in COUNTS.values())
    n_pairs = sum(len(v) for v in pairs.values())
    if said_n != n_all:
        raise ValueError(f"R8: README.md counts {said_n} statements in {ROOT}/; the Challenge files have {n_all}")
    n_files, n_decls = sum(a for a, _ in FOLDERS.values()), sum(b for _, b in FOLDERS.values())
    cfgs = sorted({s["config"] for fs in papers.values() for s in fs})

    c = Canvas(ID, f"The further statements: the {n_all} propositions of `{ROOT}/`, paper by paper, and the "
               f"{n_det} detailed forms beside their statements",
               f"Beside the 132 main statements of `PaperDefs/`, the folder `{lat.FOLDER}/` states {n_all} more, "
               f"which its README calls “intermediate theorems, remarks and detailed forms”: propositions of "
               f"`{ROOT}/`, each with a theorem that states it with `sorry` in a Challenge file, for the tool "
               f"Comparator, and a theorem of the same name in `proof/QL/`. `{ROOT}/` has {n_files} files with "
               f"{n_decls:,} declarations; {len(FILES)} of the files hold the {n_all}. {n_det} of them have a name "
               f"that ends `{SUFFIX}`, and for {n_pairs} the paper's start file has a main statement of the name "
               "before that ending. This diagram has a row of a table for each statement and for each such pair. "
               "**No Lean was built** for this diagram and Comparator was not run: a row says what is stated and "
               "where a theorem of the same name stands, not that it is proved. The four papers are PDF files, "
               "which this diagram does not read: what a statement says of the paper is the files' own account.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: the files of `{ROOT}/` for the "
               "statements, their headings and docstrings; the Challenge files, "
               + ", ".join(f"`{k}`" for k in cfgs) + " and the files of `proof/QL/` for the chain of a statement; "
               "`docs/INDEX.md` for the printed numbers; `README.md` and `lakefile.toml` for band 1. The colours are "
               "the diagram's own; the counts of names in band 4 are a reading of the text, as its header says.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    def at(d, tail=1):
        name = "/".join(d.file.split("/")[-tail:])
        return linked(p.decl_url(d), code(f"{name}.lean:{d.line}", 60))

    def src(k):
        return linked(p.file_url(k), code(k + ".lean", 70))

    def doc(name):
        return linked(p.doc_url(name), f"`{lat.FOLDER}/{name}`")

    # ---------------------------------------------------------------------------------- band 1: what is said
    y = band(c, X0, c.y, "1 · What the folder says of the further statements",
             "Five cards of quotations, each whole: the README's and the lakefile's lines on the folder, and the "
             f"comment at the head of each paper's start file in `{ROOT}/`, its title where it has one and every "
             "paragraph. A printed number in a card is the file's.")
    qw = (WW - 4 * G) / 5
    quoted = [dict(name="The README and the lakefile", accent="grey", pill="quoted", formula=[],
                   bullets=[f"**What is formalized:** {rich(row['what'])}. **Where:** {rich(row['where'])}. "
                            f"**Checked by:** {rich(row['by'])}.",
                            f"**How the files are laid out:** `{ROOT}/`: {rich(lay[f'`{ROOT}/`'])}",
                            f"**The lakefile**, above the library `{ROOT}`: {rich(lib['said'])}"],
                   foot=[f"{doc('README.md')}, the tables “What is formalized” and “How the files are laid out”; "
                         f"{doc('lakefile.toml')}"])]
    for n, k in sorted(starts.items()):
        f = p.files[k]
        ps = [rich(" ".join(t.split())) for t in f.paragraphs()]
        if not ps:
            raise ValueError(f"R8: {k}.lean no longer has a comment at its head")
        quoted.append(dict(name=f"Paper {n}: the head of the start file", accent=lat.PAPER_ACCENT[n], pill="quoted",
                           formula=[], say=(f"{rich(f.title)}. " if f.title else "") + ps[0], bullets=ps[1:],
                           foot=[f"{src(k)}, the comment at its head, whole"]))
    hh = max(node(c, 0, 0, qw, draw=False, **kw) for kw in quoted)
    for i, kw in enumerate(quoted):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the folder
    n_thm = len(theorems)
    thm_files = sorted({d.file for d in theorems})
    y = band(c, X0, y, f"2 · The folder `{ROOT}/`, counted: {n_files} files, {n_decls:,} declarations, "
             f"{len(FILES)} files with statements",
             f"Left: the files by the folder under `{ROOT}/`; a start file `{ROOT}/P0n.lean` is counted with its "
             f"folder, and the root file `{ROOT}.lean` imports the four start files and declares nothing. Right: "
             f"the {len(FILES)} files that declare a further statement; the Challenge files take the statements "
             "file by file in this order and, within a file, in the file's order. "
             f"**The lakefile calls the library “{rich(lib['said']).split(':')[0]}”, and {n_thm} of its declarations "
             f"are theorems**, each with its proof in place and none with `sorry`: "
             + ", ".join(f"{sum(1 for d in theorems if d.file == k)} in {src(k)}" for k in thm_files)
             + ". The other declarations are definitions, structures, classes, inductive types and instances.")
    fw = [300, 90, 150, 130, 150, 150, 140]
    frows = []
    for k, (nf, nd) in FOLDERS.items():
        ks = [m for m in mine if part(m) == k]
        st = sum(b for q, (_, b) in FILES.items() if part(q) == k)
        dt = COUNTS[int(k[1:])][1] if k.startswith("P0") else 0
        label = f"`{ROOT}/{k}/`" + (f" and `{k}.lean`" if k.startswith("P0") else "") if k else f"`{ROOT}.lean`"
        frows.append({"cells": [label, str(nf), str(nd), str(sum(1 for d in theorems if part(d.file) == k) or ""),
                                f"{p.code_lines(ks):,}", str(st or ""), str(dt or "")],
                      "accent": lat.PAPER_ACCENT[int(k[1:])] if k.startswith("P0") else "grey"})
    frows.append([f"**All of `{ROOT}/`**", str(n_files), f"{n_decls:,}", str(n_thm), f"{p.code_lines(mine):,}",
                  str(n_all), str(n_det)])
    h1 = c.table(X0, y, [("Folder", fw[0]), ("Files", fw[1]), ("Declarations", fw[2]), ("Theorems", fw[3]),
                         ("Lines of code", fw[4]), ("Further statements", fw[5]), (f"`{SUFFIX}`", fw[6])], frows,
                 size=S)
    gx = X0 + sum(fw) + G
    gw = [470, 150, 140, 140, 0, 330]
    gw[4] = X1 - gx - sum(gw)
    grows = []
    for k, (nd, ns) in FILES.items():
        n = int(part(k)[1:])
        ds = sum(1 for s in papers[n] if s["prop"].file == k and s["prop"].name.endswith(SUFFIX))
        ix = sum(1 for s in papers[n] if s["prop"].file == k and s["prop"].name in listed[n])
        heads = [rich(h) if h else "(no heading)" for h in SECTIONS[k]]
        grows.append({"cells": [src(k), str(nd), f"{ns}" + (f", {ds} `{SUFFIX}`" if ds else ""), f"{ix} of {ns}",
                                " · ".join(f"{h} {m}" for h, m in zip(heads, SECTIONS[k].values())),
                                ", ".join(f"`{q.removeprefix('proof/QL/')}/` {m}" for q, m in sorted(
                                    collections.Counter(s["proof"].file.rsplit("/", 1)[0] for s in papers[n]
                                                        if s["prop"].file == k).items()))],
                      "accent": lat.PAPER_ACCENT[n]})
    h2 = c.table(gx, y, [("File", gw[0]), ("Declarations", gw[1]), ("Statements", gw[2]), ("In the index", gw[3]),
                         ("Statements under each heading of level 2", gw[4]),
                         ("Theorems of the same names, in `proof/QL/`", gw[5])], grows, size=S)
    y += max(h1, h2) + 80

    # ---------------------------------------------------------------------------------- band 3: the statements
    y = band(c, X0, y, f"3 · The {n_all} further statements, file by file",
             "A row is a proposition, `def … : Prop`, in the order of the Challenge files. It has the heading of "
             "level 2 it stands under in its file; the printed numbers `docs/INDEX.md` lists it under, where it "
             "lists it; the first paragraph of its docstring, cut at a sentence end where it is long; the theorem "
             "that states it with `sorry` and that theorem's number among the names of the configuration; and the "
             "theorem of the same name in the proofs. "
             f"The index lists {sum(a for a, _ in INDEXED.values())} of the {n_all}. One further statement, "
             "`QL.P02.Theorem_19_6`, names another, `QL.P02.QuantumStep`, and none names a main statement of its "
             "paper: a statement is written in the notions of the definitions, not in other statements. That is a "
             "reading of the text by this diagram's reader, not read against the files by eye.")
    tw = [440, 200, 420, 260, 0, 250, 330]
    tw[4] = WW - sum(tw)
    rows = []
    for n, fs in papers.items():
        ns_ = f"QL.P{n:02d}."
        cfg = cfg_of[fs[0]["config"]]
        for k in [q for q in FILES if part(q) == f"P{n:02d}"]:
            mine_ = [s for s in fs if s["prop"].file == k]
            ds = sum(1 for s in mine_ if s["prop"].name.endswith(SUFFIX))
            rows.append({"group": f"Paper {n} · `{k}.lean` · {len(mine_)} statement{'s' if len(mine_) > 1 else ''}"
                                  + (f", {ds} of them `{SUFFIX}`" if ds else "")
                                  + f" · stated with `sorry` in `{mine_[0]['challenge'].file}.lean`, named in "
                                    f"`{cfg['file']}`", "accent": lat.PAPER_ACCENT[n]})
            f = p.files[k]
            for s in mine_:
                d = s["prop"]
                u = f.under(d)[1 if f.title else 0:]
                docs = [rich(t) for t in paragraphs(d.doc)] if d.doc else []
                rows.append({"cells": [
                    f"`{d.name.removeprefix(ns_)}`", at(d), rich(u[0]) if u else "",
                    ", ".join(dict.fromkeys(listed[n].get(d.name, []))),
                    abridge(docs[0], 400) if docs else "",
                    f"{at(s['challenge'])}, {cfg['names'].index(s['name']) + 1}",
                    linked(p.decl_url(s["proof"]),
                           code(f"{s['proof'].file.removeprefix('proof/QL/')}.lean:{s['proof'].line}", 40))],
                    "accent": lat.PAPER_ACCENT[n]})
    y += c.table(X0, y, [("Proposition, without `QL.P0n.`", tw[0]), ("Stated at", tw[1]),
                         ("Under the heading", tw[2]), ("Index", tw[3]),
                         ("Its docstring, first paragraph", tw[4]), ("With `sorry` at, and its number", tw[5]),
                         ("Proved at, under `proof/QL/`", tw[6])], rows, size=S) + 80

    # ---------------------------------------------------------------------------------- band 4: the pairs
    flat = [(n, s, x, nx, nd) for n, v in pairs.items() for s, x, nx, nd in v]
    lines = {d.name: len(p.files[d.file].body(d)) for _, s, x, _, _ in flat for d in (s["prop"], x)}
    longer = sum(1 for _, s, x, _, _ in flat if lines[s["prop"].name] > lines[x.name])
    shorter = sum(1 for _, s, x, _, _ in flat if lines[s["prop"].name] < lines[x.name])
    one = [s["prop"] for _, s, x, _, nd in flat if lines[s["prop"].name] == 1 and len(nd) == 1]
    shared = sum(1 for n, s, x, _, _ in flat if set(listed[n].get(s["prop"].name, [])) & set(listed[n].get(x.name, [])))
    y = band(c, X0, y, f"4 · The {n_det} detailed forms, each beside the statement it details",
             f"A row is a pair: a further statement `X{SUFFIX}` and the main statement `X` of the same paper. "
             f"{n_pairs} of the {n_det} have one; "
             + "; ".join(f"`{u}` has none of that name, and the index lists it under "
                         + " and ".join(f"“{i}”" for i in items) + f" with `{last(m)}`"
                         for u, (items, m) in lone.items()) + ". The lines are "
             "those of the declaration without comments and blank lines; the names are the declarations the text "
             "of each names, as this diagram's reader reads a name, and those both name. **No detailed form names "
             "its statement**: each is written out again, or in one line through another definition. The counts of "
             "names were not read against the files by eye, and a count can be short: a name after a dot that "
             "follows no name and a name on a variable bound without a type are not read. What a detailed form "
             "adds is in its docstring, band 3, and in the heads of the start files, band 1.")
    pw = [430, 250, 400, 250, 90, 120, 100, 120, 100, 0]
    rw = 900
    pw[9] = WW - rw - G - sum(pw)
    prows = []
    for n, v in pairs.items():
        ns_ = f"QL.P{n:02d}."
        prows.append({"group": f"Paper {n} · {len(v)} pairs"
                               + (f" · and {sum(1 for u in UNPAIRED if u.startswith(ns_))} `{SUFFIX}` with no `X`"
                                  if any(u.startswith(ns_) for u in UNPAIRED) else ""),
                      "accent": lat.PAPER_ACCENT[n]})
        for s, x, nx, nd in v:
            d = s["prop"]
            both = [i for i in dict.fromkeys(listed[n].get(d.name, [])) if i in listed[n].get(x.name, [])]
            prows.append({"cells": [f"`{d.name.removeprefix(ns_)}`", at(d, 2 if part(d.file) == "P01" else 1),
                                    f"`{x.name}`", at(x, 2 if "/P01/" in x.file else 1),
                                    str(lines[x.name]), str(lines[d.name]), str(len(nx)), str(len(nd)),
                                    str(len(nx & nd)), ", ".join(both)], "accent": lat.PAPER_ACCENT[n]})
    c.table(X0, y, [(f"`X{SUFFIX}`, without `QL.P0n.`", pw[0]), ("At", pw[1]), ("The statement `X`", pw[2]),
                    ("At", pw[3]), ("Lines of `X`", pw[4]), (f"Lines of `X{SUFFIX}`", pw[5]),
                    ("`X` names", pw[6]), (f"`X{SUFFIX}` names", pw[7]), ("Both name", pw[8]),
                    ("Index items that list both", pw[9])], prows, size=S)
    rx = X0 + sum(pw) + G
    tx, td, tb = (sum(v[i] for v in NAMED.values()) for i in range(3))
    body = [
        f"**The pairs.** Of the {n_pairs}, the detailed form has more lines than its statement in {longer}, fewer "
        f"in {shorter}, as many in {n_pairs - longer - shorter}. {len(one)} are one line that names one "
        "declaration: " + ", ".join(f"`{last(d.name)}` of paper {int(d.name[4:6])}" for d in one) + ". "
        f"The index lists {shared} pairs under an item that has both.",
        f"**The names.** The texts of the {n_pairs} statements name {tx} declarations, counted pair by pair, those "
        f"of their detailed forms {td}, and {tb} are named by both texts of a pair.",
        f"**Checked at build time:** that the further statements are the propositions the Challenge files state "
        f"under their headings on `{ROOT}/`, as many as the README counts for each paper, each a `def … : Prop` in "
        f"a file of its paper's folder; the files, headings and counts of bands 2 and 3; that each has one theorem "
        "of the same name in the proofs, in the folders of band 2; what the index lists; which `X` a detailed form "
        "has, and that it does not name it; that the counts of names are the reader's.",
        "**Not checked:** that a statement says what the paper prints, that a docstring describes its "
        "proposition, that a detailed form implies or refines its statement, or that a proof is accepted. The "
        "counts of names were not read against the files by eye. No Lean was built and Comparator was not run "
        "for this diagram; diagram F7 draws what a build and a run of Comparator showed.",
        f"**Not drawn:** the {n_decls - n_all - n_thm:,} declarations of `{ROOT}/` that are neither a statement nor "
        f"a theorem, and the `import` lines among its {n_files} files; the texts of a pair side by side.",
    ]
    c.card(rx, y, X1 - rx, "Read: this diagram", body, "red", size=S)
    return c
