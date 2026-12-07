"""R7 — The machine: the 13 files of CryptoDefs/ and ConsistencyDefs/ that define it and the textbook notions, the
`import` lines among them, and the 63 theorems of Challenge/Machine.lean that tie the two.

The papers' statements count steps of a machine that the folder defines itself (CryptoDefs/). Challenge/Machine.lean
states, with `sorry`, that this machine computes what Turing machines and uniform circuits compute; the notions it
is held against are in ConsistencyDefs/. This diagram draws a card for a file, an arrow for an `import` line, a row
of a table for a heading of a file and for a theorem. Everything is read at build time (lat.py); the records below
are what the files are expected to give."""
import collections
import re

import lat
from cards import arrows as draw_arrows
from cards import band, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "R7", "machine"

W = 3400
G = 64
S = 13.5
VG = 110                  # between two rows of the files: the lane the arrows turn in
NC = 4

FOLDERS = ["CryptoDefs", "ConsistencyDefs"]       # the files of these two, and the one below
FILE = "Challenge/Machine"
NS = "Crypto.Complexity."                         # the namespace of all but one theorem; the table leaves it out

# The 14 files: where each is drawn, (row, first column, columns) in a grid of four columns. The diagram's own. A
# file stands below every file it imports.
PLACE = {
    "CryptoDefs/Blocks": (0, 0, 2), "CryptoDefs/Probability": (0, 2, 2),
    "CryptoDefs/Foundations": (1, 0, 4),
    "CryptoDefs/Problem": (2, 0, 3), "ConsistencyDefs/Guests": (2, 3, 1),
    "CryptoDefs/Complexity": (3, 0, 2), "CryptoDefs/HostProgram": (3, 2, 2),
    "CryptoDefs/Notions": (4, 0, 4),
    "ConsistencyDefs/Turing": (5, 0, 2), "ConsistencyDefs/Strings": (5, 2, 2),
    "ConsistencyDefs/Circuits": (6, 0, 2), "ConsistencyDefs/Problems": (6, 2, 2),
    "ConsistencyDefs/Classes": (7, 2, 2),
    "Challenge/Machine": (8, 0, 4),
}
# The `import` lines among the 14 files, (imported, importer). Exact: each is a line of the importer.
EXPECTED = [
    ("ConsistencyDefs/Circuits", "Challenge/Machine"), ("ConsistencyDefs/Classes", "Challenge/Machine"),
    ("ConsistencyDefs/Guests", "Challenge/Machine"), ("ConsistencyDefs/Problems", "ConsistencyDefs/Classes"),
    ("ConsistencyDefs/Strings", "Challenge/Machine"), ("ConsistencyDefs/Strings", "ConsistencyDefs/Circuits"),
    ("ConsistencyDefs/Strings", "ConsistencyDefs/Problems"), ("ConsistencyDefs/Turing", "Challenge/Machine"),
    ("ConsistencyDefs/Turing", "ConsistencyDefs/Circuits"), ("CryptoDefs/Blocks", "CryptoDefs/Foundations"),
    ("CryptoDefs/Complexity", "CryptoDefs/Notions"), ("CryptoDefs/Foundations", "ConsistencyDefs/Guests"),
    ("CryptoDefs/Foundations", "CryptoDefs/Problem"), ("CryptoDefs/HostProgram", "CryptoDefs/Notions"),
    ("CryptoDefs/Notions", "Challenge/Machine"), ("CryptoDefs/Notions", "ConsistencyDefs/Strings"),
    ("CryptoDefs/Notions", "ConsistencyDefs/Turing"), ("CryptoDefs/Probability", "CryptoDefs/Problem"),
    ("CryptoDefs/Problem", "CryptoDefs/Complexity"), ("CryptoDefs/Problem", "CryptoDefs/HostProgram"),
]
# For each file: its declarations, and the modules of Mathlib and other packages it imports. None imports a file
# of the folder that is not one of the 14.
COUNTS = {
    "Challenge/Machine": (63, 1),
    "ConsistencyDefs/Circuits": (16, 1), "ConsistencyDefs/Classes": (13, 0), "ConsistencyDefs/Guests": (2, 0),
    "ConsistencyDefs/Problems": (7, 1), "ConsistencyDefs/Strings": (8, 0), "ConsistencyDefs/Turing": (6, 2),
    "CryptoDefs/Blocks": (4, 1), "CryptoDefs/Complexity": (2, 0), "CryptoDefs/Foundations": (98, 6),
    "CryptoDefs/HostProgram": (6, 0), "CryptoDefs/Notions": (3, 0), "CryptoDefs/Probability": (4, 2),
    "CryptoDefs/Problem": (17, 1),
}
# The declarations of the 13 files of the two folders, by keyword: no theorem among them.
KINDS = {"abbrev": 28, "def": 123, "inductive": 13, "structure": 22}
# The headings of level 2 of Challenge/Machine.lean, in its order, each with its headings of level 3 and the
# theorems under each; "" where the theorems stand under the heading of level 2 itself.
SECTIONS = {
    "The machine computes the functions that Turing machines compute": {
        "A Turing machine follows a classical program without oracles, for any time and space": 2,
        "Polynomial time and space": 4},
    "The classes of the machine are those of Turing machines and circuits": {
        "Against Turing machines and circuits": 9, "The error does not matter": 2, "Inclusions": 4},
    "The classes relative to a language": {
        "The two forms": 4, "An oracle from the class does not help": 5, "The same as unions": 5,
        "Complements": 5, "The oracle is of use": 5},
    "Uniform families of circuits follow programs without oracles": {"": 5},
    "The meters of the machine, and what a host can do to its guest": {
        "Space, depth and weight": 6, "Calls; what a bound on time or space gives": 4,
        "A host cannot interrupt its guest": 2, "A host program at work": 1},
}
# The file that holds the theorems of the same names, for each heading of level 2: one file for each.
WHERE = {
    "The machine computes the functions that Turing machines compute": "proof/CryptoConsistency/Theorems/Functions",
    "The classes of the machine are those of Turing machines and circuits":
        "proof/CryptoConsistency/Theorems/Classes",
    "The classes relative to a language": "proof/CryptoConsistency/Theorems/Oracles",
    "Uniform families of circuits follow programs without oracles": "proof/CryptoConsistency/Theorems/Circuits",
    "The meters of the machine, and what a host can do to its guest": "proof/CryptoConsistency/Theorems/Resources",
}
# How many declarations of each of the 13 files the text of the theorems under a heading of level 2 names, as
# lat.Proof.named_in reads the names: heading -> file -> count. Read against the file by eye, 2026.12.06, theorem
# by theorem: each name the reader gives is a declaration the theorem writes. What it does not give is N_DOTTED's.
NAMED = {
    "The machine computes the functions that Turing machines compute": {
        "ConsistencyDefs/Strings": 4, "ConsistencyDefs/Turing": 3, "CryptoDefs/Foundations": 6,
        "CryptoDefs/Notions": 2, "CryptoDefs/Problem": 1},
    "The classes of the machine are those of Turing machines and circuits": {
        "ConsistencyDefs/Circuits": 1, "ConsistencyDefs/Classes": 7, "ConsistencyDefs/Problems": 2,
        "ConsistencyDefs/Strings": 3, "ConsistencyDefs/Turing": 3, "CryptoDefs/Foundations": 1,
        "CryptoDefs/Notions": 1, "CryptoDefs/Problem": 1},
    "The classes relative to a language": {
        "ConsistencyDefs/Classes": 6, "ConsistencyDefs/Problems": 4, "ConsistencyDefs/Strings": 1,
        "CryptoDefs/Foundations": 6, "CryptoDefs/Notions": 1, "CryptoDefs/Problem": 1},
    "Uniform families of circuits follow programs without oracles": {
        "ConsistencyDefs/Circuits": 3, "ConsistencyDefs/Strings": 1, "CryptoDefs/Foundations": 3,
        "CryptoDefs/Notions": 1, "CryptoDefs/Problem": 1},
    "The meters of the machine, and what a host can do to its guest": {
        "ConsistencyDefs/Guests": 1, "CryptoDefs/Complexity": 1, "CryptoDefs/Foundations": 14,
        "CryptoDefs/HostProgram": 2, "CryptoDefs/Notions": 1, "CryptoDefs/Problem": 3},
}
# The theorems that write a name after a dot that follows no name (`.empty`, `(C n).size`), which the reader does
# not read: lines 56 (`.empty`) to 353 (`.compute`) of Challenge/Machine.lean.
N_DOTTED = 29
# Sentences of the folder's documents that the diagram's own sentences rest on: each must still be there.
SAID = {
    "README.md": "The machine defines the standard P, BPP, PSPACE and BQP; simulations, oracles, resources: 63 "
                 "theorems",
    "Challenge/Machine": "The imported files hold definitions only: those of `CryptoDefs/` and `ConsistencyDefs/`.",
    "Solution/Machine": "this file imports the theorems of the same names and adds nothing of its own.",
}


