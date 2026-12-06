"""T1 — The longest chain of imports, file by file: 105 files, each importing the one before it, from a file that
imports no file of the folder up to the script that prints the axioms.

A trace is one chain through the whole, read as text: the cards run left to right and down. The chain is computed
from the `import` lines (from the file with the longest chain below it down, at each file the import with the
longest chain below it; between equals, the first by path) and must be exactly PATH."""
import collections
import re

import lat
from cards import arrows as draw_arrows
from cards import band, node
from lat import abridge, code, linked, rich
from lib import Canvas

ID, SLUG = "T1", "trace-imports"

W = 3400
G = 56
VG = 76
S = 13
NCOLS = 6

# The chain, from the file that imports no file of the folder to the last: each file has an `import` line naming
# the one before it, and no chain of imports in the folder is longer. The build fails if the files give another.
PATH = [
    "proof/Crypto/Util/ByRecursor", "proof/QL/Tactic/Kernel/Reflect/Sound", "proof/QL/Tactic/Kernel/Reflect/Tactic",
    "proof/QL/Tactic/Small", "proof/QL/Tactic/Num/Attr", "proof/QL/Tactic/Num/Cast", "proof/QL/Tactic/Num/Basic",
    "proof/QL/Num/Nat/Size", "proof/QL/Poly/Bound/Power", "proof/QL/Poly/Bound/Monomial",
    "proof/QL/Poly/Bound/Basic", "proof/QL/Poly/Bound/Sum", "proof/QL/Poly/Bound/Subst", "proof/QL/Poly/Core/Ctx",
    "proof/QL/Poly/Core/Bounded", "proof/QL/Poly/Core/Computes", "proof/QL/Poly/Core/Poly",
    "proof/QL/Poly/Rules/Layers", "proof/QL/Poly/Rules/Repeated", "proof/QL/Poly/Rules/Parts",
    "proof/QL/Poly/Rules/Local", "proof/QL/Poly/Rules/Lines", "proof/QL/Poly/Rules/Command", "proof/QL/Poly/Basic",
    "proof/QL/Poly/Given/Family", "proof/QL/Poly/Loop", "proof/QL/Poly/Tactic/Rules", "proof/QL/Poly/Tactic/Facts",
    "proof/QL/Poly/Tactic/Reach", "proof/QL/Poly/Tactic/Side", "proof/QL/Poly/Tactic/Stages",
    "proof/QL/Poly/Tactic/Engine", "proof/QL/Poly/Tactic/Derive", "proof/QL/Data/Basic/Enc",
    "proof/QL/Data/Basic/Logic", "proof/QL/Data/Basic/Loop", "proof/QL/Data/Basic/List",
    "proof/QL/Data/Basic/Unary", "proof/QL/Data/Basic/Compare", "proof/QL/Data/Number/Nat",
    "proof/QL/Data/Number/Binary", "proof/QL/Data/Number/Int", "proof/QL/Data/Number/Gcd",
    "proof/QL/Data/Number/Rat", "proof/QL/Data/Real/Bounds", "proof/QL/Data/Sizes/Log", "proof/QL/Data/Sizes/Fit",
    "proof/QL/Run/Long/Stack/Basic", "proof/QL/Run/Long/Stack/Contents", "proof/QL/Run/Long/Stack/Frame",
    "proof/QL/Run/Long/Stack/InFrame", "proof/QL/Run/Long/Stack/Errand", "proof/QL/Run/Long/Stack/Moves/Words",
    "proof/QL/Run/Long/Stack/Moves/Bits", "proof/QL/Run/Long/Stack/Moves/Trees", "proof/QL/Run/Long/Rules/Basic",
    "proof/QL/Run/Long/Rules/Scan/Text", "proof/QL/Run/Long/Rules/Scan/Moves", "proof/QL/Run/Long/Rules/Scan/Loop",
    "proof/QL/Run/Long/Rules/Cases", "proof/QL/Run/Long/Rules/Texts", "proof/QL/Run/Long/Rules/Rename",
    "proof/QL/Run/Long/Paced/Basic", "proof/QL/Run/Long/Paced/Calls", "proof/QL/Run/Long/Paced/Loops",
    "proof/QL/Run/Long/Library/Lists/Pass", "proof/QL/Run/Long/Library/Lists/Zip",
    "proof/QL/Run/Long/Library/Lists/Short", "proof/QL/Run/Long/Library/Lists/Tables",
    "proof/QL/Run/Long/Library/Rulers", "proof/QL/Run/Long/Library/Prefix", "proof/QL/Host/Stacks/Text",
    "proof/QL/Host/Stacks/World", "proof/QL/Host/Stacks/Ready", "proof/QL/Close/Short/Logged",
    "proof/QL/Close/Long/Performs", "proof/QL/Close/Long/Oracle", "proof/QL/Close/Words/Hosted",
    "proof/QL/Close/Words/Classical", "proof/QL/Close/Words/Shapes", "proof/QL/Quantum/Texts/Calls/Fast",
    "proof/QL/Quantum/Texts/Calls/Given", "proof/QL/Quantum/Texts/Calls/Trusted",
    "proof/QL/Quantum/Texts/Calls/Serves", "proof/QL/Quantum/Texts/Calls/Does", "proof/QL/P02/QFinite/Sample",
    "proof/QL/P03/Transfer/Embed", "proof/QL/P03/Levels/Pairs", "proof/QL/P03/Levels/Alg",
    "proof/QL/P03/Levels/Analysis", "proof/QL/P03/Levels/Coherent", "proof/QL/P03/Levels/Theorem",
    "proof/QL/P03/Sivp/FromLwe", "proof/QL/P03/OneConstant", "proof/QL/P03/Sivp/Count", "proof/QL/P03/Ranks/Round",
    "proof/QL/P03/Ranks/Chain", "proof/QL/P03/Ranks/Move", "proof/QL/P03/Linear/Tools",
    "proof/QL/P03/Linear/Better", "proof/QL/P03/Linear/BetterFrom", "proof/QL/P03/Side/Better",
    "proof/QL/Papers/P03Linear", "Solution/Papers2to4", "scripts/PrintAxioms",
]
# The colours of the folders on the chain, in the order the chain meets them. The diagram's own; the hues carry
# no meaning, and a colour that comes again nine folders later is the same colour and no more.
CYCLE = ["grey", "blue", "teal", "violet", "green", "pink", "brown", "amber", "red"]


