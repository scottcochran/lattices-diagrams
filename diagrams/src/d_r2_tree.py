"""R2 — The tree: the twelve Lean libraries of the folder, what the lakefile says of each, which imports which, and
the folders of the proofs.

A card is a library of lakefile.toml: the comment above its table, quoted, the README's line on its folder, and
the files, lines and `import` lines counted here. The libraries are not drawn with arrows but as a table of counts
of `import` lines, which must be exactly IMPORTS, with the packages outside the folder, OUTSIDE. Where a comment of
the lakefile says what a library imports, the build compares it with the import lines and records what they name
beyond it, BEYOND. The folders of `proof/QL` are a second table, FOLDERS."""
import collections
import re

import lat
import lib
from cards import band, node
from lat import code, linked, rich
from lib import Canvas

ID, SLUG = "R2", "tree"

W = 3400
G = 64
S = 13.5
NCOLS = 4

# The `import` lines between libraries: importing library -> {imported library: how many lines}. Imports inside a
# library are not counted. The build fails if the files give other counts.
IMPORTS = {
    "CryptoDefs": {},
    "ConsistencyDefs": {"CryptoDefs": 3},
    "PaperDefs": {"CryptoDefs": 6},
    "PaperDetails": {"CryptoDefs": 12, "PaperDefs": 106},
    "Challenge": {"ConsistencyDefs": 5, "CryptoDefs": 1, "PaperDefs": 2, "PaperDetails": 2},
    "Solution": {"CryptoConsistency": 1, "QL": 59},
    "CryptoMeta": {},
    "Crypto": {"CryptoDefs": 26, "CryptoMeta": 13},
    "CryptoConsistency": {"ConsistencyDefs": 32, "Crypto": 144, "CryptoDefs": 2},
    "QLStatement": {"CryptoDefs": 4, "PaperDefs": 56, "PaperDetails": 151},
    "QLMeta": {"CryptoMeta": 2},
    "QL": {"ConsistencyDefs": 4, "Crypto": 357, "CryptoConsistency": 5, "CryptoDefs": 2, "PaperDefs": 101,
           "PaperDetails": 252, "QLMeta": 35, "QLStatement": 1368},
}
# The `import` lines that name a module outside the folder, by the first component of its name.
OUTSIDE = {
    "CryptoDefs": {"Batteries": 1, "Mathlib": 9},
    "ConsistencyDefs": {"Mathlib": 4},
    "PaperDefs": {"Batteries": 1, "Mathlib": 95},
    "PaperDetails": {"Batteries": 4, "Mathlib": 182},
    "Challenge": {"Mathlib": 1},
    "Solution": {},
    "CryptoMeta": {"Lean": 5},
    "Crypto": {"Batteries": 13, "Lean": 11, "Mathlib": 73},
    "CryptoConsistency": {"Batteries": 7, "Mathlib": 24},
    "QLStatement": {"Batteries": 2, "Mathlib": 173},
    "QLMeta": {"Lean": 15},
    "QL": {"Batteries": 80, "Init": 4, "Lean": 41, "Mathlib": 1141, "Qq": 2},
}
# Where a comment of lakefile.toml says what a library imports ("It imports A and B.", "… that import A alone"):
# what the import lines of the library name beyond that. A library with no such comment is not listed.
BEYOND = {"CryptoDefs": [], "PaperDefs": ["Batteries"], "PaperDetails": ["Batteries"], "CryptoMeta": [],
          "QLMeta": []}
# The folders of proof/QL: folder -> [files, lines of code]. The file at the top, proof/QL.lean, is not in it.
FOLDERS = {
    "Algebra": [33, 1379], "Algo": [87, 14688], "Analysis": [69, 4686], "Circuit": [15, 825],
    "Cited": [137, 39147], "Close": [62, 11182], "Comb": [29, 1179], "Complexity": [1, 97],
    "Consistency": [73, 10243], "Crypto": [5, 201], "Data": [86, 9435], "Extract": [11, 1747],
    "Gauss": [68, 6201], "Given": [21, 3951], "Host": [65, 13406], "Ket": [25, 1683], "Lattice": [172, 15478],
    "LinAlg": [129, 7647], "Machine": [83, 8385], "Minimal": [16, 2162], "Named": [108, 3674], "Num": [56, 4063],
    "NumberField": [33, 2489], "P01": [590, 152423], "P02": [164, 51712], "P03": [140, 44034],
    "P04": [57, 21195], "Papers": [84, 14767], "Poly": [52, 5443], "Prob": [103, 6601],
    "Quantum": [340, 79983], "Run": [103, 12187], "Tactic": [14, 933], "Text": [127, 11606], "Tree": [25, 1816],
    "Witness": [4, 180],
}
# The Lean files no library's glob names, the files no file imports, counted, and the longest chain of imports,
# counted in files.
UNOWNED = ["scripts/PrintAxioms"]
N_UNIMPORTED = 153
N_CHAIN = 105


