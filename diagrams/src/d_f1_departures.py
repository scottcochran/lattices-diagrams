"""F1 — Where the Lean statements differ from the papers: docs/departures.md, bullet by bullet, with the
declarations the folder's index gives for each printed number a bullet mentions.

A card is a bullet or a paragraph of the document, quoted whole. Under it stand the items of docs/INDEX.md whose
printed number the bullet writes, each with the declarations of PaperDefs/ and PaperDetails/ the index lists for
it. The build fails if the document's sections are not SECTIONS, if the printed numbers read from a bullet are not
REFERS (each must be the number of exactly one item of the paper's index), if a code run of the document names no
folder, file or declaration (CODE, N_DETAILED), or if the remarks it calls not formalized are not NOT_FORMALIZED
and marked `not stated` by the index."""
import collections
import re

import lat
from cards import band, node
from lat import code, linked, rich
from lib import Canvas

ID, SLUG = "F1", "departures"

W = 3400
G = 48
S = 13.5
NC = 5

# The sections of the document: title -> (bullets, paragraphs).
SECTIONS = {"In all papers": (6, 0), "Paper 1": (5, 0), "Paper 2": (2, 0), "Paper 3": (4, 0), "Paper 4": (3, 0),
            "The machine": (0, 1), "Not formalized": (0, 1)}
# The items of the paper's index whose printed number a bullet writes, by section and bullet, counted from 1, in
# the bullet's order. A number after the word "Section" is a section of the paper and not an item; a bullet
# with no number is not listed.
REFERS = {
    ("Paper 1", 2): ["Corollary 9.9", "Theorem D", "Theorem A"],
    ("Paper 1", 3): ["Corollary 1.5", "Proposition 30.6", "Corollary 38.4", "Theorem 38.5"],
    ("Paper 1", 4): ["Theorem 9.1"],
    ("Paper 2", 1): ["Corollary 9.1"],
    ("Paper 3", 1): ["Theorem A", "Corollary 5.2"],
    ("Paper 3", 2): ["Theorem B", "Theorem 20.1"],
    ("Paper 3", 3): ["Corollary 19.4", "Theorem 20.1"],
    ("Paper 3", 4): ["Definition 21.1"],
    ("Paper 4", 1): ["Theorem 1.2"],
    ("Paper 4", 2): ["Theorem 1.2", "Theorem 1.3", "Corollary 1.4"],
    ("Paper 4", 3): ["Remark 7.17"],
}
# Every code run of the document, with the path of the folder it names; None for the one that is a pattern of
# names. The build fails unless each path is a folder or a file of the checkout.
CODE = {"CryptoDefs/": "CryptoDefs", "PaperDefs/": "PaperDefs", "proof/QLStatement/": "proof/QLStatement",
        "…_detailed": None, "P01/Cases.lean": "PaperDefs/P01/Cases.lean", "PaperDetails/": "PaperDetails",
        "Challenge/Machine.lean": "Challenge/Machine.lean", "proof/QL/Consistency/": "proof/QL/Consistency",
        "INDEX.md": "docs/INDEX.md"}
# The compared propositions of each paper whose name ends in `_detailed`, the forms two bullets speak of.
N_DETAILED = {1: 16, 2: 18, 3: 16, 4: 4}
# The remarks the last paragraph calls not formalized, (paper, item). The index marks each `not stated`.
NOT_FORMALIZED = [(1, "Remark 25.20"), (4, "Remark 6.4")]

_NUMBER = re.compile(r"(?<![\w.^])(\d+\.\d+|(?<=Theorem )[A-Z]|(?<=Theorems )[A-Z])(?![\w^])")


def numbers(text):
    """The printed numbers a bullet writes, in order: `9.9`, and a letter after "Theorem" or "Theorems". A number
    after "Section" is left out."""
    return [m.group(1) for m in _NUMBER.finditer(text) if not text[:m.start()].endswith("Section ")]


