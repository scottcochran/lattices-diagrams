"""F6 — Where the tactics are: the steps of the Lean source by library and folder, and how long its proofs run.

Reads src/lean-tactics.json (lat.read_tactics), the same count as F5: the words that open tactic steps in the
text of every `.lean` file of the folder lattices/ at LATTICES_COMMIT, sorted into families. Laid out as the Lean
libraries of the lakefile with each one's mix of families, the folders under them with the most steps, how many
steps a declaration's tactic block has, the declarations with the most, and the theorems Comparator is given with
the steps of each one's own proof. Nothing was elaborated. The build fails if the steps by library (COUNTS), the
spread (HISTOGRAM), the longest declarations (LONGEST) or the steps of the compared theorems (NAMED) differ from
what is recorded here."""
import collections

import lat
from cards import band
from lat import code, linked
from lib import Canvas
from tactics import MAIN, OTHER, bars, fmt, mix, pct, source, stacked, swatches

ID, SLUG = "F6", "tactic-areas"

W = 3400
G = 64
S = 13.5
# The steps in each library of the lakefile. A file no library holds is under "(no library)".
COUNTS = {
    "(no library)": 0, "Challenge": 385, "ConsistencyDefs": 0, "Crypto": 14259, "CryptoConsistency": 4417,
    "CryptoDefs": 3, "CryptoMeta": 105, "PaperDefs": 62, "PaperDetails": 113, "QL": 331045, "QLMeta": 11,
    "QLStatement": 1058, "Solution": 0,
}
# The declarations with a tactic block by their steps: 1, 2 to 3, 4 to 7, and so on, the last 256 and more.
HISTOGRAM = [8816, 11219, 13102, 9845, 4521, 1015, 48, 2, 0]
# The three declarations with the most steps.
LONGEST = ["QL.Pointer.steps_markC", "QL.Pointer.steps_placeC", "QL.Pointer.steps_search"]
# The theorems Comparator is given, by paper and tier (the machine's have no paper): theorems, those whose own
# proof has no step, the steps of all, and the one with the most steps.
NAMED = {
    "machine": (63, 48, 36, "Crypto.Complexity.promiseBQP_iff"),
    "1 main": (81, 46, 349, "QL.P01.theorem_C"),
    "1 further": (104, 44, 847, "QL.P01.corollary_36_5"),
    "2 main": (24, 20, 42, "QL.P02.proposition_13_5"),
    "2 further": (35, 17, 203, "QL.P02.remark_A"),
    "3 main": (19, 5, 159, "QL.P03.abstract_Regev"),
    "3 further": (35, 6, 352, "QL.P03.theorem_B_asymptotic"),
    "4 main": (8, 4, 27, "QL.P04.abstract_polynomialModuli"),
    "4 further": (16, 2, 81, "QL.P04.statement_toldNumber"),
}
SUB_N = 28
NAMED_N = 20
NO_LIBRARY = "(no library)"


