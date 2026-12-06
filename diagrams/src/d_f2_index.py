"""F2 — The index by printed number: every numbered item of the four papers, and where the folder's own index says
it is stated.

docs/INDEX.md lists, for each numbered item of a paper, files and declarations that state it, define it or prove
it. The reader (lat.Proof.index) fails unless every file the document names exists and every name it lists is a
declaration of that file, or a field of a structure of it. This diagram counts the items by paper and by kind
(ITEMS, KINDS), sorts each by the first of four places that has a declaration for it (TIERS), lists every item
with that declaration, and sets the document beside the theorems Comparator compares: which of their propositions
it lists (LISTED). The build fails if the document gives other counts."""
import collections

import lat
from cards import band
from lat import code, linked, rich
from lib import Canvas

ID, SLUG = "F2", "index"

W = 3400
S = 13.5

# The items of each paper.
ITEMS = {1: 408, 2: 139, 3: 126, 4: 71}
# The items by kind, the words before the number, over the four papers.
KINDS = {"Algorithm": 30, "Construction": 13, "Convention": 9, "Corollary": 51, "Definition": 170, "Example": 21,
         "Fact": 18, "Figure": 1, "Lemma": 220, "Problem": 1, "Proposition": 87, "Remark": 39, "Table": 14,
         "Theorem": 70}
# The four places, as the document writes the first component of a file, in the order the document gives them;
# with the library of each. An item's place is the first of them that has a file under the item.
PLACES = [("PaperDefs", "PaperDefs"), ("PaperDetails", "PaperDetails"), ("S", "QLStatement"), ("Q", "QL")]
# The items of each paper by place: PaperDefs, PaperDetails, S, Q, and those with no file.
TIERS = {1: [77, 124, 135, 71, 1], 2: [28, 25, 58, 28, 0], 3: [33, 26, 48, 19, 0], 4: [8, 23, 13, 24, 3]}
# The items the document marks `not stated`, by paper. One of them has a file all the same.
NOT_STATED = {1: ["Remark 25.20", "Table 31.2"], 4: ["Table 3.1", "Table 4.1", "Remark 6.4"]}
# The names the document lists, and those of them that are a field of a structure or a class and not a
# declaration found by its keyword.
N_NAMES = (5207, 88)
# The files the document names, of the files of the library, by place.
FILES = {"PaperDefs": (14, 18), "PaperDetails": (76, 170), "S": (343, 565), "Q": (560, 3188)}
# The propositions of the compared theorems that the document lists under some item, of all of them: by paper,
# the main statements and the further ones.
LISTED = {1: ((65, 81), (96, 104)), 2: ((22, 24), (33, 35)), 3: ((19, 19), (31, 35)), 4: ((8, 8), (15, 16))}
# How the 744 items are set in band 2: (paper, rows) for each column.
COLUMNS = [(1, 136), (1, 136), (1, 136), (2, 139), (3, 126), (4, 71)]


