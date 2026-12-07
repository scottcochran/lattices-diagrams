"""T2 — The longest chain of declarations: each referring to the one before it, from a declaration that refers to
no other declaration of the folder up to a compared theorem.

T1 follows the `import` lines of files. This trace follows what Lean records: a declaration is on the chain after
another when its compiled type or value refers to it, directly or through constants Lean made beside the source's
declarations. The chain is read from lean-refs.json, which tools/lean-refs.py writes from a build of the folder at
the pin; no Lean is built to draw it. The cards are read from the source text. The chain must be exactly PATH."""
import collections
import re

import d_t1_trace_imports
import lat
from cards import arrows as draw_arrows
from cards import band, columns, lean_block, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "T2", "trace-declarations"

W = 3400
G = 64
VG = 84
S = 13
NCOLS = 4

# The chain, from the declaration that refers to no other to the compared theorem: the compiled form of each
# refers to the one before it, and lean-refs.json gives no longer chain from any of the 385 theorems. The build
# fails if the file gives another.
PATH = [
    "Crypto.Farkas.Ctx", "Crypto.Farkas.Ctx.val", "Crypto.Farkas.Mon.eval", "Crypto.Farkas.Ineq.lhs",
    "Crypto.Farkas.Ineq.sides_insert", "Crypto.Farkas.Ineq.sides_addMul", "Crypto.Farkas.Ineq.Holds.add_one",
    "Nat.size_add_le", "QL.Power.val_add_le", "QL.Monomial.val_sum_le", "QL.Monomial.eval_le_of_ble",
    "QL.Monomial.evalMax_le_filter", "QL.Monomial.evalMax_le_put", "QL.Monomial.evalMax_le_absorb",
    "QL.Monomial.evalMax_le_union", "QL.Tier.le_union", "QL.Tier.le_add", "QL.Pol.le_foldr_add", "QL.Pol.le_join",
    "QL.Pol.le_sum", "QL.Pol.le_add", "QL.Pol.Bounds.cons", "QL.Ctx.Bounds.toOver", "QL.Ctx.Le.toOver",
    "QL.Ctx.Le.cut", "QL.Local.feed", "QL.Local.let_", "QL.Local.share", "QL.Local.split", "QL.Local.listSplit",
    "QL.Local.listCases", "QL.Poly.foldl_of_length", "QL.Poly.foldl_inv'", "QL.Poly.foldl_inv",
    "QL.Poly.foldl_grow", "QL.Poly.list_reverseAux", "QL.Poly.list_reverse", "QL.Poly.listRec_sum",
    "QL.Poly.listRec_sublist", "QL.Poly.list_filter", "QL.Poly.list_find?", "QL.Poly.list_any", "QL.Poly.list_all",
    "QL.Poly.enc_eq", "QL.Poly.eq", "QL.Poly.frame_addr", "QL.Errand.pop", "QL.Errand.popSplit", "QL.Errand.drain",
    "QL.Errand.spread", "QL.Errand.pour", "QL.Errand.turn", "QL.Errand.copy", "QL.Errand.fetch", "QL.Lng.of_cur",
    "QL.Lng.head", "QL.Lng.var", "QL.Local.Long.branch", "QL.Local.Long.sumSplit", "QL.Lng.sumElim",
    "QL.Lng.sumMap", "QL.Big.memberRound", "QL.Big.gatherUntil", "QL.Paced.gatherUntil", "QL.Lng.pass",
    "QL.Lng.states", "QL.Lng.foldl_small", "QL.Beads.foldl", "QL.Beads.argAux", "QL.Beads.argmax",
    "QL.MV13.bead_best", "QL.MV13.paced_cvpp2", "QL.MV13.paced_cvppBody", "QL.MV13.paced_cvpp",
    "QL.MV13.paced_rankReduce", "QL.MV13.paced_cosets", "QL.MV13.paced_vRelevant",
    "QL.MV13.paced_basicCell_of_kept", "QL.MV13.paced_basicCvp", "QL.Voronoi.closest_spec",
    "QL.Common.Mic08.exactCVP_sol", "QL.Common.Mic08.short_cvpOracle", "QL.Common.Mic08.brisk_exactSMP",
    "QL.Common.Mic08.exactSMP_sol", "QL.Common.Mic08.exactSIVP_sol", "QL.P03.brisk_orDirect", "QL.P03.brisk_base",
    "QL.P03.brisk_level", "QL.P03.brisk_levelText", "QL.P03.step_prob", "QL.P03.level_prob", "QL.P03.sivpText_spec",
    "QL.P03.Runs.sivp", "QL.P03.does_two", "QL.P03.exists_testUnits", "QL.P03.toBox_akin",
    "QL.P03.exists_countUnits", "QL.P03.sivpBy_thmB", "QL.P03.sivpBy_chosen", "QL.P03.sivpBy_round_of_two_le",
    "QL.P03.sivpBy_round", "QL.P03.sivpBy_stepAt", "QL.P03.sivpBy_moveStep", "QL.P03.Stop.passes",
    "QL.P03.sivpBy_reach", "QL.P03.sivpBy_move", "QL.P03.lin_move", "QL.P03.exists_moving",
    "QL.P03.ImprovesWith.exists_step", "QL.P03.ImprovesWith.exists_qalg", "QL.P03.better",
    "QL.P03.improvable_of_cases", "QL.P03.betterFrom", "QL.P03.quasiPolynomial_of_exponent", "QL.P03.exponentsStay",
    "QL.P03.exponentsStay_blackBox", "QL.P03.abstract_exponents",
]
# The colours of the folders on the chain, in the order the chain first meets them. The diagram's own; the hues
# carry no meaning, and a colour that comes again nine folders later is the same colour and no more.
CYCLE = ["grey", "blue", "teal", "violet", "green", "pink", "brown", "amber", "red"]


