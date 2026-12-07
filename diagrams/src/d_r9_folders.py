"""R9 — The proofs by folder: the 36 folders of proof/QL/, a card each in the order of their imports, and the table of
the `import` lines from folder to folder.

The library `QL` holds the proofs: 3,187 files in 36 folders under proof/QL/. This diagram draws a card for a
folder, with what the reader counts in it and the titles of the files other folders import most, and one table with
a row and a column for each folder: how many `import` lines the files of one have for files of the other. There are
no arrows: 388 pairs of folders have such lines. Everything is read at build time (lat.py); the records below are
what the files are expected to give."""
import collections
import functools

import lat
from cards import band, node
from lat import code, linked, rich
from lib import Canvas

ID, SLUG = "R9", "folders"

W = 3400
G = 64
S = 13.5
NC = 4
TOP = "proof/QL"

# folder -> (files, declarations, those that are `theorem` or `lemma`).
FOLDERS = {
    "Algebra": (33, 273, 244), "Algo": (87, 2232, 2005), "Analysis": (69, 834, 672), "Circuit": (15, 116, 78),
    "Cited": (137, 4770, 4018), "Close": (62, 1180, 873), "Comb": (29, 248, 228), "Complexity": (1, 7, 6),
    "Consistency": (73, 920, 771), "Crypto": (5, 32, 30), "Data": (86, 1853, 1764), "Extract": (11, 189, 22),
    "Gauss": (68, 813, 740), "Given": (21, 467, 341), "Host": (65, 1685, 1151), "Ket": (25, 328, 276), "Lattice":
    (172, 2194, 2053), "LinAlg": (129, 1558, 1477), "Machine": (83, 1196, 924), "Minimal": (16, 202, 175), "Named":
    (108, 1018, 537), "Num": (56, 784, 554), "NumberField": (33, 412, 391), "P01": (590, 18282, 15937), "P02": (164,
    6060, 5247), "P03": (140, 5223, 4376), "P04": (57, 2432, 2209), "Papers": (84, 1436, 1313), "Poly": (52, 860,
    433), "Prob": (103, 1133, 1066), "Quantum": (340, 9725, 7202), "Run": (103, 1476, 1221), "Tactic": (14, 127,
    28), "Text": (127, 1980, 1677), "Tree": (25, 444, 353), "Witness": (4, 10, 2),
}
# The level of a folder: 0 if its files import no file of another folder of proof/QL, else one more than the
# highest level among the folders they import; the folders of CYCLE count as one. The cards are drawn in the order
# of the levels, and the table of band 3 has its rows and columns in it.
PLACE = {
    "Tactic": 0, "Comb": 1, "Witness": 1, "Num": 2, "LinAlg": 3, "Tree": 3, "Algebra": 4, "Poly": 4, "Analysis": 5,
    "NumberField": 5, "Data": 6, "Prob": 6, "Circuit": 7, "Ket": 7, "Gauss": 8, "Lattice": 9, "Text": 9,
    "Machine": 10, "Run": 10, "Host": 11, "Close": 12, "Complexity": 13, "Crypto": 13, "Given": 13, "Algo": 14,
    "Quantum": 15, "Cited": 16, "Extract": 16, "Minimal": 17, "P01": 17, "P02": 17, "P04": 17, "P03": 18,
    "Consistency": 19, "Papers": 19, "Named": 20,
}
# The folders whose files import each other's, so that neither is below the other.
CYCLE = ["Minimal", "P01"]
# importing folder -> imported folder -> `import` lines; a folder under its own name: the lines among its files.
IMPORTS = {
    "Algebra": {"Algebra": 16, "LinAlg": 3, "Num": 1, "Tactic": 17},
    "Algo": {"Algebra": 2, "Algo": 134, "Analysis": 8, "Close": 10, "Comb": 12, "Data": 76, "Gauss": 16, "Given": 2,
            "Host": 3, "Lattice": 48, "LinAlg": 69, "Num": 26, "NumberField": 4, "Poly": 13, "Prob": 26, "Run": 39,
            "Text": 20, "Tree": 1},
    "Analysis": {"Algebra": 2, "Analysis": 67, "Comb": 1, "LinAlg": 28, "Num": 8, "Tactic": 24},
    "Circuit": {"Circuit": 22, "Comb": 14, "Data": 7, "Poly": 1, "Tree": 3},
    "Cited": {"Algebra": 20, "Algo": 123, "Analysis": 6, "Cited": 222, "Close": 18, "Comb": 16, "Crypto": 8, "Data":
            62, "Gauss": 15, "Given": 3, "Ket": 1, "Lattice": 81, "LinAlg": 45, "Machine": 2, "Num": 40,
            "NumberField": 11, "Poly": 27, "Prob": 65, "Quantum": 22, "Run": 54, "Tactic": 2, "Text": 51, "Tree":
            1},
    "Close": {"Analysis": 1, "Close": 97, "Data": 34, "Gauss": 1, "Host": 35, "LinAlg": 1, "Machine": 39, "Num": 4,
            "Poly": 5, "Prob": 7, "Run": 53, "Tactic": 1, "Text": 34, "Tree": 1},
    "Comb": {"Comb": 17, "Tactic": 24},
    "Complexity": {"Close": 2, "Data": 1, "Host": 1, "Run": 1},
    "Consistency": {"Algebra": 1, "Algo": 28, "Analysis": 10, "Circuit": 3, "Cited": 17, "Close": 68, "Comb": 4,
            "Complexity": 1, "Consistency": 21, "Crypto": 2, "Data": 13, "Gauss": 7, "Given": 28, "Host": 6, "Ket":
            1, "Lattice": 29, "LinAlg": 3, "Machine": 22, "Minimal": 1, "Num": 14, "NumberField": 3, "P01": 54,
            "P02": 13, "P03": 6, "P04": 7, "Poly": 2, "Prob": 32, "Quantum": 63, "Run": 28, "Tactic": 3, "Text": 31,
            "Tree": 1},
    "Crypto": {"Circuit": 2, "Close": 2, "Comb": 1, "Crypto": 1, "Data": 4, "Num": 1, "Prob": 2, "Run": 2, "Tactic":
            1, "Text": 2},
    "Data": {"Algebra": 8, "Comb": 16, "Data": 137, "LinAlg": 27, "Num": 27, "NumberField": 5, "Poly": 21, "Tree":
            11},
    "Extract": {"Extract": 13, "Poly": 3, "Quantum": 1, "Run": 3, "Witness": 2},
    "Gauss": {"Algebra": 1, "Analysis": 41, "Comb": 1, "Gauss": 113, "Ket": 1, "LinAlg": 22, "Num": 37, "Prob": 45,
            "Tactic": 3},
    "Given": {"Close": 23, "Data": 3, "Given": 23, "Host": 3, "Machine": 10, "Poly": 6, "Prob": 2, "Run": 13,
            "Tactic": 2, "Text": 2, "Tree": 4},
    "Host": {"Comb": 1, "Data": 8, "Gauss": 1, "Host": 95, "Machine": 57, "Num": 2, "Poly": 6, "Prob": 2, "Run": 22,
            "Tactic": 3, "Text": 7, "Tree": 4},
    "Ket": {"Algebra": 2, "Comb": 3, "Ket": 30, "LinAlg": 2, "Num": 3, "Prob": 5, "Tactic": 2},
    "Lattice": {"Algebra": 6, "Analysis": 27, "Comb": 14, "Gauss": 33, "Lattice": 324, "LinAlg": 107, "Num": 19,
            "NumberField": 41, "Prob": 19, "Tactic": 3},
    "LinAlg": {"Comb": 22, "LinAlg": 228, "Num": 9, "Tactic": 26},
    "Machine": {"Comb": 6, "Data": 2, "Machine": 127, "Num": 3, "Poly": 2, "Prob": 3, "Tactic": 8, "Text": 9},
    "Minimal": {"Algebra": 2, "Algo": 2, "Comb": 1, "Data": 3, "Host": 1, "Machine": 6, "Minimal": 22, "P01": 25},
    "Named": {"Algebra": 2, "Algo": 27, "Analysis": 6, "Circuit": 2, "Cited": 35, "Close": 27, "Comb": 1,
            "Complexity": 1, "Crypto": 2, "Data": 28, "Extract": 31, "Gauss": 4, "Given": 8, "Host": 9, "Ket": 1,
            "Lattice": 14, "LinAlg": 1, "Machine": 6, "Minimal": 12, "Named": 206, "Num": 2, "NumberField": 1,
            "P01": 122, "P02": 35, "P03": 37, "P04": 6, "Papers": 96, "Poly": 7, "Prob": 6, "Quantum": 94, "Run":
            25, "Text": 23, "Tree": 2, "Witness": 1},
    "Num": {"Comb": 9, "Num": 73, "Tactic": 26},
    "NumberField": {"Algebra": 11, "Comb": 3, "LinAlg": 6, "Num": 9, "NumberField": 40, "Tactic": 4},
    "P01": {"Algebra": 35, "Algo": 104, "Analysis": 32, "Cited": 22, "Close": 86, "Comb": 34, "Complexity": 1,
            "Data": 198, "Gauss": 39, "Given": 15, "Host": 15, "Ket": 8, "Lattice": 254, "LinAlg": 319, "Machine":
            40, "Minimal": 1, "Num": 188, "NumberField": 88, "P01": 2015, "Poly": 96, "Prob": 23, "Quantum": 278,
            "Run": 82, "Tactic": 8, "Text": 104, "Tree": 4, "Witness": 4},
    "P02": {"Algebra": 9, "Algo": 83, "Analysis": 31, "Cited": 17, "Close": 37, "Comb": 23, "Crypto": 3, "Data": 19,
            "Gauss": 36, "Given": 4, "Host": 3, "Ket": 7, "Lattice": 162, "LinAlg": 26, "Machine": 1, "Num": 134,
            "NumberField": 4, "P02": 422, "Poly": 9, "Prob": 101, "Quantum": 63, "Run": 38, "Tactic": 1, "Text": 50,
            "Tree": 2, "Witness": 2},
    "P03": {"Algebra": 2, "Algo": 58, "Analysis": 19, "Cited": 4, "Close": 38, "Comb": 6, "Crypto": 3, "Data": 21,
            "Gauss": 15, "Given": 10, "Host": 2, "Ket": 1, "Lattice": 91, "LinAlg": 28, "Num": 104, "P02": 72,
            "P03": 324, "Poly": 5, "Prob": 67, "Quantum": 98, "Run": 46, "Text": 41, "Tree": 1, "Witness": 1},
    "P04": {"Algebra": 1, "Algo": 21, "Analysis": 42, "Cited": 7, "Close": 12, "Comb": 7, "Crypto": 1, "Data": 8,
            "Gauss": 26, "Given": 2, "Lattice": 56, "LinAlg": 39, "Num": 31, "P04": 179, "Poly": 4, "Prob": 47,
            "Run": 20, "Tactic": 1, "Text": 26},
    "Papers": {"Algo": 6, "Analysis": 2, "Close": 21, "Comb": 1, "Data": 1, "Given": 4, "Host": 7, "Ket": 2,
            "Lattice": 14, "LinAlg": 14, "Machine": 6, "Minimal": 10, "Num": 5, "NumberField": 2, "P01": 175, "P02":
            25, "P03": 35, "P04": 5, "Papers": 132, "Poly": 1, "Prob": 5, "Quantum": 23, "Run": 1, "Tactic": 1,
            "Text": 6, "Tree": 1},
    "Poly": {"Num": 2, "Poly": 58, "Tactic": 1, "Tree": 6, "Witness": 3},
    "Prob": {"Algebra": 2, "Analysis": 9, "Comb": 7, "LinAlg": 1, "Num": 12, "Prob": 169, "Tactic": 13},
    "Quantum": {"Algebra": 3, "Algo": 3, "Analysis": 3, "Circuit": 2, "Close": 51, "Comb": 72, "Data": 57, "Gauss":
            10, "Given": 5, "Host": 39, "Ket": 35, "Lattice": 1, "LinAlg": 12, "Machine": 36, "Num": 42, "Poly": 32,
            "Prob": 9, "Quantum": 842, "Run": 39, "Tactic": 6, "Text": 24, "Tree": 1},
    "Run": {"Circuit": 1, "Comb": 9, "Data": 34, "LinAlg": 1, "Num": 1, "Poly": 12, "Prob": 10, "Run": 230, "Text":
            72, "Tree": 2},
    "Tactic": {"Tactic": 20},
    "Text": {"Comb": 17, "Gauss": 1, "Num": 8, "Prob": 35, "Tactic": 7, "Text": 204, "Tree": 2},
    "Tree": {"Comb": 5, "Num": 5, "Tactic": 1, "Tree": 32},
    "Witness": {"Tactic": 2, "Witness": 2},
}
# folder -> a library of the folder lattices/ outside proof/QL (by its folder), or a package -> `import` lines.
OUTSIDE = {
    "Algebra": {"Lean": 1, "Mathlib": 47, "proof/QLStatement": 7},
    "Algo": {"Batteries": 1, "Mathlib": 20, "PaperDefs": 2, "PaperDetails": 12, "proof/Crypto": 2,
            "proof/QLStatement": 36},
    "Analysis": {"Lean": 3, "Mathlib": 107, "PaperDefs": 2, "PaperDetails": 5, "Qq": 1, "proof/Crypto": 2,
            "proof/QLMeta": 2, "proof/QLStatement": 9},
    "Circuit": {"Lean": 1, "Mathlib": 1, "PaperDefs": 1, "PaperDetails": 4},
    "Cited": {"Batteries": 2, "Mathlib": 62, "PaperDefs": 4, "PaperDetails": 2, "proof/Crypto": 2,
            "proof/QLStatement": 48},
    "Close": {"Batteries": 1, "Mathlib": 2, "PaperDetails": 3, "proof/Crypto": 11, "proof/QLStatement": 28},
    "Comb": {"Batteries": 2, "Mathlib": 45, "PaperDetails": 3, "proof/Crypto": 2, "proof/QLStatement": 4},
    "Complexity": {"proof/QLStatement": 1},
    "Consistency": {"Batteries": 5, "ConsistencyDefs": 4, "Lean": 4, "Mathlib": 43, "PaperDefs": 7, "PaperDetails":
            8, "proof/Crypto": 20, "proof/CryptoConsistency": 5, "proof/QLStatement": 171},
    "Crypto": {"Mathlib": 4, "PaperDetails": 2, "proof/QLStatement": 2},
    "Data": {"Batteries": 2, "Mathlib": 25, "PaperDetails": 4, "proof/Crypto": 4, "proof/QLStatement": 13},
    "Extract": {"Lean": 1, "PaperDefs": 1, "PaperDetails": 5, "proof/QLMeta": 2},
    "Gauss": {"Mathlib": 74, "PaperDefs": 1, "PaperDetails": 7, "proof/QLStatement": 15},
    "Given": {"Batteries": 1, "Mathlib": 4, "proof/Crypto": 10, "proof/QLStatement": 7},
    "Host": {"Batteries": 7, "CryptoDefs": 1, "Init": 1, "Mathlib": 6, "PaperDefs": 1, "PaperDetails": 1,
            "proof/Crypto": 66, "proof/QLStatement": 9},
    "Ket": {"Mathlib": 4, "PaperDetails": 3, "proof/Crypto": 4, "proof/QLStatement": 3},
    "Lattice": {"Mathlib": 31, "PaperDefs": 6, "PaperDetails": 5, "proof/QLStatement": 39},
    "LinAlg": {"Mathlib": 102, "PaperDefs": 4, "PaperDetails": 18, "proof/QLStatement": 27},
    "Machine": {"Mathlib": 2, "PaperDefs": 4, "PaperDetails": 3, "proof/Crypto": 108, "proof/QLMeta": 1,
            "proof/QLStatement": 21},
    "Minimal": {"Mathlib": 2, "PaperDefs": 3, "PaperDetails": 1, "proof/Crypto": 9, "proof/QLStatement": 7},
    "Named": {"Mathlib": 8, "PaperDefs": 1, "PaperDetails": 1, "proof/Crypto": 2, "proof/QLStatement": 31},
    "Num": {"Batteries": 2, "CryptoDefs": 1, "Mathlib": 91, "PaperDefs": 1, "PaperDetails": 4, "proof/Crypto": 3,
            "proof/QLMeta": 3, "proof/QLStatement": 6},
    "NumberField": {"Mathlib": 29, "proof/QLStatement": 15},
    "P01": {"Batteries": 12, "Lean": 1, "Mathlib": 132, "PaperDefs": 10, "PaperDetails": 13, "proof/Crypto": 7,
            "proof/QLStatement": 382},
    "P02": {"Batteries": 3, "Mathlib": 23, "PaperDefs": 2, "PaperDetails": 10, "proof/Crypto": 1,
            "proof/QLStatement": 83},
    "P03": {"Batteries": 2, "Mathlib": 27, "PaperDefs": 1, "PaperDetails": 4, "proof/Crypto": 1,
            "proof/QLStatement": 81},
    "P04": {"Mathlib": 16, "PaperDetails": 2, "proof/Crypto": 2, "proof/QLStatement": 23},
    "Papers": {"Batteries": 1, "Init": 2, "Mathlib": 15, "PaperDefs": 27, "PaperDetails": 86, "proof/Crypto": 2,
            "proof/QLStatement": 154},
    "Poly": {"Lean": 8, "Mathlib": 23, "PaperDefs": 4, "PaperDetails": 4, "proof/QLMeta": 6},
    "Prob": {"Lean": 3, "Mathlib": 88, "PaperDefs": 6, "PaperDetails": 22, "proof/Crypto": 1, "proof/QLStatement":
            8},
    "Quantum": {"Batteries": 39, "Mathlib": 53, "PaperDefs": 8, "PaperDetails": 14, "proof/Crypto": 95,
            "proof/QLStatement": 105},
    "Run": {"Init": 1, "PaperDefs": 1, "PaperDetails": 2, "proof/QLStatement": 8},
    "Tactic": {"Lean": 5, "Mathlib": 22, "Qq": 1, "proof/Crypto": 2, "proof/QLMeta": 14},
    "Text": {"Lean": 8, "Mathlib": 20, "PaperDefs": 1, "PaperDetails": 4, "proof/QLMeta": 6, "proof/QLStatement":
            22},
    "Tree": {"Mathlib": 12, "PaperDefs": 3, "proof/Crypto": 1, "proof/QLStatement": 3},
    "Witness": {"Lean": 6, "Mathlib": 1, "proof/QLMeta": 1},
}
# The folders that hold the theorems of the same names as the 322 compared statements of the papers.
WHERE = {"Named": 21, "Papers": 301}
# The README's row on proof/QL/, in "How the files are laid out": it must still say this.
SAID = ("the proofs: mathematics (`Tactic/` to `Lattice/`), computation (`Tree/` to `Quantum/`), `Algo/`, `Crypto/`, "
        "`Cited/`, one folder for each paper; `Papers/` has nearly all compared theorems, `Named/` the theorems on "
        "named programs")
