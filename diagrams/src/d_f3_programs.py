"""F3 — The statements on explicit programs: the README of proof/QLStatement/, its table of lines counted again
from the files, the 44 files of the main theorems, and the 39 rows of its table of the forms of the clause.

proof/QLStatement/ states the results of the four papers with the printed algorithms written out, and that a
program executes them. Its README sorts the files into three tiers and gives a table of lines by folder and tier.
This diagram quotes the README's account, counts the lines again by a rule it states (band 2), lists the files
the README calls the files of the main theorems (band 3), and looks for each name of the table of forms in the
files that table gives for it (band 4). Everything is read at build time (lat.py); the records below are what
the files are expected to give. The build fails if a number of the README's table is not the reader's."""
import collections
import re

import lat
from cards import band, node
from lat import abridge, code, codes, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "F3", "programs"

ROOT = "proof/QLStatement"
NAMED_DIR = "proof/QL/Named"
W = 3400
G = 64
S = 13.5
ACCENT = {"Base": "grey", "Cited": "amber", "P01": "blue", "P02": "teal", "P03": "violet", "P04": "brown"}

# The README's sections of level 2, in order.
SECTIONS = ["Three tiers", "What time and memory mean", "The forms of the clause (`Base/Tie`)", "Lines",
            "The files of the main theorems", "Keys of cited works"]
# The README's table of lines, folder -> (main line, lemmas and side claims, texts): lines without the licence
# header. The build reads the table and counts the files; both must be this.
LINES = {"Base": (8263, 1024, 3337), "Cited": (1070, 106, 4208), "P01": (8859, 8312, 9205),
         "P02": (1229, 2980, 3922), "P03": (2422, 1932, 3870), "P04": (479, 794, 847)}
# folder -> the files the reader's rule puts in (the main line, the lemmas and side claims, the texts).
TIERS = {"Base": (144, 24, 33), "Cited": (12, 2, 21), "P01": (50, 96, 56), "P02": (9, 27, 18), "P03": (12, 22, 22),
         "P04": (4, 6, 6)}
# Other counts of the README's section "Lines", and what the reader's rule leaves where the README's words do not
# say: each (files, lines without the licence header), or a number of lines.
COUNTS = {
    "main line in Base/Tie": (59, 4388),
    "lines of proof/QL with `-- PAPER`": 2502,
    "PaperDefs/": (17, 6632),
    "PaperDefs/Common/": (5, 2224),
    "PaperDetails/": (169, 13047),
    "main line under Lemmas/ or Side/": (3, 399),
    "not reached, outside Lemmas/ and Side/": (28, 1258),
    "texts no main file reaches": (12, 1125),
    "under a folder Text/ and not a text": (12, 519),
    "named Text.lean and not a text": (1, 103),
}
# The files of the main theorems, as the README lists them: folder -> (files, lines without the licence header,
# declarations, definitions `: Prop`).
FILES = {"Cited": (10, 758, 76, 33), "P01": (20, 4100, 497, 249), "P02": (5, 933, 100, 70),
         "P03": (6, 1665, 165, 105), "P04": (3, 442, 57, 48)}
# The `import` lines of the 564 files, by the library of the file named, and by the first word of a module outside
# the folder lattices/.
IMPORTS = {"CryptoDefs": 4, "PaperDefs": 56, "PaperDetails": 151, "QLStatement": 1232}
OUTSIDE = {"Batteries": 2, "Mathlib": 173}
# The declarations of the 564 files, by keyword.
KINDS = {"abbrev": 778, "class": 60, "def": 6191, "inductive": 34, "instance": 55, "structure": 756, "theorem": 203}
# The table of the forms of the clause: (rows, names in the column "Form", names the reader finds declared in the
# files of the column "File").
FORMS = (39, 122, 121)
# The names it does not find there: name -> the column "File" of its row.
NOT_FOUND = {"stopped": "`Guest/Clocked`"}
# The column "Named programs" of the table of lines, row -> the files of proof/QL/Named/ it names; for `P01`, whose
# cell is a phrase, the files directly in that folder that no other row names.
PROGRAMS = {"Cited": 7, "PaperDefs/P01/Cases, PaperDetails/P01/Cases": 9, "P01": 45, "P02": 14, "P03": 10,
            "P04": 1}
# Sentences of the README that the diagram's own sentences rest on: each must still be there.
SAID = [
    "It imports Mathlib (with Batteries), `CryptoDefs`, `PaperDefs` and `PaperDetails` only",
    "Paths are read from `proof/`, but `PaperDefs/` and `PaperDetails/` lie in the root of the project.",
    "Lines are counted without the license headers.",
    "The main line is counted by imports: the files below and all that they import, without the texts.",
    "`Base/Routines` has the routines that several papers call, and `Base/Tasks` the tasks that the papers cite "
    "without a procedure",
    "the files not named after another paper",
    "The proofs are in `QL/`",
]