def build():
    p = lat.load()
    dep = p.departures()
    got = {t: (len(b), len(r)) for t, b, r in dep}
    if got != SECTIONS or [t for t, _, _ in dep] != list(SECTIONS):
        raise ValueError(f"F1: the sections of docs/departures.md are {got}; the diagram says {SECTIONS}")
    md = p.doc("docs/departures.md")
    runs = sorted(set(re.findall(r"`([^`]+)`", md)))
    if runs != sorted(CODE):
        raise ValueError(f"F1: the code runs of docs/departures.md are {runs}; the diagram says {sorted(CODE)}")
    top = lat.CHECKOUT / lat.FOLDER
    for run, path in CODE.items():
        if path and not (top / path).exists():
            raise ValueError(f"F1: `{run}` of docs/departures.md names {path}, which the folder does not have")
    detailed = {x["n"]: [s for s in p.compared(x["n"]) if s["prop"].last.endswith("_detailed")] for x in p.papers}
    if {n: len(v) for n, v in detailed.items()} != N_DETAILED:
        raise ValueError(f"F1: the compared propositions named `…_detailed` are "
                         f"{({n: len(v) for n, v in detailed.items()})} by paper; the diagram says {N_DETAILED}")
    stray = [s["prop"].name for v in detailed.values() for s in v if p.files[s["prop"].file].library != "PaperDetails"]
    if stray:
        raise ValueError(f"F1: {stray} are named `…_detailed` and are not in PaperDetails; a bullet's line says "
                         "all are")
    index = {x["n"]: {e["item"]: e for e in p.index(x["n"])} for x in p.papers}
    refers = {}
    for title, bullets, _ in dep:
        m = re.fullmatch(r"Paper (\d)", title)
        for i, b in enumerate(bullets, 1):
            nums = numbers(b)
            if not m:
                if nums:
                    raise ValueError(f"F1: a bullet under “{title}” writes the numbers {nums}, of no one paper")
                continue
            by_num = collections.defaultdict(list)
            for item in index[int(m.group(1))]:
                by_num[item.rsplit(" ", 1)[1]].append(item)
            for x in nums:
                if len(by_num[x]) != 1:
                    raise ValueError(f"F1: bullet {i} under “{title}” writes {x}, the number of {by_num[x]} in the "
                                     "index")
            if nums:
                refers[(title, i)] = [by_num[x][0] for x in nums]
    if refers != REFERS:
        raise ValueError(f"F1: the printed numbers of the bullets and REFERS differ: "
                         f"{sorted(k for k in set(refers) | set(REFERS) if refers.get(k) != REFERS.get(k))}")
    last = dep[-1][2][0]
    nf = [(int(n), f"Remark {x}") for x, n in re.findall(r"Remark (\d+\.\d+) of paper (\d)", last)]
    if nf != NOT_FORMALIZED:
        raise ValueError(f"F1: “Not formalized” names {nf}; the diagram says {NOT_FORMALIZED}")
    for n, item in NOT_FORMALIZED:
        if not index[n][item]["note"]:
            raise ValueError(f"F1: docs/INDEX.md does not mark {item} of paper {n} as not stated")
    also = [(n, it) for n in index for it, e in index[n].items() if e["note"] and (n, it) not in NOT_FORMALIZED]
    props = {s["prop"].name for s in p.statements.values() if s["prop"]}
    n_bullets = sum(b for b, _ in SECTIONS.values())
    n_refs = sum(len(v) for v in REFERS.values())

    dsrc = linked(p.doc_url("docs/departures.md"), code(lat.FOLDER + "/docs/departures.md", 60))
    c = Canvas(ID, "Where the Lean statements differ from the papers: the folder's own list, bullet by bullet",
               f"The folder `{lat.FOLDER}/` keeps a list of the differences between its Lean statements and the "
               f"text of the four papers, `docs/departures.md`: {n_bullets} bullets in "
               f"{sum(1 for b, _ in SECTIONS.values() if b)} sections and "
               f"{sum(r for _, r in SECTIONS.values())} paragraphs. This diagram quotes all of it, and under a "
               "bullet that writes a printed number it sets the declarations the folder's index, `docs/INDEX.md`, "
               f"gives for that number: {n_refs} references to {len({(k[0], x) for k, v in REFERS.items() for x in v})} "
               "items. It is the folder's account of itself. **The papers are not read and no Lean was built**: "
               "whether a statement differs from its paper in a way this list does not have, no diagram here can "
               "say.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `docs/departures.md`, whole; "
               "`docs/INDEX.md` for the declarations under a printed number; `README.md` for one paragraph; "
               "`Challenge/` and the `comparator-*.json` for which propositions are compared. Which item a number "
               "in a bullet means is the diagram's reading, by the rule under band 2.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    CW = (WW - (NC - 1) * G) / NC

    def row(cards, y, ncols=NC, width=None):
        w = width or (WW - (ncols - 1) * G) / ncols
        hh = max(node(c, 0, 0, w, draw=False, **kw) for kw in cards)
        for i, kw in enumerate(cards):
            node(c, X0 + i * (w + G), y, w, h=hh, **kw)
        return hh

    def where(title, i):
        return f"{dsrc}, “{title}”, bullet {i}"

    # ---------------------------------------------------------------------------------- band 1: all papers
    title, bullets, _ = dep[0]
    y = band(c, X0, c.y, f"1 · In all papers: {len(bullets)} differences",
             "Each card is a bullet of the section “In all papers”, whole, in italics; its title is the word the "
             "bullet opens with. The line under it is this diagram's: what the folders the bullet names hold, "
             "from diagram R2.")
    lib_of = {(x["name"] if x["src"] == "." else f"{x['src']}/{x['name']}"): x for x in p.libs}

    def folder_line(text):
        out = []
        for run in re.findall(r"`([^`]+)`", text):
            path = CODE[run]
            if path in lib_of:
                fs = p.in_lib(lib_of[path]["name"])
                out.append(f"`{path}`: {len(fs):,} files, {p.code_lines(fs):,} lines of code, "
                           f"{(lib_of[path]['trust'] or 'not marked').lower()} by the lakefile.")
        return out

    cards = []
    for i, b in enumerate(bullets, 1):
        m = re.match(r"\*\*(.+?)\.\*\*\s*(.*)$", b, re.S)
        if not m:
            raise ValueError(f"F1: bullet {i} under “{title}” no longer opens with a word in bold")
        cards.append(dict(name=m.group(1), accent="grey", pill="quoted", formula=[], say=rich(m.group(2)),
                          bullets=folder_line(b), foot=[where(title, i)]))
    y += row(cards, y, 6) + 70

    # ---------------------------------------------------------------------------------- band 2: by paper
    y = band(c, X0, y, "2 · Paper by paper",
             "A row is a paper; a card is a bullet of its section, whole, in italics. **Under a bullet:** each "
             "printed number it writes, as the item of `docs/INDEX.md` with that number, and the declarations of "
             "`PaperDefs/` and `PaperDetails/` the index lists for the item, linked to their lines; first "
             "those that are propositions Comparator compares (diagram R1). The numbers are read by a rule: a "
             "number with a dot, or a letter after “Theorem”, and not after “Section”; each is the number of "
             "exactly one item of the paper's index, or the build stops. That a bullet means that item is this "
             "diagram's reading.")
    for title, bullets, _ in dep[1:5]:
        n = int(title.split()[1])
        acc = lat.PAPER_ACCENT[n]
        paper = next(x for x in p.papers if x["n"] == n)
        cards = []
        for i, b in enumerate(bullets, 1):
            lines = []
            for item in REFERS.get((title, i), []):
                e = index[n][item]
                compared, others = [], []
                for q, ns in e["files"].items():
                    if q.split("/")[0] in ("PaperDefs", "PaperDetails"):
                        for x in ns:
                            d, field = e["found"][(q, x)]
                            (compared if d.name in props else others).append(linked(p.decl_url(d), code(x, 40)))
                cnt = collections.Counter(q.split("/")[0] for q, ns in e["files"].items() for _ in ns)
                lines.append(f"**{item}.** "
                             + ("Compared: " + ", ".join(compared) if compared else "No compared proposition")
                             + (" · other declarations: " + ", ".join(others) if others else "")
                             + f" · and {cnt['S']} names in `proof/QLStatement`, {cnt['Q']} in `proof/QL`")
            for run in re.findall(r"`([^`]+)`", b):
                path = CODE[run]
                if path and path.endswith(".lean"):
                    f = p.files[path[:-5]]
                    lines.append(f"**`{path}`:** {len(f.decls)} declarations, "
                                 f"{sum(1 for d in f.decls if d.name in props)} of them propositions Comparator "
                                 f"compares; {f.code_lines} lines of code.")
            if "`…_detailed`" in b:
                lines.append(f"**`…_detailed`:** {N_DETAILED[n]} compared propositions of paper {n} have a name "
                             "that ends so, all in `PaperDetails`.")
            cards.append(dict(name=f"Paper {n}, difference {i}", accent=acc, pill="quoted", formula=[],
                              say=rich(b), bullets=lines, foot=[where(title, i)]))
        c.text(X0, y + 16, f"Paper {n}: {lat.plain(paper['title'])}", 16, acc, bold=True)
        y += 30 + row(cards, y + 30) + 44
    y += 26

    # ---------------------------------------------------------------------------------- band 3: the rest
    y = band(c, X0, y, "3 · The machine, and what is not formalized",
             "The document's last two sections are a paragraph each, quoted whole, with the README's paragraph on "
             "the same matter. The lines under each are this diagram's.")
    machine = dep[5][2][0]
    n_machine = len(p.compared(tier="machine"))
    cons = [q for q in p.files if q.startswith(CODE["proof/QL/Consistency/"] + "/")]
    readme = lat.paragraphs(p.readme_section("Not formalized, or formalized weaker than printed"))
    if len(readme) != 1 or "Two remarks, one heuristic and one with open questions, are not formalized" not in readme[0]:
        raise ValueError("F1: README.md's section “Not formalized, or formalized weaker than printed” is no longer "
                         "one paragraph with its sentence on two remarks")
    qw = (WW - 3 * G) / 4
    cards = [
        dict(name="The machine", accent="teal", pill="quoted", formula=[], say=rich(machine),
             bullets=[f"`Challenge/Machine.lean` states {n_machine} theorems with `sorry`, the {n_machine} "
                      "theorems on the machine that diagram R1 counts.",
                      f"`proof/QL/Consistency` holds {len(cons)} Lean files, {p.code_lines(cons):,} lines of code. "
                      "They are proofs, in a library the lakefile marks untrusted; what they prove is not among "
                      "the compared theorems unless a Challenge file states it."],
             foot=[f"{dsrc}, “The machine”"]),
        dict(name="Not formalized", accent="amber", pill="quoted", formula=[], say=rich(last),
             bullets=[f"**{item} of paper {n}:** the index says “{index[n][item]['note']}”"
                      + (", and lists all the same "
                         + ", ".join(f"`{x}` in `{q}`" for q, xs in index[n][item]["files"].items() for x in xs)
                         if index[n][item]["files"] else "") + "." for n, item in NOT_FORMALIZED]
             + ["**Marked “not stated” by the index and not named here:** "
                + ", ".join(f"{it} of paper {n}" for n, it in also)
                + ". They are tables; the paragraph speaks of remarks, outlines and comparisons."],
             foot=[f"{dsrc}, “Not formalized”"]),
        dict(name="The README, on the same", accent="amber", pill="quoted", formula=[], say=rich(readme[0]),
             bullets=[], foot=[f"{linked(p.doc_url('README.md'), code(lat.FOLDER + '/README.md'))}, “Not "
                               "formalized, or formalized weaker than printed”"]),
    ]
    own = [
        f"**Checked at build time:** that the document has these {len(SECTIONS)} sections with these bullets; "
        f"that each of its {len(CODE)} code runs names a folder or a file the folder has, or is the pattern "
        "`…_detailed`, which names compared propositions of every paper; that each printed number in a bullet is "
        "the number of exactly one item of the paper's index; that the two remarks called not formalized are "
        "marked “not stated” by the index.",
        "**Not checked:** that a difference is as the bullet describes it, that the list is complete, or "
        "anything against a paper. A bullet is prose; this diagram finds the declarations it speaks of and does "
        "not read them for the difference.",
        f"**{n_bullets - len(REFERS) - len(dep[0][1])} bullets of the papers' sections write no printed "
        "number**, and stand without declarations: the diagram does not guess which statements they mean.",
    ]
    hh = max([node(c, 0, 0, qw, draw=False, **kw) for kw in cards]
             + [c.card(0, 0, qw, "Read: this diagram", own, draw=False, size=S)])
    for i, kw in enumerate(cards):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    c.card(X0 + 3 * (qw + G), y, qw, "Read: this diagram", own, "red", h=hh, size=S)
    return c