def said_imports(note):
    """What a comment of the lakefile says a library imports: the names in “It imports A, B and C.” or
    “… that import A and B alone”; None when it says neither."""
    m = re.search(r"\bIt imports ([^.]+?)(?: alone)?\.", note) or re.search(r"\bthat import ([^.,]+?) alone", note)
    return re.split(r",\s*|\s+and\s+", m.group(1)) if m else None


def build():
    p = lat.load()
    libs = [x["name"] for x in p.libs]
    L = lambda q: p.files[q].library

    cnt = {a: collections.Counter() for a in libs}
    out = {a: collections.Counter() for a in libs}
    for q, f in p.files.items():
        if L(q) is None:
            continue
        for i in f.imports:
            if L(i) != L(q):
                cnt[L(q)][L(i)] += 1
        for m in f.outside:
            out[L(q)][m.split(".")[0]] += 1
    got = {a: dict(sorted(cnt[a].items())) for a in libs}
    got_out = {a: dict(sorted(out[a].items())) for a in libs}
    if got != IMPORTS or got_out != OUTSIDE:
        diff = sorted(a for a in libs if got[a] != IMPORTS.get(a) or got_out[a] != OUTSIDE.get(a))
        raise ValueError(f"R2: the import lines differ from IMPORTS or OUTSIDE for {diff}: "
                         + "; ".join(f"{a}: the files give {got[a]} and {got_out[a]}" for a in diff[:3]))
    beyond = {}
    for x in p.libs:
        said = said_imports(x["said"])
        if said is not None:
            beyond[x["name"]] = sorted((set(got[x["name"]]) | set(got_out[x["name"]])) - set(said))
    if beyond != BEYOND:
        raise ValueError(f"R2: set beside lakefile.toml's comments, the import lines name {beyond} beyond what a "
                         f"comment says; the diagram says {BEYOND}")
    unowned = p.unowned
    unimported = sorted(q for q in p.files if not p.importers[q])
    chain = 1 + max(p.depth(q) for q in p.files)
    if unowned != UNOWNED or len(unimported) != N_UNIMPORTED or chain != N_CHAIN:
        raise ValueError(f"R2: {unowned} are in no library, {len(unimported)} files are imported by no file and the "
                         f"longest chain of imports has {chain} files; the diagram says {UNOWNED}, {N_UNIMPORTED} "
                         f"and {N_CHAIN}")
    folders = collections.defaultdict(list)
    top = []
    for q in p.in_lib("QL"):
        parts = q.split("/")
        (folders[parts[2]] if len(parts) > 3 else top).append(q)
    got_f = {k: [len(v), p.code_lines(v)] for k, v in sorted(folders.items())}
    if got_f != FOLDERS or top != ["proof/QL"]:
        diff = sorted(k for k in set(got_f) | set(FOLDERS) if got_f.get(k) != FOLDERS.get(k))
        raise ValueError(f"R2: the folders of proof/QL differ from FOLDERS for {diff[:6]}, or its top holds {top}")
    users = {a: {} for a in libs}
    for a in libs:
        for b, n in got[a].items():
            users[b][a] = n
    layout = {}
    for path, what in p.layout:
        for k in lat.codes(path):
            layout[k] = (path, what)
    trusted = [x["name"] for x in p.libs if x["trust"] == "Trusted"]
    crossing = sorted((a, b) for a in trusted for b in got[a] if b not in trusted)
    n_files = len(p.files)

    c = Canvas(ID, "The tree: twelve Lean libraries, what the lakefile says of each, and which imports which",
               f"The folder `{lat.FOLDER}/` holds {n_files:,} Lean files with {p.lines(p.files):,} lines, "
               f"{p.code_lines(p.files):,} of them lines of code. Its `lakefile.toml` sorts all but "
               f"{len(unowned)} into {len(libs)} libraries and says of most whether a reader has to trust them: "
               f"{len(trusted)} hold definitions and statements, and the proofs are in the others. This diagram is "
               "the map: one card for each library, with the lakefile's comment on it and the README's line on its "
               "folder; a table of which library imports which; and the folders of the largest, `QL`. The counts "
               "are of files, of lines and of `import` lines, all read from the files. An `import` line is exact: "
               "Lean lets a file use only what it imports, directly or through other files. It says that a file "
               "may use another, not what it uses. **No Lean was built** for this diagram, and a card says what a "
               "library holds, not that it is proved.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `lakefile.toml` for the libraries and "
               "the comment above each, `README.md` for the table “How the files are laid out”, and the `import` "
               "lines and the code of every Lean file. The counts are the diagram's own, computed at build time.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    def counted(d):
        items = sorted(d.items(), key=lambda t: (-t[1], t[0]))
        return ", ".join(f"`{b}` {n:,}" for b, n in items)

    def folder_of(x):
        return x["name"] if x["src"] == "." else f"{x['src']}/{x['name']}"

    # ---------------------------------------------------------------------------------- band 1: the libraries
    y = band(c, X0, c.y, f"1 · The {len(libs)} libraries, in the lakefile's order",
             "Read left to right, then down. The line in italics is the comment above the library's table in "
             "`lakefile.toml`, whole; the first bullet quotes the README's table “How the files are laid out”. "
             "The pill gives the comment's first word where it is “Trusted” or “Untrusted”. The footer counts "
             "the `import` lines that leave the library, by the library or the package at the other end, and "
             "those that enter it.")
    y += c.legend(X0, y, [("box", lat.LIB_ACCENT[a], f"`{a}`") for a in libs if lat.LIB_ACCENT[a] != "grey"]
                  + [("box", "grey", "`CryptoMeta`, `Crypto`, `CryptoConsistency`, `QLMeta`")],
                  title="Legend") + 26
    cards = []
    for x in p.libs:
        a = x["name"]
        fs = p.in_lib(a)
        kinds = collections.Counter(d.kind for q in fs for d in p.files[q].decls)
        key = folder_of(x) + "/"
        if key not in layout:
            raise ValueError(f"R2: README.md's table “How the files are laid out” has no row for `{key}`")
        path, what = layout[key]
        n_compared = sum(1 for s in p.statements.values() if L(s["proof"].file) == a)
        bullets = [f"**README.md**, of {rich(path)}: “{rich(what)}”",
                   f"{len(fs):,} file{'s' if len(fs) != 1 else ''}, {p.lines(fs):,} lines, {p.code_lines(fs):,} "
                   f"of them lines of code · {sum(kinds.values()):,} declarations found by keyword, "
                   f"{kinds['theorem'] + kinds['lemma']:,} of them theorems"]
        if a == "Challenge":
            bullets.append(f"Its theorems are the {len(p.statements)} that the comparator configurations name; "
                           "diagram R1 draws them.")
        elif n_compared:
            bullets.append(f"{n_compared} of the {len(p.statements)} theorems of the compared names are declared "
                           "here.")
        foot = ["**Imports** " + (counted(got[a]) or "no other library of the folder")
                + (" · outside the folder: " + counted(got_out[a]) if got_out[a] else " · nothing outside the folder"),
                "**Imported by** " + (counted(users[a]) or "no other library of the folder"),
                f"{linked(lib.EXTERNAL[folder_of(x).replace('/', '.')], code(lat.FOLDER + '/' + folder_of(x), 60))}"
                + (" · compiled to native code (`precompileModules`)" if x["precompiled"] else "")]
        cards.append(dict(anchor=folder_of(x).replace("/", "."), name=a, accent=lat.LIB_ACCENT[a],
                          pill=(x["trust"] or "not marked") + f" · {len(fs):,} files", formula=[],
                          say=rich(x["said"]), bullets=bullets, foot=foot, title_mono=True))
    for r in range(0, len(cards), NCOLS):
        row = cards[r:r + NCOLS]
        hh = max(node(c, 0, 0, CW, draw=False, **kw) for kw in row)
        for i, kw in enumerate(row):
            node(c, colx(i), y, CW, h=hh, **kw)
        y += hh + 40

    # ---------------------------------------------------------------------------------- band 2: the matrix
    y += 30
    y = band(c, X0, y, "2 · Which library imports which",
             "A row is a library, a column a library or a package it imports; a cell counts the `import` lines of "
             "the row's files that name a file of the column. Imports inside a library are left out (·). The last "
             "columns are the packages outside the folder, by the first component of the module's name.")
    packages = sorted({k for d in got_out.values() for k in d})
    cw0, cwn, cwp = 200, 165, 100
    mcols = ([("imports →", cw0, {"mono": True})] + [(b, cwn) for b in libs] + [(k, cwp) for k in packages])
    mrows = []
    for a in libs:
        cells = [a] + ["·" if a == b else (f"{got[a][b]:,}" if b in got[a] else "") for b in libs]
        cells += [f"{got_out[a][k]:,}" if k in got_out[a] else "" for k in packages]
        mrows.append({"cells": cells, "accent": lat.LIB_ACCENT[a]})
    mh = c.table(X0, y, mcols, mrows, size=S)
    mw = cw0 + cwn * len(libs) + cwp * len(packages)
    kx = X0 + mw + 50
    body = []
    for x in p.libs:
        said = said_imports(x["said"])
        if said is None:
            continue
        a = x["name"]
        names_ = ", ".join(f"`{k}`" for k in said)
        body.append(f"**`{a}`.** The lakefile says it imports {names_}"
                    + (" alone" if "alone" in x["said"] else "") + ". Its import lines name "
                    + (counted({**got[a], **got_out[a]}) or "nothing")
                    + (": " + ", ".join(f"`{k}`" for k in BEYOND[a]) + " is beyond the comment." if BEYOND[a]
                       else ": the same."))
    body.append("**Trusted and not.** " + (
        "No library the lakefile marks Trusted imports one it does not mark so." if not crossing else
        "Marked Trusted and importing a library not so marked: " + ", ".join(f"`{a}` → `{b}`" for a, b in crossing)
        + "."))
    by_lib = collections.Counter(L(q) or "no library" for q in unimported)
    body.append(f"**Files no file imports:** {len(unimported)}, " + ", ".join(
        f"{n} in `{k}`" for k, n in sorted(by_lib.items(), key=lambda t: (-t[1], t[0])))
        + ". The lakefile builds a library by a glob over its folder, so a file is built whether or not another "
        "imports it; whether a compared theorem uses it, the import lines do not say.")
    body.append(f"**The longest chain of imports** has {chain} files. **In no library:** "
                + ", ".join(f"`{q}.lean`" for q in unowned) + ".")
    c.card(kx, y, X1 - kx, "The lakefile's comments, beside the import lines", body, "grey", size=S - 0.5,
           tint=False, h=mh)
    y += mh + 70

    # ---------------------------------------------------------------------------------- band 3: proof/QL
    path, what = layout["proof/QL/"]
    y = band(c, X0, y, f"3 · The {len(FOLDERS)} folders of `proof/QL`, the proofs",
             f"`README.md` says of {rich(path)}: “{rich(what)}” A row is a folder directly under `proof/QL`, in "
             "the order of its name. The import columns count the `import` lines of its files that name a file "
             "of another folder of `proof/QL`, and those of other folders' files that name one of its own.")
    F = lambda q: q.split("/")[2] if q.startswith("proof/QL/") and q.count("/") > 2 else None
    f_out, f_in = collections.Counter(), collections.Counter()
    for k, qs in folders.items():
        for q in qs:
            for i in p.files[q].imports:
                if F(i) and F(i) != k:
                    f_out[k] += 1
                    f_in[F(i)] += 1
    proved = collections.Counter(F(s["proof"].file) for s in p.statements.values())
    total_code = p.code_lines(p.in_lib("QL"))
    names_ = sorted(folders)
    half = (len(names_) + 1) // 2
    fw = [200, 110, 150, 150, 120, 170, 190, 190, 190]
    fcols = [("Folder", fw[0], {"mono": True}), ("Files", fw[1]), ("Lines", fw[2]), ("Lines of code", fw[3]),
             ("Share of `QL`'s code", fw[4]), ("Declarations", fw[5]), ("Compared theorems declared here", fw[6]),
             ("Import lines to other folders", fw[7]), ("Import lines from other folders", fw[8])]
    tx = X0
    for part in (names_[:half], names_[half:]):
        rows = []
        for k in part:
            qs = folders[k]
            rows.append([f"proof/QL/{k}", f"{len(qs):,}", f"{p.lines(qs):,}", f"{p.code_lines(qs):,}",
                         f"{100 * p.code_lines(qs) / total_code:.1f}%",
                         f"{sum(len(p.files[q].decls) for q in qs):,}", str(proved[k] or ""),
                         f"{f_out[k]:,}", f"{f_in[k]:,}"])
        if part is names_[half:]:
            qs = p.in_lib("QL")
            rows.append({"cells": ["proof/QL", f"{len(qs):,}", f"{p.lines(qs):,}", f"{total_code:,}", "100.0%",
                                   f"{sum(len(p.files[q].decls) for q in qs):,}",
                                   str(sum(proved[k] for k in folders)), "", ""], "accent": "grey"})
        c.table(tx, y, fcols, rows, size=S)
        tx += sum(fw) + 70
    return c