def group(q):
    """The folder a declaration of the chain is counted under: a folder of `proof/QL`, another library's folder,
    or the folder at the top."""
    parts = q.split("/")
    return "/".join(parts[:3]) if q.startswith("proof/QL/") else "/".join(parts[:2] if parts[0] == "proof" else parts[:1])


def build():
    p = lat.load()
    t = lat.read_refs()
    at = {(d.name, d.file, d.line): d for f in p.files.values() for d in f.decls}
    chain = [at[e["declaration"], e["file"], e["line"]] for e in reversed(t["chain"])]
    path = [d.name for d in chain]
    if path != PATH:
        i = next((i for i, (a, b) in enumerate(zip(path, PATH)) if a != b), min(len(path), len(PATH)))
        raise ValueError(f"T2: the chain of src/lean-refs.json has {len(path)} declarations and differs from PATH at "
                         f"step {i + 1}: the file gives {path[i:i + 2]}, PATH has {PATH[i:i + 2]}")
    top = chain[-1]
    if len(set(path)) != len(path) or top.name not in p.statements:
        raise ValueError("T2: the chain names a declaration twice, or does not end at a compared theorem")
    graph = t["graph"]
    for a, b in zip(path, path[1:]):
        if a in graph and b in graph and a not in graph[b]:
            raise ValueError(f"T2: src/lean-refs.json's graph does not have {b} referring to {a}, its chain does")
    n = len(chain)
    longest = [x["theorem"] for x in t["theorems"] if x["chain"] == n]
    stm = p.statements[top.name]
    named = sum(1 for a, b in zip(chain, chain[1:]) if a.name in p.named_in(b))
    files = list(dict.fromkeys(d.file for d in chain))
    kinds = collections.Counter(d.kind for d in chain)
    groups = list(dict.fromkeys(group(d.file) for d in chain))
    accent = {g: CYCLE[i % len(CYCLE)] for i, g in enumerate(groups)}
    by_group = collections.Counter(group(d.file) for d in chain)
    first = chain[0]
    cfg = next(k for k in p.configs if k["file"] == stm["config"])
    shared = [q for q in files if q in d_t1_trace_imports.PATH]

    c = Canvas(ID, f"The longest chain of declarations: {n} declarations from `{first.written}` to "
               f"`{top.name}`",
               f"T1 follows the `import` lines, file by file. This diagram follows the declarations themselves: "
               f"each of the {n} cards is one declaration, and the compiled form of each refers to the one before "
               "it. **Read it as text**, left to right and down: it starts at a declaration that refers to no other "
               f"declaration of the folder and ends at `{top.name}`, a theorem of paper {stm['paper']} that "
               f"`{cfg['file']}` names, through {len(files)} files. No chain from any of the "
               f"{len(t['theorems'])} compared theorems is longer. The chain is one cut through the proofs, not "
               "their outline: a declaration on it refers to many that are not on it. **The chain comes from a "
               "build** of the folder at this commit, read once into `lean-refs.json`; no Lean is built to draw "
               "the diagram, and the cards are read from the source text. A card says what a declaration states, "
               "not that it is proved; diagram F7 draws what the build and Comparator showed.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: the source of every declaration on the "
               "chain for its signature, docstring, file and line; and `lean-refs.json` of this repository for the "
               f"chain, read by `tools/lean-refs.py` from a build with Lean {p.lean} and Mathlib at "
               f"`{p.mathlib[:10]}`. The counts and the abridgements are the diagram's own, computed or cut as "
               "marked.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    y = band(c, X0, c.y, "1 · The chain",
             "**An arrow from A to B**: the compiled B refers to A, in its type or its value, or through constants "
             "Lean made that no declaration of the source is. The number in a card's pill is its place on the "
             "chain. The colour is the folder of the declaration's file: a folder of `proof/QL`, or another "
             "library's.")
    y += c.legend(X0, y, [("box", accent[g], f"`{g}`") for g in groups]
                  + [("arrow", "muted", "A → B: B refers to A")], title="Legend") + 26

    def card(i, d):
        paras = [rich(x) for x in paragraphs(d.doc)] if d.doc else []
        foot = [linked(p.decl_url(d), code(f"{d.file}.lean:{d.line}", 52))]
        # a name with `'` or `?` cannot be an anchor: its card is drawn and no link lands on it
        return dict(anchor=d.name if re.fullmatch(r"[A-Za-z_][\w.-]*", d.name) else None, name=d.name,
                    accent=accent[group(d.file)], pill=f"{i + 1} · {d.kind}",
                    formula=lean_block("\n".join(d.sig), columns(CW, fsize=12.5), 6),
                    say=abridge(paras[0], 420) if paras else None,
                    bullets=[] if paras else ["The source gives this declaration no docstring."], foot=foot,
                    title_mono=True, tsize=14, fsize=12.5)

    pos, rowof = {}, {}
    for r in range(0, n, NCOLS):
        items = [(d.name, card(r + j, d)) for j, d in enumerate(chain[r:r + NCOLS])]
        hh = max(node(c, 0, 0, CW, draw=False, size=S, **kw) for _, kw in items)
        for j, (q, kw) in enumerate(items):
            node(c, colx(j), y, CW, h=hh, size=S, **kw)
            pos[q], rowof[q] = (colx(j), y, CW, hh), r // NCOLS
        y += hh + VG
    y -= VG
    accent_of = {d.name: accent[group(d.file)] for d in chain}
    draw_arrows(c, pos, rowof, list(zip(path, path[1:])), accent_of.get, VG, G, X0, X1, NCOLS, colx)

    # ---------------------------------------------------------------------------------- the chain in numbers
    y += 60
    y = band(c, X0, y, "2 · The chain in numbers")
    runs = []
    for d in chain:
        g = group(d.file)
        if runs and runs[-1][0] == g:
            runs[-1][1] += 1
        else:
            runs.append([g, 1])
    by_file = t["by_file"]
    tw = [300, 190, 150, 230]
    trows = [{"cells": [f"`{g}`", str(by_group[g]), str(len({d.file for d in chain if group(d.file) == g})),
                        f"{sum(v[2] for q, v in by_file.items() if group(q) == g):,}"], "accent": accent[g]}
             for g in groups]
    trows.append({"cells": ["All", str(n), str(len(files)), f"{t['declarations']['joined']:,} outside `Challenge`"],
                  "accent": "grey"})
    ht = c.table(X0, y, [("Folder, in the chain's order", tw[0]), ("Declarations on the chain", tw[1]),
                         ("Their files", tw[2]), ("Declarations in the folder", tw[3])], trows, size=S)
    kx = X0 + sum(tw) + 60
    d = t["declarations"]
    others = [x for x in longest if x != top.name]
    c.card(kx, y, X1 - kx, "Reading the chain", [
        f"**How it was chosen.** `tools/lean-refs.py` joins the {d['joined']:,} declarations the reader finds in "
        "the source outside `Challenge/` to their compiled constants, takes “A refers to B” between them as the "
        f"legend says, and walks down from each of the {len(t['theorems'])} compared theorems: the longest chain, "
        "and among chains of that length the one whose names come first. "
        + (f"{len(longest)} theorems head a chain of {n}: `{top.name}` and "
           + ", ".join(f"`{x}`" for x in others) + ". " if others else f"Only `{top.name}` heads a chain of {n}. ")
        + "That it is the longest is the tool's reading of the build; the diagram checks that the chain is the "
        "one recorded, and that every declaration on it is in the source at its file and line.",
        f"**Referring and naming.** At {named} of the {n - 1} steps the source text of the later declaration also "
        "names the earlier one, by the reading of names diagrams R3 to R8 use. At the others the reference is "
        "made where the text does not write the name: through a constant Lean made, a notation, an instance, or "
        "a name the reading of text does not resolve.",
        f"**Where it runs.** " + ", ".join(f"{k} `{w}`" for w, k in sorted(kinds.items(),
                                                                         key=lambda kv: (-kv[1], kv[0])))
        + " by the keyword the source writes. In order, with the number of consecutive declarations in each "
        "folder: " + ", ".join(f"`{g}` {k}" if k > 1 else f"`{g}`" for g, k in runs) + ".",
        f"**Beside T1.** {len(shared)} of the chain's {len(files)} files are also on the longest chain of "
        "imports, which diagram T1 draws" + (": " + ", ".join(f"`{q}`" for q in shared) if shared else "")
        + ". The two chains are chosen apart, one from `import` lines and one from compiled references.",
        "**What it does not show.** Which declarations the theorems use at all, which diagram F7 counts; and "
        "the statement of the theorem at the end, which the diagram of its paper draws.",
    ], "grey", size=13.5, tint=False, h=ht)
    return c