def build():
    p = lat.load()
    r = p.programs_readme()
    name = r["name"]
    md = " ".join(p.doc(name).split())
    for s in SAID:
        if s not in md:
            raise ValueError(f"F3: {name} no longer says {s!r}")
    if r["sections"] != SECTIONS:
        raise ValueError(f"F3: the sections of {name} are {r['sections']}; the diagram says {SECTIONS}")
    mine = sorted(k for k in p.files if k.startswith(ROOT + "/"))
    root = p.files[ROOT]
    if root.imports or root.decls:
        raise ValueError(f"F3: {ROOT}.lean imports or declares; the subtitle says that it does neither")
    if any(not p.files[k].licence for k in mine):
        raise ValueError(f"F3: a file of {ROOT}/ has no licence header; band 2 says that each has one")
    if any(len(k.split("/")) < 4 for k in mine):
        raise ValueError(f"F3: a file stands directly in {ROOT}/; band 2 takes each file in a folder under it")

    def folder(k):
        return k.split("/")[2]

    def own(ks):
        return sum(p.files[k].own_lines for k in ks)

    def pair(ks):
        ks = list(ks)
        return (len(ks), own(ks))

    # ---------------------------------------------------------------------------------- the files of the main theorems
    main_files = {fo: [f"{ROOT}/{fo}/{n}" for n in ns] for fo, ns in r["main"].items()}
    for fo, ks in main_files.items():
        gone = [k for k in ks if k not in p.files]
        if gone or len(set(ks)) != len(ks):
            raise ValueError(f"F3: {name} lists as files of the main theorems of {fo} {gone}, which are no files, "
                             "or one twice")

    def reach(starts):
        seen, todo = set(), list(starts)
        while todo:
            k = todo.pop()
            if k not in seen:
                seen.add(k)
                todo += p.files[k].imports
        return seen

    def is_prop(d):
        return d.kind == "def" and bool(re.search(r":\s*Prop\s*:=", p.text_of(d)))

    reached = reach(k for ks in main_files.values() for k in ks)
    files = {fo: (len(ks), own(ks), sum(len(p.files[k].decls) for k in ks),
                  sum(1 for k in ks for d in p.files[k].decls if is_prop(d))) for fo, ks in main_files.items()}

    # ---------------------------------------------------------------------------------- the three tiers, by the rule
    def is_text(k):
        ps = k.split("/")
        return ps[3] == "Text" or (ps[2] == "Base" and ps[3] in ("Routines", "Tasks"))

    def tier(k):
        return 2 if is_text(k) else 0 if k in reached else 1

    def aside(k):
        return bool(set(k.split("/")[3:-1]) & {"Lemmas", "Side"})

    by = collections.defaultdict(lambda: ([], [], []))
    for k in mine:
        by[folder(k)][tier(k)].append(k)
    lines = {fo: tuple(own(v) for v in by[fo]) for fo in sorted(by)}
    tiers = {fo: tuple(len(v) for v in by[fo]) for fo in sorted(by)}
    tie = [k for k in by["Base"][0] if k.startswith(f"{ROOT}/Base/Tie/")]
    counts = {
        "main line in Base/Tie": pair(tie),
        "lines of proof/QL with `-- PAPER`": sum(1 for k, f in p.files.items() if k.startswith("proof/QL/")
                                                for ln in f.raw if "-- PAPER" in ln),
        "PaperDefs/": pair(k for k in p.files if k.startswith("PaperDefs/")),
        "PaperDefs/Common/": pair(k for k in p.files if k.startswith("PaperDefs/Common/")),
        "PaperDetails/": pair(k for k in p.files if k.startswith("PaperDetails/")),
        "main line under Lemmas/ or Side/": pair(k for k in mine if tier(k) == 0 and aside(k)),
        "not reached, outside Lemmas/ and Side/": pair(k for k in mine if tier(k) == 1 and not aside(k)),
        "texts no main file reaches": pair(k for k in mine if tier(k) == 2 and k not in reached),
        "under a folder Text/ and not a text": pair(k for k in mine if tier(k) != 2 and "Text" in k.split("/")[3:-1]),
        "named Text.lean and not a text": pair(k for k in mine if tier(k) != 2 and k.endswith("/Text")),
    }
    imports = dict(sorted(collections.Counter(p.files[i].library for k in mine for i in p.files[k].imports).items()))
    outside = dict(sorted(collections.Counter(m.split(".")[0] for k in mine for m in p.files[k].outside).items()))
    kinds = dict(sorted(collections.Counter(d.kind for k in mine for d in p.files[k].decls).items()))

    # ---------------------------------------------------------------------------------- the README's table of lines
    def numbers(cell):
        return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", cell)]

    said, programs, all_row = {}, {}, None
    named_files = sorted(k for k in p.files if k.startswith(NAMED_DIR + "/") and len(k.split("/")) == 4)
    listed = {}                  # row -> the files of proof/QL/Named/ its cell names
    for row in r["lines"]:
        key = ", ".join(codes(row["folder"])) or row["folder"]
        nums = [numbers(row[x]) for x in ("main", "lemmas", "texts")]
        if key == "all":
            all_row = tuple(n[0] for n in nums)
            if row["named"] or any(len(n) != 1 for n in nums):
                raise ValueError(f"F3: {name}, Lines: cannot read the row `all`: {row}")
            continue
        if any(nums):
            if [len(n) for n in nums] != ([2, 1, 1] if key == "Base" else [1, 1, 1]):
                raise ValueError(f"F3: {name}, Lines: cannot read the numbers of the row {key}: {row}")
            said[key] = tuple(n[0] for n in nums)
            if key == "Base" and (codes(row["main"]) != ["Tie"] or nums[0][1] != COUNTS["main line in Base/Tie"][1]):
                raise ValueError(f"F3: {name}, Lines: the row `Base` says {row['main']!r} of its main line; the "
                                 f"diagram says {COUNTS['main line in Base/Tie'][1]:,} in `Tie`")
        if not row["named"]:
            continue
        if key == "P01":
            if row["named"] != SAID[5]:
                raise ValueError(f"F3: {name}, Lines: the named programs of `P01` are now {row['named']!r}")
            continue
        ks = [f"{NAMED_DIR}/{x.strip()}" for x in row["named"].split(",")]
        if any(k not in p.files for k in ks) or len(set(ks)) != len(ks):
            raise ValueError(f"F3: {name}, Lines: the row {key} names a program that is no file of {NAMED_DIR}/, "
                             f"or one twice: {[k for k in ks if k not in p.files]}")
        listed[key] = ks
        programs[key] = len(ks)
    taken = [k for ks in listed.values() for k in ks]
    if len(set(taken)) != len(taken):
        raise ValueError(f"F3: {name}, Lines: two rows name one file of {NAMED_DIR}/")
    listed["P01"] = [k for k in named_files if k not in taken]
    programs["P01"] = len(listed["P01"])
    programs = {k: programs[k] for k in PROGRAMS if k in programs} | {k: v for k, v in programs.items()
                                                                     if k not in PROGRAMS}
    para = " ".join(r["counted"][0].split()) if len(r["counted"]) == 1 else ""
    m = re.search(r"The ([\d,]+) theorems of `QL/` that are marked `PAPER` are not counted\. Neither are the files "
                  r"of `PaperDefs/` \(([\d,]+) lines, ([\d,]+) of them in `Common`\) and `PaperDetails/` "
                  r"\(([\d,]+) lines\)\.", para)
    if not m:
        raise ValueError(f"F3: {name}, Lines: its paragraph no longer gives the four counts the diagram reads: "
                         f"{para!r}")
    said_other = [int(x.replace(",", "")) for x in m.groups()]
    got_other = [counts["lines of proof/QL with `-- PAPER`"], counts["PaperDefs/"][1], counts["PaperDefs/Common/"][1],
                 counts["PaperDetails/"][1]]
    for got, want, what in (
            (said, LINES, f"{name}, Lines, gives (main line, lemmas and side claims, texts)"),
            (lines, LINES, f"the files of {ROOT}/ have, by the diagram's rule, lines in (main line, lemmas and side "
                           "claims, texts)"),
            (tiers, TIERS, f"the files of {ROOT}/ are, by the diagram's rule, in (main line, lemmas and side claims, "
                           "texts)"),
            (counts, COUNTS, "the folder has the counts"),
            (files, FILES, f"{name} lists the files of the main theorems, with (files, lines, declarations, "
                           "definitions `: Prop`)"),
            (imports, IMPORTS, f"the files of {ROOT}/ import, by library,"),
            (outside, OUTSIDE, f"the files of {ROOT}/ import from outside the folder, by first word,"),
            (kinds, KINDS, f"the declarations of {ROOT}/ are, by keyword,"),
            (programs, PROGRAMS, f"{name}, Lines, names the files of {NAMED_DIR}/")):
        if got != want or list(got) != list(want):
            raise ValueError(f"F3: {what} {got}; the diagram says {want}")
    total = tuple(sum(v[i] for v in LINES.values()) for i in range(3))
    if all_row != total:
        raise ValueError(f"F3: {name}, Lines: the row `all` is {all_row}; its rows sum to {total}")
    if said_other != got_other:
        raise ValueError(f"F3: {name}, Lines, counts {said_other} (lines with PAPER, lines of PaperDefs/, of them in "
                         f"Common, lines of PaperDetails/); the files give {got_other}")
    if set(imports) - {"CryptoDefs", "PaperDefs", "PaperDetails", "QLStatement"} or set(outside) - {"Mathlib",
                                                                                                    "Batteries"}:
        raise ValueError(f"F3: the files of {ROOT}/ import {imports} and {outside}; {name} says Mathlib, Batteries, "
                         "CryptoDefs, PaperDefs and PaperDetails only")
    if any(not p.files[k].head.startswith("TRUSTED") for k in mine):
        raise ValueError(f"F3: a file of {ROOT}/ has a head that does not begin `TRUSTED`; band 3 says each does")
    theorems = [d for k in mine for d in p.files[k].decls if d.kind in ("theorem", "lemma")]
    if any("sorry" in p.text_of(d) for d in theorems):
        raise ValueError(f"F3: a theorem of {ROOT}/ has `sorry` in its text; band 3 says that none has")

    # ---------------------------------------------------------------------------------- the forms of the clause
    def files_of(path):
        """The files a path of the column "File" names: under the folder's root for PaperDefs/ and PaperDetails/,
        else under proof/QLStatement/Base/Tie/, else under proof/QLStatement/; a file, or every file of a folder."""
        q = path.rstrip("*").rstrip("/")
        bases = [""] if q.startswith(("PaperDefs/", "PaperDetails/")) else [f"{ROOT}/Base/Tie/", f"{ROOT}/"]
        for b in bases:
            hit = [k for k in p.files if k == b + q or k.startswith(b + q + "/")]
            if hit:
                return b + q, sorted(hit)
        raise ValueError(f"F3: {name}, The forms of the clause: {path!r} is no file or folder under "
                         f"{' or '.join(repr(b) for b in bases)}")

    forms, not_found, n_names, n_found = [], {}, 0, 0
    for form, where, says in r["forms"]:
        ns = codes(form)
        if not ns or not codes(where):
            raise ValueError(f"F3: {name}, The forms of the clause: a row with no name or no file: {form!r}")
        taken_ = [files_of(q) for cell in codes(where) for q in lat.braces(cell)]
        ks = sorted({k for _, hit in taken_ for k in hit})
        found = {}
        for n in ns:
            rx = re.compile(r"(?:^|\.)" + re.escape(n.rstrip("*")) + (r"[\w']*$" if n.endswith("*") else "$"))
            ds = [d for k in ks for d in p.files[k].decls if rx.search(d.name)]
            found[n] = ds
            n_names += 1
            if ds:
                n_found += 1
            else:
                if n in not_found:
                    raise ValueError(f"F3: {name}, The forms of the clause: {n} is not found in two rows")
                not_found[n] = where
        forms.append((form, where, says, taken_, ks, found))
    if (len(forms), n_names, n_found) != FORMS or not_found != NOT_FOUND:
        raise ValueError(f"F3: {name}, The forms of the clause, has (rows, names, names found in the files given) "
                         f"{(len(forms), n_names, n_found)} and, not found, {not_found}; the diagram says {FORMS} "
                         f"and {NOT_FOUND}")

    n_files, n_decls = len(mine), sum(KINDS.values())
    n_main = sum(a for a, *_ in FILES.values())
    lib_row = next(x for x in p.libs if x["name"] == "QLStatement")
    lay = {cell: text for cell, text in p.layout}
    if f"`{ROOT}/`" not in lay:
        raise ValueError(f"F3: README.md, “How the files are laid out”, no longer has a row for `{ROOT}/`")
    what_row = next((x for x in p.formalized if f"{ROOT}/" in codes(x["where"])), None)
    if what_row is None:
        raise ValueError(f"F3: README.md, “What is formalized”, no longer has a row with `{ROOT}/`")

    c = Canvas(ID, f"The statements on explicit programs: `{ROOT}/`, its README's table of lines counted again, "
               f"the {n_main} files of its main theorems and the {FORMS[0]} forms of its clause",
               f"The folder `{lat.FOLDER}/` states the results of the four papers a second time in `{ROOT}/`, with "
               "the printed algorithms written out and a clause that a program executes them; the lakefile says of "
               f"this library that “{rich(lib_row['said'])}” It has {n_files} files with {n_decls:,} declarations, and "
               f"a root file `{ROOT}.lean` that imports and declares nothing. Its README sorts the files into three "
               f"tiers and counts their lines: {total[0]:,} in the main line, {total[1]:,} in lemmas and side "
               f"claims, {total[2]:,} in texts of the algorithms. This diagram quotes that account, counts the "
               f"lines again from the files by a rule it states, lists the {n_main} files the README calls the "
               f"files of the main theorems, and looks for each of the {FORMS[1]} names of the README's table of the "
               "forms of the clause in the files that table gives. **No Lean was built** for this diagram: it says "
               "what is stated and where, not that a statement is proved or that a program executes a text. The "
               "four papers are PDF files, which this diagram does not read.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `{name}`; the {n_files} files of "
               f"`{ROOT}/`, their `import` lines, licence headers, heads and declarations; the names of the files "
               f"of `{NAMED_DIR}/`; the lines of `proof/QL/`, `PaperDefs/` and `PaperDetails/` for the counts of "
               "band 2; `README.md` and `lakefile.toml` for band 1. The colours are the diagram's own, and so is "
               "the rule of band 2 where the README's words leave a file open.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    def src(k, limit=70, strip=""):
        return linked(p.file_url(k), code(k.removeprefix(strip) + ".lean", limit))

    def doc(nm):
        return linked(p.doc_url(nm), f"`{lat.FOLDER}/{nm}`")

    def fl(pr, what="lines"):
        return f"{pr[1]:,} {what} in {pr[0]} file{'s' if pr[0] != 1 else ''}"

    # ---------------------------------------------------------------------------------- band 1: what is said
    y = band(c, X0, c.y, f"1 · What the README of `{ROOT}/` says of the folder, of its three tiers and of its count",
             f"Five cards of quotations from {doc(name)}, each paragraph whole: the paragraph that opens it; the "
             "three numbered items of its section “Three tiers”; and the paragraph of that section on the two "
             "parts of a statement, with the paragraph that stands above the table of its section “Lines”. The "
             f"README has {len(r['intro'])} paragraphs before its first section and {len(SECTIONS)} sections; the "
             "others are not quoted here. Paths in a card are the README's, read from `proof/`.")
    tier_ps = paragraphs(lat.section(p.doc(name), "Three tiers", name))
    two = next((t for t in tier_ps if t.startswith("A statement on an algorithm has two parts")), None)
    if two is None:
        raise ValueError(f"F3: {name}, Three tiers, no longer has the paragraph “A statement on an algorithm has "
                         "two parts”")
    qw = (WW - 4 * G) / 5
    quoted = [dict(name="The folder", accent="grey", pill="quoted", formula=[],
                   say=rich(r["intro"][0]),
                   bullets=[f"**The README of the folder `{lat.FOLDER}/`, “What is formalized”:** "
                            f"{rich(what_row['what'])}. **Where:** {rich(what_row['where'])}. **Checked by:** "
                            f"{rich(what_row['by'])}.",
                            f"**“How the files are laid out”:** `{ROOT}/`: {rich(lay[f'`{ROOT}/`'])}",
                            f"**The lakefile**, above the library `QLStatement`: {rich(lib_row['said'])}"],
                   foot=[f"{doc(name)}, its first paragraph; {doc('README.md')}; {doc('lakefile.toml')}"])]
    for i, (title, text) in enumerate(r["tiers"], 1):
        quoted.append(dict(name=f"Tier {i}: {lat.plain(title)[0].lower()}{lat.plain(title)[1:]}", accent="grey",
                           pill="quoted", formula=[], say=rich(text),
                           foot=[f"{doc(name)}, “Three tiers”, item {i}, whole"]))
    quoted.append(dict(name="The clause, and the count", accent="grey", pill="quoted", formula=[],
                       say=rich(two), bullets=[f"**“Lines”:** {rich(r['counted'][0])}"],
                       foot=[f"{doc(name)}, “Three tiers”, the paragraph on the two parts, and “Lines”, the "
                             "paragraph above the table, each whole"]))
    hh = max(node(c, 0, 0, qw, draw=False, **kw) for kw in quoted)
    for i, kw in enumerate(quoted):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the lines
    cn = COUNTS
    y = band(c, X0, y, f"2 · The README's table of lines, counted again: {total[0]:,}, {total[1]:,} and {total[2]:,} "
             f"lines in {n_files} files",
             "A row of the left table is a row of the README's table: beside each number the README gives stands "
             "the reader's count, and **the build fails unless the two are equal**. The README says how it "
             "counts: “Lines are counted without the license headers. The main line is counted by imports: the "
             "files below and all that they import, without the texts.” **The rule is this diagram's where those "
             f"words leave a file open.** A line is a line of a file after its licence header, the comment at "
             f"its top that begins `Copyright`; each of the {n_files} files has one. **A text** is a file under the "
             "folder `Text/` at the top of `Cited/` or of a paper's folder, or under `Base/Routines/` or "
             "`Base/Tasks/`, which the README's third item names with the texts. **The main line** is every other "
             f"file that the {n_main} files of band 3 reach by `import` lines, themselves included. **Lemmas and "
             "side claims** are the files that are left. With this rule every number of the table is the "
             "README's; the right table says where the rule and the README's words part: files of `Lemmas/` or "
             "`Side/` that a main file imports, files outside those folders that none imports, and files "
             "under a folder `Text/` that are not counted as texts.")
    aw = [330, 250, 300, 140, 270, 110, 270, 280]
    arows = []
    for row in r["lines"]:
        key = ", ".join(codes(row["folder"])) or row["folder"]
        if key in LINES:
            v = by[key]
            cells = [rich(row["folder"]), rich(row["main"]),
                     fl(pair(v[0])) + (f", {cn['main line in Base/Tie'][1]:,} of them in "
                                       f"{cn['main line in Base/Tie'][0]} files of `Base/Tie/`" if key == "Base" else ""),
                     rich(row["lemmas"]), fl(pair(v[1])), rich(row["texts"]), fl(pair(v[2])),
                     fl(pair(v[0] + v[1] + v[2]))]
            arows.append({"cells": cells, "accent": ACCENT[key]})
        elif key == "all":
            arows.append([f"**{rich(row['folder'])}**", rich(row["main"]),
                          fl((sum(t[0] for t in TIERS.values()), total[0])), rich(row["lemmas"]),
                          fl((sum(t[1] for t in TIERS.values()), total[1])), rich(row["texts"]),
                          fl((sum(t[2] for t in TIERS.values()), total[2])), fl(pair(mine))])
        else:
            arows.append([rich(row["folder"]), "", "", "", "", "", "", "no file of this folder: the README's row "
                          "is for the named programs alone"])
    h1 = c.table(X0, y, [("Folder, as the README writes it", aw[0]), ("Main line: the README", aw[1]),
                         ("counted", aw[2]), ("Lemmas and side claims: the README", aw[3]), ("counted", aw[4]),
                         ("Texts: the README", aw[5]), ("counted", aw[6]), ("All three, counted", aw[7])],
                 arows, size=S)
    bx = X0 + sum(aw) + G
    bw = [150, 0, 0, 0, 0]
    for i in range(1, 5):
        bw[i] = (X1 - bx - bw[0]) // 4
    brows = []

    def where(ks, n=3):
        ks = list(ks)
        return (" · ".join(src(k, 44, f"{ROOT}/") for k in ks[:n]) + (f" … and {len(ks) - n} more" if len(ks) > n
                                                                    else "")) if ks else ""

    for fo in LINES:
        v = by[fo]
        a = [k for k in v[0] if aside(k)]
        b = [k for k in v[1] if not aside(k)]
        t = [k for k in v[2] if k not in reached]
        o = [k for k in v[0] + v[1] if "Text" in k.split("/")[3:-1] or k.endswith("/Text")]
        brows.append({"cells": [f"`{fo}`",
                                (f"{fl(pair(a))}: " + where(a)) if a else "none",
                                (f"{fl(pair(b))}: " + where(b)) if b else "none",
                                (f"{fl(pair(t))} of the {len(v[2])}: " + where(t)) if t else f"none of the {len(v[2])}",
                                (f"{fl(pair(o))}: " + where(o)) if o else "none"], "accent": ACCENT[fo]})
    o_all = (cn["under a folder Text/ and not a text"][0] + cn["named Text.lean and not a text"][0],
             cn["under a folder Text/ and not a text"][1] + cn["named Text.lean and not a text"][1])
    brows.append(["**all**", fl(cn["main line under Lemmas/ or Side/"]),
                  fl(cn["not reached, outside Lemmas/ and Side/"]), fl(cn["texts no main file reaches"]), fl(o_all)])
    h2 = c.table(bx, y, [("Folder", bw[0]), ("In the main line, under `Lemmas/` or `Side/`", bw[1]),
                         ("With the lemmas and side claims, under neither", bw[2]),
                         ("Texts that no main file reaches by imports", bw[3]),
                         ("Under a folder `Text/`, or a file `Text.lean`, and not counted a text", bw[4])],
                 brows, size=S)
    yl = y + h1 + 40
    # the named programs, and the other counts of the paragraph, under the left table
    pw = [420, 1050, sum(aw) - 1470]
    prows = []
    for row in r["lines"]:
        key = ", ".join(codes(row["folder"])) or row["folder"]
        if key not in PROGRAMS:
            continue
        ks = listed[key]
        prows.append({"cells": [rich(row["folder"]), rich(row["named"]),
                                (f"{len(ks)} of the {len(named_files)} files directly in `{NAMED_DIR}/`: those no "
                                 "other row names" if key == "P01" else
                                 f"{len(ks)} name{'s' if len(ks) != 1 else ''}, each a file of `{NAMED_DIR}/`") + f"; {own(ks):,} lines"],
                      "accent": ACCENT.get(key, "grey")})
    below = sorted({k.split("/")[3] for k in p.files if k.startswith(NAMED_DIR + "/") and len(k.split("/")) > 4})
    n_below = sum(1 for k in p.files if k.startswith(NAMED_DIR + "/") and len(k.split("/")) > 4)
    yl += c.table(X0, yl, [("Folder, as the README writes it", pw[0]),
                         ("Named programs: the README's column, whole", pw[1]),
                           (f"Files of `{NAMED_DIR}/`", pw[2])], prows, size=S)
    ow = [520, 110, 0]
    ow[2] = X1 - bx - sum(ow)
    orows = [
        [f"“The {said_other[0]:,} theorems of `QL/` that are marked `PAPER` are not counted.”", f"{said_other[0]:,}",
         f"{cn['lines of proof/QL with `-- PAPER`']:,} lines of the files of `proof/QL/` have `-- PAPER`, the "
         "pattern of the README's `grep`; a line is counted, not a theorem"],
        [f"“the files of `PaperDefs/` ({said_other[1]:,} lines, …”", f"{said_other[1]:,}",
         fl(cn["PaperDefs/"]) + " under `PaperDefs/`; the root file `PaperDefs.lean` is not one of them"],
        [f"“… {said_other[2]:,} of them in `Common`)”", f"{said_other[2]:,}",
         fl(cn["PaperDefs/Common/"]) + " under `PaperDefs/Common/`"],
        [f"“and `PaperDetails/` ({said_other[3]:,} lines)”", f"{said_other[3]:,}",
         fl(cn["PaperDetails/"]) + " under `PaperDetails/`; the root file `PaperDetails.lean` is not one of them"],
        ["“It imports Mathlib (with Batteries), `CryptoDefs`, `PaperDefs` and `PaperDetails` only”", "",
         f"the {n_files} files have {sum(IMPORTS.values()) + sum(OUTSIDE.values()):,} `import` lines: "
         + ", ".join(f"{v:,} of `{k}`" for k, v in sorted(IMPORTS.items(), key=lambda kv: (-kv[1], kv[0])))
         + " and " + ", ".join(f"{v} of `{k}`" for k, v in sorted(OUTSIDE.items(), key=lambda kv: (-kv[1], kv[0])))
         + ", and of nothing else"],
    ]
    h4 = c.table(bx, y + h2 + 40, [("The README says", ow[0]), ("Its number", ow[1]), ("Counted", ow[2])], orows,
                 size=S)
    y = max(yl, y + h2 + 40 + h4) + 80

    # ---------------------------------------------------------------------------------- band 3: the main files
    n_props = sum(v[3] for v in FILES.values())
    beyond = collections.Counter(k.split("/")[0] for k in reached if not k.startswith(ROOT + "/"))
    y = band(c, X0, y, f"3 · The {n_main} files of the main theorems, as the README lists them",
             "A row is a file of the README's list, in its order. It has the lines after the licence header; the "
             "declarations, by keyword; how many of them are a definition `def … : Prop`, which is how this "
             "folder writes a statement; the `import` lines, by the library of the file named; how many files of "
             f"`{ROOT}/` it reaches through `import` lines, itself included; and the first paragraph of the "
             f"comment at its head, cut at a sentence end where it is long. Together the {n_main} reach "
             f"{sum(1 for k in reached if k.startswith(ROOT + '/'))} of the {n_files} files of `{ROOT}/`, and "
             + ", ".join(f"{v} of `{k}/`" for k, v in sorted(beyond.items(), key=lambda kv: (-kv[1], kv[0])))
             + f". **Each of the {n_files} heads of the folder begins with the word `TRUSTED`**, and the "
             f"{n_main} files declare {sum(v[2] for v in FILES.values())} of the folder's {n_decls:,} declarations, "
             f"{n_props} of them definitions `: Prop`. The folder has {len(theorems)} theorems, none in these "
             f"files and none with `sorry`. Where a statement of these files is proved the diagram does not say: "
             f"the README says “The proofs are in `QL/`”, and no theorem of `proof/QL/` has the name of one of "
             "these definitions.")
    same = {d.name for k, f in p.files.items() if k.startswith("proof/QL/") for d in f.decls
            if d.kind in ("theorem", "lemma")}
    if any(d.name in same for ks in main_files.values() for k in ks for d in p.files[k].decls) or any(
            d.file in {k for ks in main_files.values() for k in ks} for d in theorems):
        raise ValueError("F3: a theorem of proof/QL/ has the name of a declaration of a main file, or a main file "
                         "has a theorem; the header of band 3 says neither is so")
    mw = [330, 90, 130, 330, 110, 330, 130, 0]
    mw[7] = WW - sum(mw)
    mrows = []
    for fo, ks in main_files.items():
        nf, nl, nd, npr = FILES[fo]
        mrows.append({"group": f"`{fo}` · {nf} files · {nl:,} lines · {nd} declarations, {npr} of them definitions "
                               f"`: Prop` · together they reach {len(reach(ks) & set(mine))} files of `{ROOT}/`",
                      "accent": ACCENT[fo]})
        for k in ks:
            f = p.files[k]
            kd = collections.Counter(d.kind for d in f.decls)
            im = collections.Counter(p.files[i].library for i in f.imports)
            om = collections.Counter(m.split(".")[0] for m in f.outside)
            ps = paragraphs(f.head)
            mrows.append({"cells": [
                src(k, 40, f"{ROOT}/"), str(f.own_lines), str(len(f.decls)),
                ", ".join(f"{v} `{q}`" for q, v in sorted(kd.items(), key=lambda kv: (-kv[1], kv[0]))),
                str(sum(1 for d in f.decls if is_prop(d))),
                ", ".join(f"{v} `{q}`" for q, v in sorted((im + om).items(), key=lambda kv: (-kv[1], kv[0]))),
                str(len(reach([k]) & set(mine))),
                abridge(rich(ps[0]), 520) if ps else ""], "accent": ACCENT[fo]})
    y += c.table(X0, y, [(f"File, under `{ROOT}/`", mw[0]), ("Lines", mw[1]), ("Declarations", mw[2]),
                         ("By keyword", mw[3]), ("`def … : Prop`", mw[4]), ("`import` lines, by library", mw[5]),
                         ("Files it reaches", mw[6]), ("The comment at its head, first paragraph", mw[7])],
                 mrows, size=S) + 80

    # ---------------------------------------------------------------------------------- band 4: the forms
    nf_name, nf_where = next(iter(NOT_FOUND.items()))
    elsewhere = [d for k in mine for d in p.files[k].decls if d.name.rsplit(".", 1)[-1] == nf_name]
    nf_file = files_of(codes(nf_where)[0])[0]
    in_comment = sum(1 for ln in p.files[nf_file].raw if re.search(r"\b" + nf_name + r"\b", ln))
    in_code = sum(1 for ln in p.files[nf_file].code if re.search(r"\b" + nf_name + r"\b", ln))
    if len(NOT_FOUND) != 1 or in_code or not in_comment or not elsewhere:
        raise ValueError(f"F3: the header of band 4 says that `{nf_name}` stands in comments of {nf_file}.lean only "
                         f"and is declared elsewhere in {ROOT}/; the file has it on {in_code} lines of code and "
                         f"{in_comment} lines in all, and {len(elsewhere)} declarations have the name")
    bases = collections.Counter("the folder's root" if b.startswith("Paper") else f"`{ROOT}/Base/Tie/`"
                                if b.startswith(f"{ROOT}/Base/Tie/") else f"`{ROOT}/`"
                                for *_, taken_, _, _ in forms for b, _ in taken_)
    several = sum(1 for *_, found in forms for ds in found.values() if len(ds) > 1)
    y = band(c, X0, y, f"4 · The {FORMS[0]} rows of the README's table “The forms of the clause”: {FORMS[2]} of "
             f"{FORMS[1]} names found declared in the files given",
             "A row is a row of the README's table, whole and in its order: the names of the column “Form”, the "
             "column “File”, and what the README says the form says. Between them stand the files the reader "
             "takes for the column “File”, and how many of the row's names a declaration of those files has. "
             "**The reading of a path is this diagram's**: a path that begins `PaperDefs/` or `PaperDetails/` is "
             f"read from the folder's root, as the README says; any other is read under `{ROOT}/Base/Tie/`, which "
             f"the section's title names, and if nothing is there under `{ROOT}/`; a path is a file, or a folder "
             "with every file under it; `{a, b}` stands for each of the two, and a `*` at the end of a path or of a "
             "name for any ending. "
             + ", ".join(f"{v} paths are read under {k}" for k, v in sorted(bases.items(), key=lambda kv: -kv[1]))
             + ". A name is found if a declaration of the files has it as its name or as the end of its name after "
             f"a dot; {several} of the {FORMS[2]} found have more than one such declaration, and the link is to the "
             f"first. **One name is not found: `{nf_name}`**, which the README gives with {rich(nf_where)}: "
             f"{src(nf_file, 70)} has the word on {in_comment} lines, all of them comments, and "
             f"declarations of that name stand at "
             + " and ".join(linked(p.decl_url(d), code(f"{d.file.removeprefix(ROOT + '/')}.lean:{d.line}", 50))
                            for d in elsewhere)
             + ". A name that a file makes in a way the reader does not read, a field of a structure or a name a "
             "command generates, would not be found either.")
    tw = [520, 400, 520, 150, 0]
    tw[4] = WW - sum(tw)
    trows = []
    for form, where_, says, taken_, ks, found in forms:
        cell = ", ".join(linked(p.decl_url(ds[0]), f"`{n}`") if ds else f"`{n}`" for n, ds in found.items())
        files_cell = " · ".join(
            (src(b, 50, f"{ROOT}/") if hit == [b] else f"{code(b.removeprefix(ROOT + '/') + '/', 50)} "
             f"{len(hit)} files" + (f" and {code(b.removeprefix(ROOT + '/') + '.lean', 50)}" if b in hit else ""))
            for b, hit in taken_)
        miss = [n for n, ds in found.items() if not ds]
        trows.append({"cells": [cell, rich(where_), files_cell,
                                f"{len(found) - len(miss)} of {len(found)}"
                                + (f"; not `{'`, `'.join(miss)}`" if miss else ""), rich(says)],
                      "accent": "red" if miss else "grey"})
    th = c.table(X0, y, [("Form: the README's names, each linked to the declaration found", tw[0]),
                         ("File: the README's column", tw[1]),
                         (f"The files the reader takes, under `{ROOT}/` or the root", tw[2]), ("Found", tw[3]),
                         ("What it says: the README's column, whole", tw[4])], trows, size=S)
    y += th + 60
    body = [
        f"**The count.** The README's table of lines has {len(LINES)} rows with numbers and {3 * len(LINES) + 4} "
        f"numbers in them and in its row `all`; the reader's rule gives each. The rule is the README's two "
        f"sentences and three choices of this diagram: which folders hold texts, that a file of `Lemmas/` or "
        f"`Side/` a main file imports is of the main line ({fl(cn['main line under Lemmas/ or Side/'])}), and that a "
        f"file no main file imports is with the lemmas and side claims wherever it stands "
        f"({fl(cn['not reached, outside Lemmas/ and Side/'])} outside `Lemmas/` and `Side/`). Another rule could "
        "give the same numbers.",
        f"**Checked at build time:** the README's sections; every number of its table of lines and of the "
        f"paragraph above it against the files; that each file of its list of main files is a file, and what "
        f"those files declare and import; that each named program it lists is a file of `{NAMED_DIR}/` and none is "
        f"in two rows; the libraries the folder imports; that every head begins `TRUSTED`; the {FORMS[1]} names of "
        "the table of forms against the declarations of the files given, and the one that is not found.",
        "**Not checked:** that a statement of this folder says what a paper prints, that a text is the paper's "
        "algorithm line by line, that a program executes a text, or that a theorem of `proof/QL/` proves a "
        "statement of this folder: which theorem that is was not read. That a form of the clause says what the "
        "README's column says of it. What the README's sections “What time and memory mean” and “Keys of cited "
        "works” say. No Lean was built and Comparator does not compare these statements, as the lakefile says.",
        f"**Not drawn:** the {n_files - n_main} files of `{ROOT}/` that are not in the README's list, by name; the "
        f"`import` lines among the files; the files of `{NAMED_DIR}/`"
        + (f" and of its folders {' and '.join(f'`{b}/`' for b in below)} ({n_below} files)" if below else "")
        + "; the declarations of a file.",
    ]
    cw = (WW - G) / 2
    hh = max(c.card(0, 0, cw, "Read: this diagram", part, "red", size=S, draw=False) for part in (body[:2], body[2:]))
    c.card(X0, y, cw, "Read: this diagram", body[:2], "red", size=S, h=hh)
    c.card(X0 + cw + G, y, cw, "Read: what is not checked and not drawn", body[2:], "red", size=S, h=hh)
    return c