def group(q):
    """The folder a file of the chain is counted under: a folder of `proof/QL`, another library's folder, or the
    folder at the top."""
    parts = q.split("/")
    return "/".join(parts[:3]) if q.startswith("proof/QL/") else "/".join(parts[:2] if parts[0] == "proof" else parts[:1])


def build():
    p = lat.load()
    top = min(p.files, key=lambda q: (-p.depth(q), q))
    path = [top]
    while p.files[path[-1]].imports:
        path.append(min(p.files[path[-1]].imports, key=lambda i: (-p.depth(i), i)))
    path.reverse()
    if path != PATH:
        at = next((i for i, (a, b) in enumerate(zip(path, PATH)) if a != b), min(len(path), len(PATH)))
        raise ValueError(f"T1: the longest chain of imports has {len(path)} files and differs from PATH at step "
                         f"{at + 1}: the files give {path[at:at + 2]}, PATH has {PATH[at:at + 2]}")
    longest = 1 + max(p.depth(q) for q in p.files)
    if len(path) != longest or any(a not in p.files[b].imports for a, b in zip(path, path[1:])):
        raise ValueError(f"T1: PATH is not a chain of imports of the greatest length, {longest} files")
    ties = [b for a, b in zip(path, path[1:])
            if sum(1 for i in p.files[b].imports if p.depth(i) == p.depth(a)) > 1]
    tops = [q for q in p.files if p.depth(q) == longest - 1]
    n = len(path)
    runs = []
    for q in path:
        if runs and runs[-1][0] == group(q):
            runs[-1][1] += 1
        else:
            runs.append([group(q), 1])
    if len({g for g, _ in runs}) != len(runs):
        raise ValueError("T1: the chain leaves a folder and comes back to it; the legend and band 2 say it does not")
    accent = {g: CYCLE[i % len(CYCLE)] for i, (g, _) in enumerate(runs)}
    solution = [q for q in path if p.files[q].library == "Solution"]
    if len(solution) != 1 or path.index(solution[0]) != n - 2 or p.files[path[-1]].library is not None:
        raise ValueError("T1: the chain no longer ends with one file of `Solution` and a file of no library after it")
    cfg = next(k for k in p.configs if k["solution"] == solution[0])
    if any(p.files[i].library != "Solution" for i in p.files[path[-1]].imports):
        raise ValueError(f"T1: `{path[-1]}` imports a file outside `Solution`; band 2 says it imports none")
    papers_on = [g for g, _ in runs if re.fullmatch(r"proof/QL/P0\d", g)]
    said_script = next(what for where, what in p.layout if where == f"`{path[-1]}.lean`")

    c = Canvas(ID, f"The longest chain of imports, file by file: {n} files from `{path[0]}` to `{path[-1]}.lean`",
               f"A Lean file can use only what it imports, directly or through other files, so the `import` lines "
               f"of the folder `{lat.FOLDER}/` order its {len(p.files):,} files. The longest chain of such imports "
               f"has {n} files, and this diagram draws one: each card is a file with its title and, where its head "
               "has one, the opening of its first paragraph, and each file has an `import` line that names the "
               "file before it. **Read it as text**, left to right and down. It starts at a file that imports no "
               f"file of the folder, passes through {len(runs)} folders (the legend names them in the chain's "
               f"order), {len(papers_on)} of them the folders of a paper ({', '.join(f'`{g}`' for g in papers_on)}), "
               f"and ends at `{solution[0]}.lean`, the file Comparator takes the proofs of "
               f"`{cfg['file']}` from, and at a script the README says “{said_script}”. The chain is one cut through "
               "the folder, not its outline: a file on it imports many files that are not on it, and what a file "
               "takes from the one before it the import line does not say. **No Lean was built** for this "
               "diagram, and a card says what a file's head states, not that anything is proved.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: the `import` lines of every Lean file, "
               "and the head of every file on the chain. The chain, the counts and the abridgements are the "
               "diagram's own, computed or cut as marked.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    y = band(c, X0, c.y, "1 · The chain",
             "**An arrow from A to B**: B has the line `import A`. The number in a card's pill is its place on the "
             "chain. The colour is the folder the file is in: a folder of `proof/QL`, or another library's.")
    y += c.legend(X0, y, [("box", accent[g], f"`{g}`") for g, _ in runs]
                  + [("arrow", "muted", "A → B: B imports A")], title="Legend") + 26

    def card(i, q):
        f = p.files[q]
        paras = f.paragraphs()
        others = len(f.imports) - (1 if i else 0)
        foot = [linked(p.file_url(q), code(f"{q}.lean", 50)),
                f"{f.code_lines:,} line{'s' if f.code_lines != 1 else ''} of code · "
                + ("imports no file of the folder" if not f.imports else "imports no other file of the folder"
                 if not others else f"imports {others} other file{'s' if others != 1 else ''} of the folder")
                + f" · imported by {len(p.importers[q])}"]
        kinds = collections.Counter(d.kind for d in f.decls)
        if kinds:
            foot.insert(1, f"{len(f.decls)} declaration{'s' if len(f.decls) != 1 else ''}: "
                        + ", ".join(f"{k} `{w}`" for w, k in sorted(kinds.items(), key=lambda t: (-t[1], t[0]))))
        return dict(anchor=f.module or q.replace("/", "."), name=rich(f.title) if f.title else f"{q}.lean",
                    accent=accent[group(q)], pill=str(i + 1), formula=[],
                    say=abridge(rich(paras[0]), 200) if paras else None, bullets=[], foot=foot,
                    title_mono=f.title is None, tsize=15)

    pos, rowof = {}, {}
    for r in range(0, n, NCOLS):
        items = [(q, card(r + j, q)) for j, q in enumerate(path[r:r + NCOLS])]
        hh = max(node(c, 0, 0, CW, draw=False, size=S, **kw) for _, kw in items)
        for j, (q, kw) in enumerate(items):
            node(c, colx(j), y, CW, h=hh, size=S, **kw)
            pos[q], rowof[q] = (colx(j), y, CW, hh), r // NCOLS
        y += hh + VG
    y -= VG
    draw_arrows(c, pos, rowof, list(zip(path, path[1:])), lambda q: accent[group(q)], VG, G, X0, X1, NCOLS, colx)

    # ---------------------------------------------------------------------------------- the chain in numbers
    y += 60
    y = band(c, X0, y, "2 · The chain in numbers")
    in_group = collections.Counter(group(q) for q in p.files)
    tw = [300, 170, 190]
    trows = [{"cells": [f"`{g}`", str(k), f"{in_group[g]:,}"], "accent": accent[g]} for g, k in runs]
    trows.append({"cells": ["All", str(n), f"{len(p.files):,} in the folder"], "accent": "grey"})
    ht = c.table(X0, y, [("Folder, in the chain's order", tw[0]), ("Files on the chain", tw[1]),
                         ("Files in the folder", tw[2])], trows, size=13.5)
    kx = X0 + sum(tw) + 60
    no_title = sum(1 for q in path if not p.files[q].title)
    no_para = sum(1 for q in path if p.files[q].title and not p.files[q].paragraphs())
    c.card(kx, y, X1 - kx, "Reading the chain", [
        f"**How it was chosen.** {len(tops)} file{'s end' if len(tops) != 1 else ' ends'} a chain of {n} files, "
        f"and the first by path is `{path[-1]}.lean`. From it down, at each file the import "
        f"with the longest chain below it. At {len(ties)} of the {n - 1} steps two or more imports tie, and the "
        "first by path is taken; so other chains of the same length exist, and they differ from this one only "
        "there.",
        f"**Where it ends.** The last file is in no library of the lakefile; the README's table of files says of "
        f"it: “{said_script}”. It imports {len(p.files[path[-1]].imports)} files, all of `Solution`. The file "
        f"before it, `{solution[0]}.lean`, is the top of the chain inside the libraries, {n - 1} files; "
        f"diagram R1 draws what a file of `Solution` is for. The chain reaches it through `{path[-3]}.lean`, one "
        f"of its {len(p.files[solution[0]].imports)} imports.",
        "**Where it runs.** In order, with the number of consecutive files in each folder: "
        + ", ".join(f"`{g}` {k}" for g, k in runs) + f". {sum(k for g, k in runs if g in papers_on)} "
        "of its files are in the folder of a paper. It enters no folder twice. Diagram R2 counts the files of "
        "every folder and the imports between them.",
        f"**What it does not show.** The {n} files hold {p.code_lines(path):,} of the folder's "
        f"{p.code_lines(p.files):,} lines of code. Which paper's theorems rest on which file is not read off a "
        "chain: an import says that a file may use another, not what it uses.",
        f"**The cards.** {no_title} of the {n} files have no title in a head comment, and their card shows the "
        f"path; {no_para} have a title and no paragraph under it, and their card shows the title alone.",
    ], "grey", size=13.5, tint=False, h=ht)
    return c