PACKAGES = ["Mathlib", "Batteries", "Lean", "Qq", "Init"]          # the packages a file of proof/QL imports


def build():
    p = lat.load()
    mine = sorted(k for k in p.files if k.startswith(TOP + "/"))

    def fol(k):
        return k.split("/")[2]

    by = collections.defaultdict(list)
    for k in mine:
        if len(k.split("/")) < 4:
            raise ValueError(f"R9: {k}.lean is a file of {TOP}/ in no folder; the diagram draws folders alone")
        by[fol(k)].append(k)
    folders = {f: (len(v), sum(len(p.files[k].decls) for k in v),
                   sum(1 for k in v for d in p.files[k].decls if d.kind in ("theorem", "lemma")))
               for f, v in sorted(by.items())}
    if folders != FOLDERS:
        raise ValueError(f"R9: the folders of {TOP}/ have (files, declarations, theorems) "
                         f"{sorted(set(folders.items()) ^ set(FOLDERS.items()))} otherwise than FOLDERS")
    root = p.files[TOP]
    if root.imports or root.decls:
        raise ValueError(f"R9: {TOP}.lean imports {root.imports} or declares; band 1 says that it does neither")
    imports = {f: collections.Counter() for f in by}
    outside = {f: collections.Counter() for f in by}
    into = collections.Counter()                 # a file -> the files of other folders with an `import` line for it
    for k, f in p.files.items():
        for a in f.imports:
            if a.startswith(TOP + "/") and (not k.startswith(TOP + "/") or fol(k) != fol(a)):
                into[a] += 1
        if not k.startswith(TOP + "/"):
            continue
        for a in f.imports:
            if a.startswith(TOP + "/"):
                imports[fol(k)][fol(a)] += 1
            else:
                outside[fol(k)]["/".join(a.split("/")[:2]) if a.startswith("proof/") else a.split("/")[0]] += 1
        for m in f.outside:
            outside[fol(k)][m.split(".")[0]] += 1
    imports = {f: dict(sorted(v.items())) for f, v in imports.items()}
    outside = {f: dict(sorted(v.items())) for f, v in outside.items()}
    if imports != IMPORTS:
        bad = sorted(f for f in set(imports) | set(IMPORTS) if imports.get(f) != IMPORTS.get(f))
        raise ValueError(f"R9: the import lines between the folders differ from IMPORTS for {bad}: "
                         + "; ".join(f"{f}: {imports.get(f)}" for f in bad[:3]))
    if outside != OUTSIDE:
        bad = sorted(f for f in set(outside) | set(OUTSIDE) if outside.get(f) != OUTSIDE.get(f))
        raise ValueError(f"R9: the import lines out of {TOP}/ differ from OUTSIDE for {bad}: "
                         + "; ".join(f"{f}: {outside.get(f)}" for f in bad[:3]))
    if any(q not in PACKAGES and "/" not in q and q not in {x["name"] for x in p.libs}
           for v in OUTSIDE.values() for q in v):
        raise ValueError("R9: a file imports a module of a package that PACKAGES does not have")
    below = {f: {a for a in v if a != f} for f, v in IMPORTS.items()}

    def reach(f):
        seen, todo = set(), [f]
        while todo:
            for a in below[todo.pop()]:
                if a not in seen:
                    seen.add(a)
                    todo.append(a)
        return seen

    cycle = sorted(f for f in below if f in reach(f))
    if cycle != CYCLE:
        raise ValueError(f"R9: the folders that import each other, directly or through others, are {cycle}; the "
                         f"diagram says {CYCLE}")
    one = {f: (CYCLE[0] if f in CYCLE else f) for f in below}

    @functools.lru_cache(maxsize=None)
    def level(g):
        under = {one[a] for f in below if one[f] == g for a in below[f]} - {g}
        return 1 + max(level(a) for a in under) if under else 0

    levels = {f: level(one[f]) for f in below}
    if levels != dict(sorted(PLACE.items())):
        raise ValueError(f"R9: the levels of the folders are {levels}; PLACE says {PLACE}")
    order = sorted(PLACE, key=lambda f: (PLACE[f], f))
    proved = collections.Counter()
    n_compared = 0
    for info in p.papers:
        for tier in ("main", "further"):
            for s in p.compared(info["n"], tier):
                n_compared += 1
                if not s["proof"].file.startswith(TOP + "/"):
                    raise ValueError(f"R9: the theorem {s['proof'].name} is in {s['proof'].file}, not in {TOP}/")
                proved[fol(s["proof"].file)] += 1
    if dict(sorted(proved.items())) != WHERE:
        raise ValueError(f"R9: the theorems of the compared statements are in {dict(proved)}; the diagram says "
                         f"{WHERE}")
    lay = {cell: text for cell, text in p.layout}
    if " ".join(lay.get(f"`{TOP}/`", "").split()) != SAID:
        raise ValueError(f"R9: README.md, “How the files are laid out”, says of `{TOP}/`: "
                         f"{lay.get(f'`{TOP}/`')!r}; the diagram rests on {SAID!r}")
    told = [t.rstrip("/") for t in lat.codes(SAID)]
    if any(t not in PLACE for t in told):
        raise ValueError(f"R9: the README names {told}; not every one is a folder of {TOP}/")
    lib = next(x for x in p.libs if x["name"] == "QL")
    n_files, n_decls, n_thm = (sum(v[i] for v in FOLDERS.values()) for i in range(3))
    pairs = sum(1 for f, v in IMPORTS.items() for a in v if a != f)
    lines_between = sum(n for f, v in IMPORTS.items() for a, n in v.items() if a != f)
    lines_within = sum(v.get(f, 0) for f, v in IMPORTS.items())
    upward = [(f, a) for f in order for a in IMPORTS[f] if a != f and PLACE[a] >= PLACE[f]]
    if sorted(upward) != sorted((a, b) for a in CYCLE for b in CYCLE if a != b):
        raise ValueError(f"R9: the folders {upward} import a folder that is not below them; the header of band 3 "
                         "says that only the two of CYCLE do")
    papers = {f"P{x['n']:02d}": x["n"] for x in p.papers}
    if any(f not in PLACE for f in papers):
        raise ValueError(f"R9: {TOP}/ no longer has a folder for each paper, {sorted(papers)}")

    def accent(f):
        return lat.PAPER_ACCENT[papers[f]] if f in papers else "amber" if f in WHERE else "teal" if f in told \
            else "grey"

    c = Canvas(ID, f"The proofs by folder: the {len(FOLDERS)} folders of `{TOP}/`, in the order of their imports, "
               "and the `import` lines from folder to folder",
               f"The library `QL` of the folder `{lat.FOLDER}/` holds the proofs: {n_files:,} files under "
               f"`{TOP}/`, in {len(FOLDERS)} folders, with {n_decls:,} declarations, {n_thm:,} of them theorems. "
               f"The lakefile's comment on it is “{rich(lib['said'])}” The theorems of the same names as the "
               f"{n_compared} compared statements of the four papers are in two of the folders, "
               + " and ".join(f"`{f}/` ({n})" for f, n in sorted(WHERE.items(), key=lambda t: -t[1]))
               + f". This diagram has a card for a folder and one table of the `import` lines between folders: "
               f"{pairs} pairs of folders have such lines, {lines_between:,} lines in all, too many for arrows. "
               "**No Lean was built** for this diagram: a count of theorems is a count of the keyword in the text, "
               "and says nothing of whether Lean accepts them. A file's title is the file's own account of what it "
               "holds.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: the files of `{TOP}/` for the counts, "
               "the `import` lines and the titles; the Challenge files and the configurations for the compared "
               "statements; `README.md` and `lakefile.toml` for band 1. The order, the levels and the colours are "
               "the diagram's own.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    def doc(name):
        return linked(p.doc_url(name), f"`{lat.FOLDER}/{name}`")

    def src(k, text=None):
        return linked(p.file_url(k), code(text or k + ".lean", 70))

    # ---------------------------------------------------------------------------------- band 1: what is said
    row = next((x for x in p.formalized if TOP + "/" in lat.codes(x["where"])), None)
    if row is None:
        raise ValueError(f"R9: README.md, “What is formalized”, no longer has a row on `{TOP}/`")
    y = band(c, X0, c.y, "1 · What the folder says of its proofs",
             f"The README's two rows on `{TOP}/`, the lakefile's comment and the comment of the library's root "
             "file, each whole. The README names "
             f"{len(told)} of the {len(FOLDERS)} folders and writes “one folder for each paper”, which this "
             f"diagram takes for {', '.join(f'`{f}/`' for f in sorted(papers))}; no document of the folder "
             f"describes the other {len(FOLDERS) - len(told) - len(papers)}, and this diagram does not sort them "
             "into the README's groups.")
    qw = (WW - G) / 2
    quoted = [
        dict(name="The README", accent="grey", pill="quoted", formula=[],
             bullets=[f"**How the files are laid out:** `{TOP}/`: {rich(lay[f'`{TOP}/`'])}",
                      f"**What is formalized:** {rich(row['what'])}. **Where:** {rich(row['where'])}. **Checked "
                      f"by:** {rich(row['by'])}."],
             foot=[f"{doc('README.md')}, the tables “How the files are laid out” and “What is formalized”"]),
        dict(name="The lakefile and the root file", accent="grey", pill="quoted", formula=[],
             bullets=[f"**The lakefile**, above the library `QL`: {rich(lib['said'])}",
                      f"{src(TOP)}, the root file, whole but for its licence: {rich(' '.join(root.head.split()))}"],
             foot=[f"{doc('lakefile.toml')}; {src(TOP)}. The root file has no `import` line and no declaration."]),
    ]
    hh = max(node(c, 0, 0, qw, draw=False, **kw) for kw in quoted)
    for i, kw in enumerate(quoted):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the folders
    y = band(c, X0, y, f"2 · The {len(FOLDERS)} folders, lowest first",
             "A card is a folder. Its **level** is the diagram's: 0 for a folder whose files import no file of "
             f"another folder of `{TOP}/`, else one more than the highest level among the folders they import; the "
             f"cards are in the order of the levels, then of the names. `{CYCLE[0]}/` and `{CYCLE[1]}/` have files "
             "that import each other's and share a level. A card has what the reader counts in the folder; the "
             "folders its files import, each with the number of `import` lines, most first; what they import from "
             f"outside `{TOP}/`; and, in quotation marks, the titles of the three files that the most files of "
             "other folders import. An import says that a file may use another, not what it uses.")
    y += c.legend(X0, y, [("box", "teal", "a folder the README names"),
                          ("box", "amber", "a folder with theorems of the compared statements"),
                          ("box", lat.PAPER_ACCENT[1], "a paper's folder, in the paper's colour"),
                          ("box", "grey", "a folder the README does not name")], title="Legend") + 26 + 14
    CW = (WW - (NC - 1) * G) / NC

    def outs(f):
        libs_ = [(q, n) for q, n in OUTSIDE[f].items() if q not in PACKAGES]
        pk = [(q, n) for q, n in OUTSIDE[f].items() if q in PACKAGES]
        a = ", ".join(f"`{q}/` {n}" for q, n in sorted(libs_, key=lambda t: (-t[1], t[0])))
        b = ", ".join(f"{q} {n}" for q, n in sorted(pk, key=lambda t: (-t[1], t[0])))
        return "; ".join(x for x in [a, f"modules of {b}" if b else ""] if x)

    cards_ = []
    for f in order:
        nf, nd, nt = FOLDERS[f]
        ins = sorted(((a, n) for a, n in IMPORTS[f].items() if a != f), key=lambda t: (-t[1], t[0]))
        by_ = sorted(((g, v[f]) for g, v in IMPORTS.items() if g != f and f in v), key=lambda t: (-t[1], t[0]))
        subs = sorted({k.split("/")[3] for k in by[f] if len(k.split("/")) > 4})
        top3 = sorted((k for k in by[f] if into[k]), key=lambda k: (-into[k], k))[:3]
        bullets = [
            f"**{nf} file{'s' if nf > 1 else ''}**"
            + (f" in {len(subs)} folder{'s' if len(subs) > 1 else ''}"
               + (" and at its top" if any(len(k.split("/")) == 4 for k in by[f]) else "") if subs else "")
            + f", {p.code_lines(by[f]):,} lines of code, **{nd:,} declarations**, {nt:,} of them theorems.",
            (f"**Imports {len(ins)} folder{'s' if len(ins) > 1 else ''}** in "
             f"{sum(n for _, n in ins):,} lines: " + ", ".join(f"`{a}` {n}" for a, n in ins) + "."
             if ins else f"**Imports no other folder** of `{TOP}/`.")
            + f" Among its own files: {IMPORTS[f].get(f, 0):,} lines.",
            (f"**Imported by {len(by_)} folder{'s' if len(by_) > 1 else ''}** in "
             f"{sum(n for _, n in by_):,} lines." if by_ else "**Imported by no other folder.**")
            + (f" **Outside `{TOP}/`:** {outs(f)}." if OUTSIDE[f] else ""),
        ]
        if f in WHERE:
            bullets.append(f"**{WHERE[f]} of the {n_compared} theorems** of the same names as the compared "
                           "statements are here.")
        if top3:
            bullets.append("**Most imported from other folders:** " + "; ".join(
                f"{src(k, k.removeprefix(f'{TOP}/{f}/') + '.lean')}, by {into[k]} file{'s' if into[k] > 1 else ''}"
                + (f", “{rich(p.files[k].title)}”" if p.files[k].title else "") for k in top3) + ".")
        cards_.append(dict(name=f"{TOP}/{f}/", accent=accent(f), formula=[], pill=f"level {PLACE[f]}",
                           bullets=bullets, title_mono=True, anchor=f"{TOP}/{f}".replace("/", "."),
                           foot=[linked(p.file_url(by[f][0]).rsplit("/", 1)[0].replace("/blob/", "/tree/"),
                                        f"`{lat.FOLDER}/{TOP}/{f}/`")]))
    for r in range(0, len(cards_), NC):
        rowc = cards_[r:r + NC]
        hh = max(node(c, 0, 0, CW, draw=False, **kw) for kw in rowc)
        for i, kw in enumerate(rowc):
            node(c, X0 + i * (CW + G), y, CW, h=hh, **kw)
        y += hh + 36
    y += 44

    # ---------------------------------------------------------------------------------- band 3: the table
    y = band(c, X0, y, f"3 · The `import` lines from folder to folder: {pairs} pairs, {lines_between:,} lines",
             "A row is the folder whose files import, a column the folder whose files are imported, both in the "
             "order of the cards; a cell is the number of `import` lines, and an empty cell is none. On the "
             f"diagonal, in bold, the lines among a folder's own files, {lines_within:,} in all. **Every other "
             "number is to the left of the diagonal**, since a folder stands after all it imports, but for "
             f"`{CYCLE[0]}/` and `{CYCLE[1]}/`: "
             f"{IMPORTS[CYCLE[0]][CYCLE[1]]} lines of `{CYCLE[0]}/` import files of `{CYCLE[1]}/`, and "
             f"{IMPORTS[CYCLE[1]][CYCLE[0]]} of `{CYCLE[1]}/` a file of `{CYCLE[0]}/`. These are exact, read from "
             "the `import` lines. The last column is the lines for files of other folders, the last row the lines "
             "from them.")
    lw, ew = 150, 96
    cw = (WW - lw - ew) / len(order)
    mrows = []
    for f in order:
        v = IMPORTS[f]
        mrows.append({"cells": [f"`{f}`"] + [(f"**{v[a]:,}**" if a == f else f"{v[a]:,}") if a in v else ""
                                             for a in order]
                               + [f"{sum(n for a, n in v.items() if a != f):,}"], "accent": accent(f)})
    mrows.append(["**From others**"] + [f"{sum(v.get(a, 0) for g, v in IMPORTS.items() if g != a):,}" for a in order]
                 + [f"{lines_between:,}"])
    y += c.table(X0, y, [("Imports ↓ of →", lw)] + [(f, cw) for f in order] + [("Others", ew)], mrows, size=12,
                 hsize=10.5, pad=5) + 60

    # ---------------------------------------------------------------------------------- band 4: read
    lowest = [f for f in order if PLACE[f] == 0]
    tops = [f for f in order if not any(f in v for g, v in IMPORTS.items() if g != f)]
    n_by = {f: sum(1 for g, v in IMPORTS.items() if g != f and f in v) for f in order}
    most_by = [f for f in order if n_by[f] == max(n_by.values())]
    most_in = [f for f in order if len(below[f]) == max(len(v) for v in below.values())]

    def each(fs, what):
        fs = [f"`{f}/`" for f in fs]
        return (fs[0] + " " + what[0]) if len(fs) == 1 else \
            ", ".join(fs[:-1]) + " and " + fs[-1] + " " + what[1]
    big = max(order, key=lambda f: FOLDERS[f][0])
    qls = sum(v.get("proof/QLStatement", 0) for v in OUTSIDE.values())
    ml = sum(v.get("Mathlib", 0) for v in OUTSIDE.values())
    span = {t: PLACE[t] for t in told}
    body = [
        f"**The order.** The levels run from 0 to {max(PLACE.values())}: "
        + each(lowest, ("imports", "import")) + f" no other folder of `{TOP}/`, and "
        + each(tops, ("is", "are")) + " imported by none. "
        + each(most_by, ("is", "are each")) + f" imported by {max(n_by.values())} of the other {len(order) - 1} "
        "folders, the most; " + each(most_in, ("imports", "each import"))
        + f" {len(below[most_in[0]])}, the most. `{big}/` has {FOLDERS[big][0]} of the {n_files:,} files.",
        "**The README's names.** Of the folders it names, "
        + ", ".join(f"`{t}/` is at level {span[t]}" for t in told) + ". It writes “`Tactic/` to `Lattice/`” and "
        "“`Tree/` to `Quantum/`” without listing the folders between; this diagram's order is by imports and is "
        "not the README's.",
        f"**Outside `{TOP}/`.** The files have {qls:,} `import` lines for files of `proof/QLStatement/`, the "
        f"statements on explicit programs, and {ml:,} for modules of Mathlib.",
        f"**Checked at build time:** that `{TOP}/` has these {len(FOLDERS)} folders and no file outside them; the "
        "files, declarations and theorems of each; every number of the table and every number of `import` lines "
        "out of the folder; the levels; that the two folders on a cycle are the only ones; where the theorems of "
        "the compared statements are; the README's row.",
        "**Not checked:** what a folder is for, beyond the titles its files give; that a theorem is proved. No "
        "Lean was built and Comparator was not run for this diagram; diagram F7 draws what a build and a run "
        "of Comparator showed.",
        "**Not drawn:** the files; the folders inside a folder; arrows.",
    ]
    c.card(X0, y, WW, "Read: this diagram", body, "red", size=S)
    return c