def build():
    p = lat.load()
    tc = lat.read_tactics()
    t, areas, subs = tc["totals"], tc["areas"], tc["subareas"]
    counts = {k: v["steps"] for k, v in areas.items()}
    if counts != COUNTS:
        raise ValueError(f"F6: the steps by library are {counts}, written for {COUNTS}")
    hist = [h["declarations"] for h in tc["histogram"]]
    if hist != HISTOGRAM or sum(hist) != t["tactic_declarations"]:
        raise ValueError(f"F6: the declarations by their steps are {hist}, written for {HISTOGRAM}")
    longest = tc["longest"]
    if [x["declaration"] for x in longest[:len(LONGEST)]] != LONGEST:
        raise ValueError(f"F6: the declarations with the most steps are "
                         f"{[x['declaration'] for x in longest[:len(LONGEST)]]}, written for {LONGEST}")
    named = tc["named"]                   # lat.read_tactics has checked each against the reader's declaration
    groups = collections.defaultdict(list)
    for x in named:
        groups["machine" if x["paper"] is None else f"{x['paper']} {x['tier']}"].append(x)
    got = {k: (len(v), sum(1 for x in v if not x["steps"]), sum(x["steps"] for x in v),
               max(v, key=lambda x: (x["steps"], x["name"]))["name"]) for k, v in groups.items()}
    if got != NAMED or list(got) != list(NAMED):
        raise ValueError(f"F6: the steps of the compared theorems are {got}, written for {NAMED}")
    if set(MAIN + OTHER) - {"unclassified"} != set(tc["families"]):
        raise ValueError(f"F6: the families are {sorted(tc['families'])}, the poster colours {MAIN + OTHER}")
    steps, ntac = t["steps"], t["tactic_declarations"]
    order = [x["name"] for x in p.libs] + ([NO_LIBRARY] if NO_LIBRARY in areas else [])
    if sorted(order) != sorted(areas):
        raise ValueError(f"F6: the libraries of the lakefile are {order}, lean-tactics.json has {sorted(areas)}")
    src = {x["name"]: x["src"] for x in p.libs}
    big = [k for k in order if areas[k]["steps"] * 1000 >= steps]
    small = [k for k in order if k not in big]

    def total(keys):
        out = {"files": 0, "declarations": 0, "with_by": 0, "steps": 0, "unclassified": 0, "families": {}}
        for k in keys:
            for f in ("files", "declarations", "with_by", "steps", "unclassified"):
                out[f] += areas[k][f]
            for f, n in areas[k]["families"].items():
                out["families"][f] = out["families"].get(f, 0) + n
        return out

    whole = total(list(areas))
    if whole["steps"] != steps or whole["files"] != t["files"] or \
            sum(v["steps"] for v in subs.values()) != steps or \
            sum(v["files"] for v in subs.values()) != t["files"] - areas.get(NO_LIBRARY, {"files": 0})["files"]:
        raise ValueError("F6: the libraries or the folders do not add up to the totals")
    lead = max(order, key=lambda k: (areas[k]["steps"], k))
    ranked = sorted(subs, key=lambda k: (-subs[k]["steps"], k))

    def path(key):
        """A folder of lean-tactics.json, `library/folder`, as its path from the top of lattices/."""
        lib_name = key.split("/")[0]
        return key if src[lib_name] == "." else f"{src[lib_name]}/{key}"

    for k in ranked[:SUB_N]:              # band 3 writes each as a folder of the reader's files
        if not any(q.startswith(path(k) + "/") for q in p.files):
            raise ValueError(f"F6: {path(k)} is not a folder of the reader's files")
    n_terms = sum(v[1] for v in NAMED.values())
    n_named_steps = sum(v[2] for v in NAMED.values())

    c = Canvas(ID, "Where the tactics are: the steps of the Lean source by library and folder, and how long its "
               "proofs run",
               f"Diagram F5 counts the tactic steps of the folder's Lean source, {fmt(steps)} of them, by family "
               "and by word. This diagram asks where they are. It shows each library's steps and its mix of "
               "families, the folders with the most steps, how many steps a declaration's tactic block runs to, "
               f"the longest, and the {fmt(len(named))} theorems Comparator is given. The library `{lead}`, the "
               f"proofs, holds {pct(areas[lead]['steps'], steps)} of the steps; its folder `{path(ranked[0])}` "
               f"alone holds {pct(subs[ranked[0]]['steps'], steps)}. A **step** is a word that opens a tactic, "
               "counted from the text; a **family** is the diagram's own grouping (F5 has both in full). "
               "**Nothing was elaborated and no Lean was built**: a long tactic block is a long text, not a hard "
               "proof.",
               W, f"`diagrams/src/lean-tactics.json`, counted from every `.lean` file of the folder `{lat.FOLDER}/` "
               f"of `{lat.REPO}` at {p.commit} by rule {tc['rule']} of `count-tactics.py` in the `proof-posters` "
               "plugin (version 0.5.0), and sorted by `tools/tactic-families.toml` (sha256 "
               f"{tc['families_sha256'][:12]}…); `lakefile.toml` for the libraries and their order; the three "
               "comparator configurations and the Challenge files for the theorems of band 6. Every count is the "
               "diagram's own, and so is every family.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    CW = (WW - 4 * G) / 5

    def colx(i):
        return X0 + i * (CW + G)

    def span(n):
        return n * CW + (n - 1) * G

    # ---------------------------------------------------------------------------------- reading the poster
    y = band(c, X0, c.y, "1 · Reading the diagram")
    key = [
        "**A library** is a Lean library of `lakefile.toml`, as on diagram R2; **a folder** is the first folder "
        "under a library's own, `proof/QL/P01`, or the files directly in it. A file's steps are counted under "
        "the folder its path is in, which is where the text is and not which theorem uses it: the count reads "
        "no dependency.",
        "**A mix** is the steps of a library or folder by family, drawn as one bar cut in ten: nine families in "
        "their colours, and the rest together in grey (" + ", ".join(OTHER) + "). Two bars of the same length "
        "compare shares, not amounts; the figure after a bar gives the amount. The colours are the families', "
        "not the papers' or the libraries' colours of the other diagrams.",
        "**Steps per declaration** counts the steps of one declaration's tactic blocks, nested ones included. A "
        "declaration with no `by` is not in the spread of band 4.",
    ]
    nums = [
        f"**{fmt(t['files'])} files** in {len(order) - (NO_LIBRARY in areas)} libraries"
        + (f", and {areas[NO_LIBRARY]['files']} in none" if NO_LIBRARY in areas else "") + f". {len(big)} "
        "libraries hold a thousandth of the steps or more and have a bar in band 2: "
        + ", ".join(f"`{k}`" for k in big) + f". The other {len(small)} hold "
        f"{fmt(sum(areas[k]['steps'] for k in small))} steps together.",
        f"**{fmt(len(subs))} folders** one level down, of which band 3 draws the {SUB_N} with the most steps.",
        f"**{fmt(ntac)} declarations** with a tactic block; half of them have fewer than "
        f"{next(h['from'] * 2 for i, h in enumerate(tc['histogram']) if sum(hist[:i + 1]) * 2 >= ntac)} steps.",
    ]
    hk = max(c.card(0, 0, span(3), "How to read the diagram", key, draw=False, size=S),
             c.card(0, 0, span(2), "The folder in numbers", nums, draw=False, size=S))
    c.card(colx(0), y, span(3), "How to read the diagram", key, "grey", h=hk, size=S, tint=False)
    c.card(colx(3), y, span(2), "The folder in numbers", nums, "teal", h=hk, size=S, tint=False)
    y += hk + 50

    # ---------------------------------------------------------------------------------- the libraries
    y = band(c, X0, y, "2 · The libraries",
             "Top: each library's files, declarations and steps, and the share of its steps in each of nine "
             "families, in the lakefile's order. The declarations are the rule's count, which is not the count "
             "of the other diagrams (F5, band 1). Bottom: the mix of families of each library that holds a "
             "thousandth of the steps or more, and the whole folder's for comparison.")
    fixed = 250 + 90 + 140 + 190 + 120 + 130 + 150
    acols = [("Library", 250), ("Files", 90), ("Declarations", 140), ("With a tactic block", 190),
             ("Steps", 120), ("Share of all steps", 130), ("Steps per declaration with a block", 150)]
    fw = (WW - fixed) / len(MAIN)
    acols += [(f, fw) for f in MAIN]

    def arow(name, v, accent=None):
        cells = [name, fmt(v["files"]), fmt(v["declarations"]),
                 f"{fmt(v['with_by'])} ({pct(v['with_by'], v['declarations'])})" if v["declarations"] else "none",
                 fmt(v["steps"]), pct(v["steps"], steps),
                 f"{v['steps'] / v['with_by']:.1f}" if v["with_by"] else "none"] + \
                [pct(v["families"].get(f, 0), v["steps"]) if v["steps"] else "" for f in MAIN]
        return {"cells": cells, "accent": accent} if accent else cells

    rows = [arow(f"`{k}`" if k != NO_LIBRARY else "in no library", areas[k]) for k in order]
    rows.append(arow("the whole folder", whole, "grey"))
    y += c.table(X0, y, acols, rows, size=S) + 30
    y += swatches(c, X0, y) + 14
    y += stacked(c, X0, y, WW, [(k, mix(areas[k]), f"{fmt(areas[k]['steps'])} steps") for k in big]
                 + [("the whole folder", mix(whole), f"{fmt(steps)} steps")], labelw=260, rowh=30) + 50

    # ---------------------------------------------------------------------------------- the folders
    y = band(c, X0, y, f"3 · The {SUB_N} folders with the most steps",
             f"One level under the libraries. They hold {pct(sum(subs[k]['steps'] for k in ranked[:SUB_N]), steps)} "
             f"of all steps; the first, `{path(ranked[0])}`, holds {pct(subs[ranked[0]]['steps'], steps)}. Left: "
             "steps, to scale, in the colour the other diagrams give the library. Right: the mix of families, "
             "with the share of the largest. Diagram R9 draws the folders of `proof/QL` and the imports between "
             "them.")
    hw = (WW - G) / 2

    def largest(v):
        f, n = max(mix(v).items(), key=lambda kv: (kv[1], kv[0]))
        return f"{pct(n, v['steps'])} {f}"

    bars(c, X0, y, hw, [(path(k), subs[k]["steps"], lat.LIB_ACCENT[k.split("/")[0]],
                         f"{fmt(subs[k]['steps'])} · {pct(subs[k]['steps'], steps)} · {fmt(subs[k]['files'])} "
                         f"file{'s' if subs[k]['files'] != 1 else ''}") for k in ranked[:SUB_N]],
         labelw=360, mono=True, textw=250)
    stacked(c, X0 + hw + G, y, hw, [(path(k), mix(subs[k]), largest(subs[k])) for k in ranked[:SUB_N]],
            labelw=360, rowh=30, textw=210, mono=True)
    y += SUB_N * 30 + 50

    # ---------------------------------------------------------------------------------- the spread
    y = band(c, X0, y, "4 · How many steps a tactic block runs to",
             f"The {fmt(ntac)} declarations with a tactic block, by their steps. Each bar is a range twice as "
             "wide as the one before.")
    hrows = []
    for i, h in enumerate(tc["histogram"]):
        lo = h["from"]
        last = i == len(hist) - 1
        label = f"{lo} and more" if last else (str(lo) if lo == 1 else f"{lo} to {lo * 2 - 1}")
        hrows.append((label + (" step" if lo == 1 else " steps"), h["declarations"], "teal",
                      f"{fmt(h['declarations'])} declarations · {pct(h['declarations'], ntac)}"))
    y += bars(c, X0, y, WW * 0.62, hrows, labelw=200) + 50

    # ---------------------------------------------------------------------------------- the longest
    y = band(c, X0, y, f"5 · The {len(longest)} declarations with the most steps",
             "Each name opens the declaration in the source at the commit counted. The last column gives its "
             "three largest families. The first was also counted by eye (F5, band 1).")
    lrows = []
    for x in longest:
        tops = sorted(x["families"].items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        f = p.files[x["file"][:-len(".lean")]]
        lrows.append({"cells": [linked(source(p, x["file"], x["line"]), code(x["declaration"], 90)),
                                f"`{f.library}`", code(f"{x['file']}:{x['line']}", 80), fmt(x["steps"]),
                                ", ".join(f"{k} {fmt(n)}" for k, n in tops)],
                      "accent": lat.LIB_ACCENT[f.library]})
    lcols = [("Declaration", 900), ("Library", 200), ("File and line", 900), ("Steps", 110),
             ("Largest families", WW - 900 - 200 - 900 - 110)]
    y += c.table(X0, y, lcols, lrows, size=S) + 50

    # ---------------------------------------------------------------------------------- the compared theorems
    y = band(c, X0, y, f"6 · The {fmt(len(named))} theorems Comparator is given",
             "The theorems the three comparator configurations name, each proved once outside the library "
             "`Challenge` (diagram R1): the steps of each one's own proof. Left: by paper and tier, in the "
             f"order of the Challenge files. Right: the {NAMED_N} with the most steps, each with the proposition "
             "it states; a proposition's name opens its card where a diagram draws it, a file and line the "
             "source.")
    lw = WW * 0.4
    tier = {"main": "the theorems (`PaperDefs`)", "further": "the details (`PaperDetails`)"}
    grows = []
    for k, (n, terms, st, most) in NAMED.items():
        g = groups[k]
        label = "The machine" if k == "machine" else f"Paper {g[0]['paper']}, {tier[g[0]['tier']]}"
        top = max(x["steps"] for x in g)
        grows.append({"cells": [label, fmt(n), f"{fmt(terms)} ({pct(terms, n)})", fmt(st),
                                f"`{most}`, {top}"],
                      "accent": lat.PAPER_ACCENT[g[0]["paper"]] if g[0]["paper"] else "grey"})
    grows.append({"cells": ["all", fmt(len(named)), f"{fmt(n_terms)} ({pct(n_terms, len(named))})",
                            fmt(n_named_steps), ""], "accent": "grey"})
    gh = c.table(X0, y, [("Theorems of", 330), ("Theorems", 100), ("Proof with no step", 150), ("Steps", 90),
                         ("The one with the most steps", lw - 330 - 100 - 150 - 90)], grows, size=S)
    note = [
        f"**{fmt(n_named_steps)} steps in {fmt(len(named))} proofs**, {pct(n_named_steps, steps)} of the "
        "folder's. A compared theorem is short as text: the steps are in what its proof names, and in what "
        "that names. This count follows no such chain.",
        f"**{fmt(n_terms)} of the {fmt(len(named))} have no step.** By the rule that is a proof with no tactic "
        "block, written as a term. What the term names is not read here.",
        f"**The longest of them** has {max(x['steps'] for x in named)} steps; the longest declaration of the "
        f"folder has {longest[0]['steps']}.",
        "**Every one is a declaration of the source** under that name by the rule's naming, at the file and "
        "line where the reader of the other diagrams finds the theorem that proves it: the build checks all "
        f"{fmt(len(named))}.",
    ]
    nh = c.card(X0, y + gh + 28, lw, "Read with care", note, "grey", size=S, tint=False)
    rx = X0 + lw + G
    rw = X1 - rx
    top_named = sorted(named, key=lambda x: (-x["steps"], x["name"]))[:NAMED_N]
    nrows = []
    for x in top_named:
        tops = sorted(x["families"].items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        prop = p.statements[x["name"]]["prop"]
        nrows.append({"cells": [code(x["name"], 50), code(prop.name, 50) if prop else "",
                                linked(source(p, x["file"], x["line"]), code(f"{x['file']}:{x['line']}", 60)),
                                fmt(x["steps"]), ", ".join(f"{k} {fmt(n)}" for k, n in tops)],
                      "accent": lat.PAPER_ACCENT[x["paper"]] if x["paper"] else "grey"})
    th = c.table(rx, y, [("Theorem", 430), ("States", 430), ("File and line", 500), ("Steps", 80),
                         ("Largest families", rw - 430 - 430 - 500 - 80)], nrows, size=S)
    y += max(gh + 28 + nh, th) + 50
    return c