def build():
    p = lat.load()
    papers = [x["n"] for x in p.papers]
    index = {n: p.index(n) for n in papers}
    place_acc = {short: lat.LIB_ACCENT[lib] for short, lib in PLACES}

    def place(e):
        roots = {q.split("/")[0] for q in e["files"]}
        return next((short for short, _ in PLACES if short in roots), None)

    # ---------------------------------------------------------------------------------- the counts
    items = {n: len(index[n]) for n in papers}
    if items != ITEMS:
        raise ValueError(f"F2: docs/INDEX.md has {items} items by paper; the diagram says {ITEMS}")
    for n in papers:
        labels = [e["item"] for e in index[n]]
        if len(set(labels)) != len(labels):
            raise ValueError(f"F2: docs/INDEX.md lists an item of paper {n} twice")
        roots = {q.split("/")[0] for e in index[n] for q in e["files"]}
        if not roots <= {short for short, _ in PLACES}:
            raise ValueError(f"F2: docs/INDEX.md names files under {sorted(roots)}; the diagram knows "
                             f"{[short for short, _ in PLACES]}")
    kind_of = lambda e: e["item"].rsplit(" ", 1)[0]
    by_kind = {n: collections.Counter(kind_of(e) for e in index[n]) for n in papers}
    kinds = collections.Counter()
    for n in papers:
        kinds.update(by_kind[n])
    if dict(sorted(kinds.items())) != KINDS:
        raise ValueError(f"F2: the items by kind are {dict(sorted(kinds.items()))}; the diagram says {KINDS}")
    tiers = {n: [sum(1 for e in index[n] if place(e) == short) for short, _ in PLACES]
             + [sum(1 for e in index[n] if place(e) is None)] for n in papers}
    if tiers != TIERS:
        raise ValueError(f"F2: the items by place are {tiers}; the diagram says {TIERS}")
    not_stated = {n: [e["item"] for e in index[n] if e["note"]] for n in papers}
    not_stated = {n: v for n, v in not_stated.items() if v}
    if not_stated != NOT_STATED:
        raise ValueError(f"F2: docs/INDEX.md marks {not_stated} as not stated; the diagram says {NOT_STATED}")
    found = [v for n in papers for e in index[n] for v in e["found"].values()]
    n_names = (len(found), sum(1 for _, field in found if field))
    if n_names != N_NAMES:
        raise ValueError(f"F2: docs/INDEX.md lists {n_names[0]} names, {n_names[1]} of them fields; the diagram "
                         f"says {N_NAMES}")
    named = collections.defaultdict(set)
    names_in = collections.Counter()
    for n in papers:
        for e in index[n]:
            for q, ns in e["files"].items():
                named[q.split("/")[0]].add(p.index_path(q))
                names_in[q.split("/")[0]] += len(ns)
    files = {short: (len(named[short]), len(p.in_lib(lib))) for short, lib in PLACES}
    if files != FILES:
        raise ValueError(f"F2: docs/INDEX.md names {files} files of each library's; the diagram says {FILES}")
    for short, lib in PLACES:
        if not named[short] <= set(p.in_lib(lib)):
            raise ValueError(f"F2: a file docs/INDEX.md writes under {short}/ is not of the library {lib}")
    listed_names = {d.name for d, field in found if not field}
    listed, missing = {}, []
    for n in papers:
        row = []
        for tier in ("main", "further"):
            ss = p.compared(n, tier)
            row.append((sum(1 for s in ss if s["prop"].name in listed_names), len(ss)))
            missing += [(n, tier, s) for s in ss if s["prop"].name not in listed_names]
        listed[n] = tuple(row)
    if listed != LISTED:
        raise ValueError(f"F2: of the compared propositions docs/INDEX.md lists {listed}; the diagram says {LISTED}")
    if [n for n, _ in COLUMNS] != sorted(n for n, _ in COLUMNS) or \
            {n: sum(r for m, r in COLUMNS if m == n) for n in papers} != ITEMS:
        raise ValueError(f"F2: COLUMNS does not set the {ITEMS} items of each paper")
    total = sum(ITEMS.values())
    n_listed = sum(a for n in papers for a, _ in listed[n])
    n_compared = sum(b for n in papers for _, b in listed[n])
    opening = lat.paragraphs(p.doc("docs/INDEX.md").split("\n## ", 1)[0].split("\n", 1)[1])
    if len(opening) != 1 or "a selection of the files and declarations" not in opening[0]:
        raise ValueError("F2: docs/INDEX.md no longer opens with one paragraph that calls its lists a selection")

    isrc = linked(p.doc_url("docs/INDEX.md"), code(lat.FOLDER + "/docs/INDEX.md", 60))
    c = Canvas(ID, f"The index by printed number: the {total} numbered items of the four papers, and where each is "
               "stated",
               f"The folder `{lat.FOLDER}/` keeps an index, `docs/INDEX.md`: for each numbered item of a paper, a "
               "theorem, a lemma, a definition, an algorithm, the files and declarations that state it, define it "
               "or prove it. This diagram reads it against the Lean files. Every file it names exists, and every "
               f"one of the {n_names[0]:,} names it lists is declared in the file it is listed for: "
               f"{n_names[0] - n_names[1]:,} as a declaration found by its keyword, {n_names[1]} as a field of a "
               "structure or a class. The build stops if one is not. Band 1 counts the items; band 2 lists all "
               f"{total}, each with the first declaration the document gives for it; band 3 sets the document "
               "beside the theorems Comparator compares. **No Lean was built**, and the papers are not read: that "
               "an item of this list is an item of a paper, and that a declaration states it, are the document's "
               "words, not this diagram's.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `docs/INDEX.md` for every item, file "
               "and name; the Lean files it names, for the declarations; `Challenge/` and the `comparator-*.json` "
               "for the compared theorems (diagram R1). The counts, the sorting by place and the colours are the "
               "diagram's own.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1

    # ---------------------------------------------------------------------------------- band 1: in numbers
    y = band(c, X0, c.y, "1 · The index in numbers",
             "The document's own account of itself, quoted: “" + rich(opening[0]) + "” An item's **place** is the "
             "first of `PaperDefs/`, `PaperDetails/`, `S/` and `Q/` under which the document lists a file for it, "
             "in that order, which is the order the document gives them in.")
    kw = [200] + [90] * len(papers) + [90]
    krows = [[k] + [str(by_kind[n][k]) if by_kind[n][k] else "" for n in papers] + [str(v)]
             for k, v in sorted(KINDS.items(), key=lambda t: (-t[1], t[0]))]
    krows.append({"cells": ["All"] + [str(ITEMS[n]) for n in papers] + [str(total)], "accent": "grey"})
    c.text(X0, y + 15, "Items by kind", 15, "muted", bold=True)
    kh = c.table(X0, y + 30, [("Kind", kw[0])] + [(f"Paper {n}", 90) for n in papers] + [("All", 90)], krows,
                 size=S)
    x2 = X0 + sum(kw) + 60
    pw = [430] + [90] * len(papers) + [90]
    said = {"PaperDefs": "`PaperDefs/`: the main theorems", "PaperDetails": "`PaperDetails/`: the further statements",
            "S": "`S/`, which is `proof/QLStatement/`: the full statements",
            "Q": "`Q/`, which is `proof/QL/`: the proofs"}
    prow = [{"cells": [said[short]] + [str(TIERS[n][i]) for n in papers]
             + [str(sum(TIERS[n][i] for n in papers))], "accent": place_acc[short]}
            for i, (short, _) in enumerate(PLACES)]
    prow.append({"cells": ["no file: the document says “not stated”"] + [str(TIERS[n][4]) or "" for n in papers]
                 + [str(sum(TIERS[n][4] for n in papers))], "accent": "grey"})
    c.text(x2, y + 15, "Items by place: the first that has a file for the item", 15, "muted", bold=True)
    ph = c.table(x2, y + 30, [("Place", pw[0])] + [(f"Paper {n}", 90) for n in papers] + [("All", 90)], prow,
                 size=S)
    fw = [430, 150, 150, 150]
    frow = [{"cells": [said[short].split(":")[0], f"{FILES[short][0]:,}", f"{FILES[short][1]:,}",
                       f"{names_in[short]:,}"], "accent": place_acc[short]} for short, _ in PLACES]
    frow.append({"cells": ["All", f"{sum(a for a, _ in FILES.values()):,}", f"{sum(b for _, b in FILES.values()):,}",
                           f"{n_names[0]:,}"], "accent": "grey"})
    c.text(x2, y + 30 + ph + 34 + 15, "Files and names the document lists, by place", 15, "muted", bold=True)
    fh = c.table(x2, y + 30 + ph + 34 + 30, [("Place", fw[0]), ("Files named", fw[1]),
                                            ("Files of the library", fw[2]), ("Names listed", fw[3])], frow, size=S)
    x3 = x2 + sum(pw) + 60
    ns_items = []
    for n, its in NOT_STATED.items():
        for it in its:
            e = next(e for e in index[n] if e["item"] == it)
            ns_items.append(f"{it} of paper {n}: “{e['note']}”"
                            + (", and all the same " + ", ".join(f"`{x}` in `{q}`" for q, xs in e["files"].items()
                                                                 for x in xs) if e["files"] else ""))
    hh = max(kh, ph + 34 + 30 + fh) + 30
    c.card(x3, y, X1 - x3, "Read: the counts", [
        f"**Checked for every entry.** The {sum(a for a, _ in FILES.values()):,} files exist. Each of the "
        f"{n_names[0]:,} names is declared in its file once `QL.` and, under paper n, `P0n.` are supplied, which "
        f"the document says it leaves out. {n_names[1]} of them are fields: the name without its last component "
        "is a structure or a class of the file, and a line of its text opens with the last component.",
        f"**The reader was wrong first.** On the first run two names were found in no file: `closestText` and "
        "`Rand.pairs`, each a `def` written on the line after its modifiers, indented. The reader looked for a "
        "keyword at the start of a line. It now reads such a line with the one above; three declarations of the "
        "folder are written so.",
        f"**Most items are stated below the main theorems.** {sum(TIERS[n][0] for n in papers)} of the {total} "
        f"have a declaration in `PaperDefs/`; for {sum(TIERS[n][2] + TIERS[n][3] for n in papers)} the first is "
        "in `proof/`, whose statements Comparator does not compare (the README's table “What is formalized”, "
        "last row).",
        "**Not stated, by the document:** " + "; ".join(ns_items) + ".",
        "**A selection.** The document lists some declarations of a file and marks more with “…”. A file or a "
        "declaration it does not list is not thereby unused: "
        f"{FILES['Q'][1] - FILES['Q'][0]:,} of the {FILES['Q'][1]:,} files of `proof/QL/` are named under no item.",
    ], "red", h=hh, size=S)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: every item
    y = band(c, X0, y, f"2 · All {total} items",
             "A row is an item, in the document's order; paper 1 fills the first three columns. **First "
             "declaration:** the first name the document lists for the item, under its first file, linked to its "
             "line; a row's colour is the place of that file. The four narrow columns count the names the "
             "document lists for the item under `PaperDefs/` (D), `PaperDetails/` (d), `S/` (S) and `Q/` (Q).")
    y += c.legend(X0, y, [("box", place_acc[short], said[short]) for short, _ in PLACES]
                  + [("box", "grey", "not stated")], title="Legend") + 26
    GC = 36
    cw = (X1 - X0 - (len(COLUMNS) - 1) * GC) / len(COLUMNS)
    nw = 34
    iw = 142
    dw = int(cw - iw - 4 * nw)
    start = collections.Counter()
    bottom = y
    for i, (n, rows) in enumerate(COLUMNS):
        chunk = index[n][start[n]:start[n] + rows]
        start[n] += rows
        trows = []
        for e in chunk:
            pl = place(e)
            cnt = collections.Counter()
            for q, ns in e["files"].items():
                cnt[q.split("/")[0]] += len(ns)
            if e["files"]:
                q0 = next(iter(e["files"]))
                first = e["files"][q0][0] if e["files"][q0] else None
                if first:
                    d, field = e["found"][(q0, first)]
                    cell = linked(p.decl_url(d), code(first, 26))
                else:
                    cell = linked(p.file_url(p.index_path(q0)), code(q0, 26))
            else:
                cell = e["note"]
            trows.append({"cells": [e["item"], cell] + [str(cnt[short]) if cnt[short] else ""
                                                        for short, _ in PLACES], "accent": place_acc.get(pl, "grey")})
        x = X0 + i * (cw + GC)
        c.text(x, y + 15, f"Paper {n}, items {start[n] - rows + 1} to {start[n]}", 15,
               lat.PAPER_ACCENT[n], bold=True)
        h = c.table(x, y + 28, [("Item", iw), ("First declaration", dw), ("D", nw), ("d", nw), ("S", nw),
                                ("Q", nw)], trows, size=12, hsize=12, pad=6)
        bottom = max(bottom, y + 28 + h)
    y = bottom + 70

    # ---------------------------------------------------------------------------------- band 3: beside R1
    y = band(c, X0, y, "3 · The index beside the compared theorems",
             f"Diagram R1 counts {n_compared} theorems of the papers that Comparator compares, each stating one "
             "proposition of `PaperDefs/` or `PaperDetails/`. The index is by printed number, so a proposition "
             f"with none need not be in it. It lists {n_listed} of the {n_compared} under some item; the table on "
             f"the right has the other {n_compared - n_listed}.")
    lw_ = [200, 250, 250]
    lrow = [{"cells": [f"Paper {n}", f"{listed[n][0][0]} of {listed[n][0][1]}", f"{listed[n][1][0]} of {listed[n][1][1]}"],
             "accent": lat.PAPER_ACCENT[n]} for n in papers]
    lrow.append({"cells": ["All", f"{sum(listed[n][0][0] for n in papers)} of {sum(listed[n][0][1] for n in papers)}",
                           f"{sum(listed[n][1][0] for n in papers)} of {sum(listed[n][1][1] for n in papers)}"],
                 "accent": "grey"})
    c.text(X0, y + 15, "Propositions the index lists", 15, "muted", bold=True)
    lh = c.table(X0, y + 30, [("", lw_[0]), ("Main statements", lw_[1]), ("Further statements", lw_[2])], lrow,
                 size=S)
    n_abs = sum(1 for _, _, s in missing if s["prop"].last.startswith(("Abstract_", "Statement_")))
    n_min = sum(1 for _, _, s in missing if s["prop"].name.startswith("QL.Minimal."))
    own = [
        f"**Read with care.** The {n_compared - n_listed} propositions on the right are compared by Comparator "
        "like the others; they are missing from an index of printed numbers, not from the formalization. "
        f"{n_abs} of them are named `Abstract_…` or `Statement_…`, for a sentence of an abstract or of the "
        f"running text, which has no number; {n_min} are in the namespace `QL.Minimal`, the short forms of "
        "`PaperDefs/P01/Cases.lean`. That reading is of the names alone.",
        "**The other way round** is not a count this diagram can make: an item of a paper that the index leaves "
        "out is invisible here, because the papers are not read.",
    ]
    c.card(X0, y + 30 + lh + 34, sum(lw_), "Read: this band", own, "red", size=S)
    mx = X0 + sum(lw_) + 60
    half = (len(missing) + 1) // 2
    mw = [110, 470, 380]
    mh = 0
    for j, part in enumerate((missing[:half], missing[half:])):
        mrow = [{"cells": [f"{n}, {tier}", code(s["prop"].name, 44),
                           linked(p.decl_url(s["prop"]), code(f"{s['prop'].file}.lean:{s['prop'].line}", 40))],
                 "accent": lat.PAPER_ACCENT[n]} for n, tier, s in part]
        mh = max(mh, c.table(mx + j * (sum(mw) + 40), y + 30,
                             [("Paper", mw[0]), ("Proposition the index does not list", mw[1]), ("Stated at", mw[2])],
                             mrow, size=S))
    c.text(mx, y + 15, f"The {len(missing)} compared propositions under no item", 15, "muted", bold=True)
    return c