def build():
    p = lat.load()
    two = [k for k in p.files if "/" in k and k.split("/")[0] in FOLDERS]
    if set(two) | {FILE} != set(PLACE):
        raise ValueError(f"R7: the files of {FOLDERS} are {sorted(two)}; PLACE has {sorted(PLACE)}")
    # each library has a root file beside its folder: it imports the folder's files and declares nothing
    for f in FOLDERS:
        root = p.files[f]
        if root.decls or sorted(root.imports) != sorted(k for k in two if k.startswith(f + "/")) or root.outside \
                or any(f in x.imports for x in p.files.values()):
            raise ValueError(f"R7: {f}.lean no longer imports the files of {f}/ and nothing else, declares "
                             "something, or is imported by a file; the header of band 2 says otherwise")
    order = sorted(PLACE, key=lambda k: PLACE[k][:2])
    files = {k: p.files[k] for k in order}
    ch = files[FILE]

    def base(k):
        return k.rsplit("/", 1)[-1]

    def short(name):
        return name[len(NS):] if name.startswith(NS) else name

    def lib_of(k):
        return k.split("/")[0]

    # ---------------------------------------------------------------------------------- what the files hold
    imports = sorted((a, b) for b in order for a in files[b].imports if a in PLACE)
    if imports != sorted(EXPECTED):
        raise ValueError(f"R7: the import lines among the 14 files and EXPECTED differ: "
                         f"{sorted(set(imports) ^ set(EXPECTED))}")
    beyond = {b: [a for a in files[b].imports if a not in PLACE] for b in order}
    if any(beyond.values()):
        raise ValueError(f"R7: a file imports a file of the folder that is not one of the 14: {beyond}")
    for a, b in EXPECTED:
        if PLACE[a][0] >= PLACE[b][0]:
            raise ValueError(f"R7: PLACE draws {a} in row {PLACE[a][0]}, not above {b}, which imports it")
    counts = {k: (len(f.decls), len(f.outside)) for k, f in sorted(files.items())}
    if counts != COUNTS:
        raise ValueError(f"R7: the 14 files have (declarations, modules of other packages) {counts}; the diagram "
                         f"says {COUNTS}")
    kinds = dict(sorted(collections.Counter(d.kind for k in two for d in files[k].decls).items()))
    if kinds != KINDS:
        raise ValueError(f"R7: the declarations of {FOLDERS} are, by keyword, {kinds}; the diagram says {KINDS}")
    if set(KINDS) & {"theorem", "lemma", "axiom"}:
        raise ValueError(f"R7: a file of {FOLDERS} declares a theorem, a lemma or an axiom; the head of "
                         f"{FILE}.lean and the subtitle say they hold definitions only")
    main = p.compared(None, "machine")
    cfgs = {q["file"]: q for q in p.configs}
    cfg = cfgs[main[0]["config"]]
    if [s["challenge"] for s in main] != ch.decls or any(s["config"] != cfg["file"] for s in main):
        raise ValueError(f"R7: the theorems on the machine are not the declarations of {FILE}.lean, in its order, "
                         "under one configuration")
    for name, text in SAID.items():
        where = p.readme if name == "README.md" else " ".join(p.files[name].head.split())
        if text not in where:
            raise ValueError(f"R7: {name} no longer says {text!r}")
    row = next(x for x in p.formalized if x["what"] == SAID["README.md"])
    said_n = int(re.search(r": (\d+) theorems$", row["what"]).group(1))
    if said_n != len(main) or lat.codes(row["where"]) != [FILE + ".lean"]:
        raise ValueError(f"R7: README.md counts {said_n} theorems in {row['where']}; {FILE}.lean has {len(main)}")
    sections, where, named, per = {}, {}, {}, {}
    for s in main:
        d = s["challenge"]
        u = ch.under(d)
        if len(u) < 2:
            raise ValueError(f"R7: {d.name} stands under no heading of level 2 of {FILE}.lean")
        sub = sections.setdefault(u[1], {})
        sub[u[2] if len(u) > 2 else ""] = sub.get(u[2] if len(u) > 2 else "", 0) + 1
        where.setdefault(u[1], set()).add(s["proof"].file)
        mine = collections.defaultdict(set)
        for n in p.named_in(d):
            for x in p.by_name[n]:
                mine[x.file].add(n)
        if not mine or set(mine) - set(two):
            raise ValueError(f"R7: {d.name} names declarations of {sorted(mine)}; the header of band 4 says that "
                             "every theorem names one of the 13 files and none of another file of the folder")
        per[d.name] = {a: len(v) for a, v in sorted(mine.items())}
        for a, v in mine.items():
            named.setdefault(u[1], {}).setdefault(a, set()).update(v)
    if sections != SECTIONS or list(sections) != list(SECTIONS):
        raise ValueError(f"R7: the theorems stand under the headings {sections}; the diagram says {SECTIONS}")
    if any(len(v) != 1 for v in where.values()) or {k: min(v) for k, v in where.items()} != WHERE:
        raise ValueError(f"R7: the theorems of the same names are in {where}; the diagram says {WHERE}, one file "
                         "for each heading")
    n_reached = {a: len(set().union(*(vs.get(a, set()) for vs in named.values())))
                 for a in sorted({a for vs in named.values() for a in vs})}
    named = {k: {a: len(v) for a, v in sorted(vs.items())} for k, vs in named.items()}
    if named != NAMED:
        raise ValueError(f"R7: the names the reader finds, heading by heading, are {named}; the diagram says "
                         f"{NAMED}")
    dotted = [s["challenge"].name for s in main if p.after_dot(s["challenge"])]
    if len(dotted) != N_DOTTED:
        raise ValueError(f"R7: {len(dotted)} theorems of {FILE}.lean write a name after a dot that follows no "
                         f"name; the diagram says {N_DOTTED}. Read them again by eye")
    sol = p.files[cfg["solution"]]
    n_two = sum(COUNTS[k][0] for k in two)
    by_lib = {f: sum(COUNTS[k][0] for k in two if lib_of(k) == f) for f in FOLDERS}
    n_files = {f: sum(1 for k in two if lib_of(k) == f) for f in FOLDERS}
    lib_said = {x["name"]: x["said"] for x in p.libs}
    unnamed_files = [k for k in order if k in two and k not in n_reached]

    def names(ks):
        ks = [f"`{base(k)}.lean`" for k in ks]
        return ", ".join(ks[:-1]) + (" and " if len(ks) > 1 else "") + ks[-1]

    c = Canvas(ID, f"The machine: the {len(two)} files that define it and the textbook notions, and the "
               f"{len(main)} theorems that hold one against the other",
               f"The statements of the four papers count steps of a machine that the folder `{lat.FOLDER}/` defines "
               f"itself: `CryptoDefs/`, {n_files['CryptoDefs']} files with {by_lib['CryptoDefs']} declarations. "
               f"`ConsistencyDefs/`, {n_files['ConsistencyDefs']} files with {by_lib['ConsistencyDefs']}, defines "
               "Turing machines, circuits and complexity classes, and "
               f"`{FILE}.lean` states {len(main)} theorems on the two, each with `sorry` in place of its proof, for "
               f"the tool Comparator; the theorems of the same names are in {len(set(WHERE.values()))} files of "
               "`proof/CryptoConsistency/Theorems/`. None of the "
               f"{len(two)} files declares a theorem: {n_two} declarations, all definitions, structures and "
               "inductive types. This diagram has a card for a file, an arrow for an `import` line, and a row of a "
               "table for a heading of a file and for a theorem. **No Lean was built** for this diagram and "
               "Comparator was not run: a row says what is stated and where a theorem of the same name stands, not "
               "that it is proved. The docstrings and headings are the files' own account of what is defined and "
               "stated.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: the files of `CryptoDefs/` and "
               f"`ConsistencyDefs/` and `{FILE}.lean` for the cards, the `import` lines, the headings and the "
               f"theorems; `{cfg['file']}`, `{cfg['solution']}.lean` and the files of `proof/CryptoConsistency/` for "
               "the chain of a theorem; `README.md`, `lakefile.toml` and `docs/departures.md` for band 1. The placing "
               "and the colours are the diagram's own; the counts of names in bands 4 and 5 are a reading of the "
               "text, as their headers say.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    def at(d, short_=True):
        name = d.file.rsplit("/", 1)[-1] if short_ else d.file
        return linked(p.decl_url(d), code(f"{name}.lean:{d.line}", 60))

    def src(k):
        return linked(p.file_url(k), code(k + ".lean", 70))

    def doc(name, shown=None):
        return linked(p.doc_url(name), code(shown or f"{lat.FOLDER}/{name}", 60))

    # ---------------------------------------------------------------------------------- band 1: the documents
    y = band(c, X0, c.y, "1 · What the folder's documents say of the machine",
             "Four cards of quotations, each whole: the README's rows on these folders; the comments of "
             "`lakefile.toml` above the two libraries and the two that hold the proofs, with the comments of the "
             "two libraries' root files; the paragraph “The machine” "
             f"of `docs/departures.md` with the bullet on time; and the heads of `{FILE}.lean` and of "
             f"`{cfg['solution']}.lean`.")
    dep = {t: (b, r) for t, b, r in p.departures()}
    if "The machine" not in dep or len(dep["The machine"][1]) != 1:
        raise ValueError("R7: docs/departures.md no longer has one paragraph under “The machine”")
    time = [b for b in dep.get("In all papers", ([], []))[0] if b.startswith("**Time.**")]
    if len(time) != 1 or "CryptoDefs/" not in time[0]:
        raise ValueError("R7: docs/departures.md no longer has the bullet “Time.” on the machine of CryptoDefs/")
    lay = ["`CryptoDefs/`", "`ConsistencyDefs/`", "`proof/Crypto/`", "`proof/CryptoConsistency/`"]
    lay_rows = {cell: text for cell, text in p.layout}
    if any(k not in lay_rows for k in lay):
        raise ValueError(f"R7: README.md, “How the files are laid out”, no longer has a row for each of {lay}")
    libs4 = ["CryptoDefs", "ConsistencyDefs", "Crypto", "CryptoConsistency"]
    qw = (WW - 3 * G) / 4
    quoted = [
        dict(name="The README", accent="grey", pill="quoted", formula=[],
             bullets=[f"**What is formalized:** {rich(row['what'])}. **Where:** {rich(row['where'])}. **Checked "
                      f"by:** {rich(row['by'])}."]
             + [f"{rich(k)}: {rich(lay_rows[k])}" for k in lay],
             foot=[f"{doc('README.md')}, the tables “What is formalized” and “How the files are laid out”"]),
        dict(name="The lakefile's comments", accent="grey", pill="quoted", formula=[],
             bullets=[f"`{k}`: {rich(lib_said[k])}" for k in libs4]
             + [f"{src(f)}, the library's root file: {rich(' '.join(p.files[f].head.split()))}" for f in FOLDERS],
             foot=[f"{doc('lakefile.toml')}, the comment above each library's table, and the comment of each of "
                   "the two root files. Diagram R2 sets the lakefile's comments beside the `import` lines."]),
        dict(name="Where the machine differs from the papers' model", accent="amber", pill="quoted", formula=[],
             say=rich(dep["The machine"][1][0]), bullets=[rich(time[0])],
             foot=[f"{doc('docs/departures.md')}, the section “The machine”, whole, and the first bullet of “In all "
                   "papers”"]),
        dict(name="The heads of the two files Comparator is given", accent=lat.LIB_ACCENT["Challenge"],
             pill="quoted", formula=[],
             bullets=[f"{src(FILE)}: “{rich(ch.title)}”. {rich(' '.join(ch.paragraphs()[0].split()))}",
                      f"{src(cfg['solution'])}: {rich(' '.join(sol.head.split()))}",
                      f"**The diagram's own:** `{cfg['solution']}.lean` has one `import` line, for "
                      + ", ".join(f"`{a}.lean`" for a in sol.imports)
                      + f", and `{cfg['file']}` names the {len(cfg['names'])} theorems in the order of "
                      f"`{FILE}.lean`."],
             foot=[f"{src(FILE)}, {src(cfg['solution'])}; {doc(cfg['file'])}"]),
    ]
    hh = max(node(c, 0, 0, qw, draw=False, **kw) for kw in quoted)
    for i, kw in enumerate(quoted):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the files
    accent = {k: lat.LIB_ACCENT[lib_of(k)] for k in order}
    direct = [a for a, b in EXPECTED if b == FILE]
    indirect = [k for k in order if k != FILE and k not in direct]
    y = band(c, X0, y, f"2 · The 14 files, and the {len(EXPECTED)} `import` lines among them",
             "A card is a file: the opening paragraph of the comment at its head, quoted in italics, after its title "
             "where the comment has a `# ` line (the files of `CryptoDefs/` have none); then what the reader counts "
             "in it. **An arrow from A to B** says that B has the line `import A`; these are exact, read from the "
             "`import` lines and not from the text of declarations. A file stands below every file it imports. "
             f"`{base(FILE)}.lean` imports {names(direct)} and reaches the other {len(indirect)} through them. No "
             "file of `CryptoDefs/` imports one of `ConsistencyDefs/`, and none of the 14 imports any other file of "
             "the folder. **Not drawn:** the root files `CryptoDefs.lean` and `ConsistencyDefs.lean`, each of which "
             "imports every file of its folder, declares nothing and is imported by no file.")
    if any(lib_of(a) == "ConsistencyDefs" and lib_of(b) == "CryptoDefs" for a, b in EXPECTED):
        raise ValueError("R7: a file of CryptoDefs/ imports one of ConsistencyDefs/; the header of band 2 says "
                         "none does")
    y += c.legend(X0, y, [("box", lat.LIB_ACCENT[f], f"a file of `{f}/`") for f in FOLDERS]
                  + [("box", lat.LIB_ACCENT["Challenge"], f"`{FILE}.lean`"),
                     ("arrow", "muted", "A → B: B has the line `import A` (the arrow takes A's colour)")],
                  title="Legend") + 26 + 40
    CW = (WW - (NC - 1) * G) / NC

    def colx(i):
        return X0 + i * (CW + G)

    def wid(k):
        return PLACE[k][2] * CW + (PLACE[k][2] - 1) * G

    cards = {}
    for k in order:
        f = files[k]
        n, n_out = COUNTS[k]
        kd = collections.Counter(d.kind for d in f.decls)
        paras = f.paragraphs()
        opening = " ".join(paras[0].split()) if paras else None
        say = " ".join(x for x in [f"{rich(f.title)}." if f.title else None,
                                   rich(opening) if opening else None] if x) or None
        heads = [t for _, lv, t in f.headings() if lv > 1]
        ins = [a for a, b in EXPECTED if b == k]
        bullets = [
            f"**{n} declarations** in {f.n_lines} lines, {f.code_lines} of them code: "
            + ", ".join(f"{m} `{w}`" for w, m in sorted(kd.items(), key=lambda t: (-t[1], t[0])))
            + (f", under {len(heads)} heading{'s' if len(heads) > 1 else ''} below the title; band 3 lists them."
               if heads and k != FILE else
               f", under {len(SECTIONS)} headings and {sum(len(v) - ('' in v) for v in SECTIONS.values())} below "
               "them; band 4 lists them." if k == FILE else ", under no heading."),
            "**Imports** " + (", ".join(f"`{base(a)}`" for a in ins) if ins else "none of the 14")
            + (f"; and {n_out} module{'s' if n_out > 1 else ''} of other packages." if n_out
               else "; no module of another package."),
        ]
        if k != FILE:
            bullets.append(
                f"**Named in the theorems:** {n_reached[k]} of its {n} declarations are written in the text of a "
                f"theorem of `{base(FILE)}.lean`, as the reader reads the names." if k in n_reached else
                f"**Named in the theorems:** none of its {n} declarations is written in the text of a theorem of "
                f"`{base(FILE)}.lean`; it is used through the files that import it.")
        cards[k] = dict(name=k + ".lean", accent=accent[k], formula=[], say=say, bullets=bullets,
                        pill=f"{n} theorems" if k == FILE else "definitions",
                        title_mono=True, anchor=k.replace("/", "."),
                        foot=[f"**Lean** {src(k)}" + ("" if f.title or k == FILE else " · no title line")
                              + (" · its head is quoted in band 1" if k == FILE else "")])
    byrow = collections.defaultdict(list)
    for k, (r, _, _) in PLACE.items():
        byrow[r].append(k)
    pos, rowof = {}, {}
    for r in sorted(byrow):
        ks = sorted(byrow[r], key=lambda k: PLACE[k][1])
        hh = max(node(c, 0, 0, wid(k), draw=False, **cards[k]) for k in ks)
        for k in ks:
            node(c, colx(PLACE[k][1]), y, wid(k), h=hh, **cards[k])
            pos[k], rowof[k] = (colx(PLACE[k][1]), y, wid(k), hh), r
        y += hh + (VG if r < max(byrow) else 0)
    rank = {k: i for i, k in enumerate(order)}
    draw_arrows(c, pos, rowof, sorted(EXPECTED, key=lambda e: (rank[e[0]], rank[e[1]])),
                lambda a: accent[a], VG, G, X0, X1, NC, colx)
    y += 80

    # ---------------------------------------------------------------------------------- band 3: the headings
    y = band(c, X0, y, f"3 · The {len(two)} files of definitions, heading by heading",
             f"Every heading of the {len(two)} files below its title, quoted whole, with the declarations that stand "
             "under it, each linked to its line. The headings of `CryptoDefs/` are sentences: they say what the "
             "machine has and what it leaves out. A row whose first cell is in parentheses is the diagram's: the "
             "declarations above a file's first heading. The declarations are in two columns: those that the text "
             f"of a theorem of `{base(FILE)}.lean` names, as the reader reads the names, and the others.")
    reached_names = set()
    for s in main:
        reached_names |= set(p.named_in(s["challenge"]))
    hrows, n_heads = [], 0
    for k in order:
        if k == FILE:
            continue
        f = files[k]
        groups = {}
        for d in f.decls:
            u = tuple(f.under(d)[1 if f.title else 0:])
            groups.setdefault(u, []).append(d)
        hs = [(ln, lv, t) for ln, lv, t in f.headings() if lv > 1]
        n_heads += len(hs)
        hrows.append({"group": f"`{k}.lean` · {len(f.decls)} declarations, {len(hs)} "
                               f"heading{'' if len(hs) == 1 else 's'}", "accent": accent[k]})
        line_of = {t: ln for ln, lv, t in hs}
        for u, ds in groups.items():
            label = " · ".join(rich(t) for t in u) if u else "(above the first heading)" if hs else "(no heading)"
            at_ = linked(p.file_url(k, line_of[u[-1]]), code(f"{base(k)}.lean:{line_of[u[-1]]}", 60)) if u else ""
            cells = [", ".join(linked(p.decl_url(d), code(d.name.removeprefix("Crypto.").removeprefix("Complexity."),
                                                          60)) for d in ds if (d.name in reached_names) == yes)
                     for yes in (True, False)]
            hrows.append({"cells": [label, at_, str(len(ds))] + cells, "accent": accent[k]})
        empty = [t for _, _, t in hs if not any(u and u[-1] == t for u in groups)]
        for t in empty:
            hrows.append({"cells": [rich(t), linked(p.file_url(k, line_of[t]),
                                                    code(f"{base(k)}.lean:{line_of[t]}", 60)), "0",
                                    "", "a heading with headings below it and no declaration of its own"],
                          "accent": accent[k]})
    hw = [900, 220, 130, 640, 0]
    hw[4] = WW - sum(hw)
    y += c.table(X0, y, [("Heading, quoted", hw[0]), ("At", hw[1]), ("Declarations", hw[2]),
                         ("Those a theorem names, without `Crypto.` and `Complexity.`", hw[3]),
                         ("The others", hw[4])], hrows, size=S) + 80

    # ---------------------------------------------------------------------------------- band 4: the theorems
    def prose(line):
        """The text of a module comment after its heading: what follows the first blank line, to the `-/`."""
        out, i = [], line - 1
        while "-/" not in ch.raw[i]:
            i += 1
            out.append(ch.raw[i])
        text = "\n".join(out)
        return " ".join(re.sub(r"\s*-/\s*$", "", text.split("\n\n", 1)[1]).split()) if "\n\n" in text else ""

    line_of = {(lv, t): ln for ln, lv, t in ch.headings()}
    y = band(c, X0, y, f"4 · The {len(main)} theorems of `{FILE}.lean`, heading by heading",
             f"Every declaration of the file is a theorem that ends `:= by sorry`, and `{cfg['file']}` names them "
             "all, in the file's order. A row has the heading of level 3 the theorem stands under, with the "
             "sentence the file writes after that heading where it writes one, in quotation marks; the theorem's "
             "docstring; how many declarations of which of the 13 files its text names; and the line of the theorem "
             "of the same name in the proofs. **The theorems under one heading of level 2 are proved in one file** "
             "of `proof/CryptoConsistency/Theorems/`, a different file for each. Every theorem names a declaration "
             f"of the 13 files and none of another file of the folder; {names(unnamed_files)} are named by none. The "
             "names are a reading of the text of the theorem, not Lean's resolution. **They were read against the "
             "file by eye, theorem by theorem, on 2026.12.06:** each name counted is a declaration the theorem "
             f"writes. **A count can be short.** {len(dotted)} of the {len(main)} theorems write a name after a dot "
             "that follows no name, as `.empty` or `(C n).size`, which Lean resolves from a type and this diagram "
             "does not read; a name after a variable the text binds without a type, as `r.cost`, is not read "
             "either, nor is a name in a `variable` line above a theorem, a constructor or a field. The names of "
             "Mathlib, such as `Language`, are not read.")
    tw = [450, 230, 520, 0, 470, 250]
    tw[3] = WW - sum(tw)
    rows, hue = [], ["blue", "violet", "pink", "green", "brown"]
    if len(hue) < len(SECTIONS):
        raise ValueError("R7: more headings of level 2 than the table of band 4 has colours for")
    for i, (h2, subs) in enumerate(SECTIONS.items()):
        more = prose(line_of[(2, h2)])
        rows.append({"group": f"{rich(h2)} · {sum(subs.values())} theorems, proved in `{WHERE[h2]}.lean`"
                              + (f" · the file adds: “{rich(more)}”" if more else ""), "accent": hue[i]})
        for s in main:
            d = s["challenge"]
            u = ch.under(d)
            if u[1] != h2:
                continue
            h3 = u[2] if len(u) > 2 else ""
            more3 = prose(line_of[(3, h3)]) if h3 else ""
            docs = [rich(t) for t in paragraphs(d.doc)] if d.doc else []
            rows.append({"cells": [
                f"`{short(d.name)}`", f"{at(d)}, {cfg['names'].index(s['name']) + 1}",
                rich(h3) + (f" “{rich(more3)}”" if more3 else ""),
                abridge(" ".join(docs), 420) if docs else "",
                ", ".join(f"`{base(a)}` {m}" for a, m in per[d.name].items()), at(s["proof"])],
                "accent": hue[i]})
    y += c.table(X0, y, [(f"Theorem, without `{NS}`", tw[0]), ("Stated with `sorry` at, and its number", tw[1]),
                         ("Under the heading", tw[2]), ("Its docstring", tw[3]),
                         ("Declarations its text names, by file", tw[4]), ("Proved at", tw[5])], rows, size=S) + 80

    # ---------------------------------------------------------------------------------- band 5: the names
    y = band(c, X0, y, "5 · What the theorems name, heading by heading",
             "Left: for each heading of level 2, how many declarations of each of the 13 files the text of its "
             "theorems names; a declaration is counted once under a heading however many theorems write it. The "
             f"last row counts each declaration once: {sum(n_reached.values())} of the {n_two} are written in the "
             "text of a theorem. The others are reached, if at all, through the definitions that are; this diagram "
             "does not follow a name into a definition. An empty cell is none. The first "
             f"{sum(1 for k in n_reached if lib_of(k) == 'CryptoDefs')} columns of files are of `CryptoDefs/`, the "
             f"other {sum(1 for k in n_reached if lib_of(k) == 'ConsistencyDefs')} of `ConsistencyDefs/`.")
    cols = [k for k in sorted(two, key=lambda k: (FOLDERS.index(lib_of(k)), k)) if k in n_reached]
    nrows = []
    for i, (h2, vs) in enumerate(NAMED.items()):
        nrows.append({"cells": [rich(h2), str(sum(SECTIONS[h2].values()))]
                      + [str(vs[k]) if k in vs else "" for k in cols] + [str(sum(vs.values()))], "accent": hue[i]})
    nrows.append([f"**All {len(main)} theorems**, of the file's declarations", str(len(main))]
                 + [f"{n_reached[k]} of {COUNTS[k][0]}" for k in cols]
                 + [f"{sum(n_reached.values())} of {n_two}"])
    cw = 118
    nw = [560, 100] + [cw] * len(cols) + [120]
    ht = c.table(X0, y, [("Heading of level 2", nw[0]), ("Theorems", nw[1])]
                 + [(f"`{base(k)}`", cw) for k in cols] + [("All", nw[-1])], nrows, size=S)
    rx = X0 + sum(nw) + G
    body = [
        f"**Checked at build time:** that `CryptoDefs/` and `ConsistencyDefs/` are these {len(two)} files and "
        f"declare no theorem; that the `import` lines among the 14 files are the {len(EXPECTED)} arrows, no more "
        "and no fewer, and that none of the 14 imports another file of the folder; that each file has the "
        f"declarations the cards count; that the {len(main)} theorems of `{FILE}.lean` stand under the headings of "
        f"band 4, are the names of `{cfg['file']}` in order, and each have one theorem of the same name in the "
        "proofs, those of one heading in one file; that the README counts as many; that the counts of names are "
        "the reader's.",
        "**Not checked:** that a theorem says what its docstring says, that the notions of `ConsistencyDefs/` are "
        "the textbook's, or that a proof is accepted. The names of band 4 were read against the file by eye; the "
        f"names the reader does not read (band 4: after a dot that follows no name, in {len(dotted)} theorems) "
        "were not counted by eye, and a name is not followed into the definition it names. The lists of "
        "declarations of band 3 are the reader's and were not read against the files by eye. No Lean was built and "
        "Comparator was not run for this diagram; diagram F7 draws what a build and a run of Comparator showed.",
        f"**Not drawn:** the files of `proof/Crypto/` and `proof/CryptoConsistency/` beyond the "
        f"{len(set(WHERE.values()))} that hold the theorems; `proof/QL/Consistency/`, where "
        "`docs/departures.md` says classical oracle programs are tied.",
    ]
    h2_ = c.card(rx, y, X1 - rx, "Read: this diagram", body, "red", size=S, draw=False)
    c.card(rx, y, X1 - rx, "Read: this diagram", body, "red", size=S, h=max(ht, h2_))
    return c
