"""The poster of one paper, statement by statement: the declarations of its start file in `PaperDefs/`, each a
card with its text and docstring whole, and an arrow wherever the text of one names another.

`build(m)` draws it from what a poster's module hands it: `m` holds what the module records that the file is
expected to say (SECTIONS, STATED, AMONG, ELSEWHERE, PLACE, EXPECTED, INDEXED, OUTSIDE, N_UNNAMED, N_DEPARTURES)
and the three pieces of wording that are about one paper: `reading(ctx)`, the end of band 2's header, on how a
name of this file is read; `key(ctx)`, the title and paragraphs of the card beside the last statements; and
UNNAMED, the sentence on declarations not drawn.

The build fails if the file's declarations, with the keys of ELSEWHERE, are not the keys of PLACE; if its
headings are not SECTIONS; if the names read are not EXPECTED; if the propositions under the headings of
statements are not STATED, or the other declarations under them not AMONG; if the propositions of the paper's
main theorems in the Challenge file are not, in order, those of STATED and then those of ELSEWHERE, each of the
latter declared by the file ELSEWHERE gives; or if docs/INDEX.md lists the file's declarations under other
printed numbers than INDEXED. A key of PLACE is a name without NS, or the whole name of a declaration the file
makes outside NS."""
import collections
import re
import types

import lat
from cards import arrows as draw_arrows
from cards import band, columns, lean_lines, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]


def num(n):
    """A count in a sentence: a word up to twelve, digits above."""
    return WORDS[n] if n < len(WORDS) else str(n)


def build(m):
    ID = m.ID
    W = m.W
    G = m.G
    S = m.S
    VG = m.VG
    PAPER = m.PAPER
    FILE = m.FILE
    NS = m.NS
    SECTIONS = m.SECTIONS
    STATED = m.STATED
    PLACE = m.PLACE
    EXPECTED = m.EXPECTED
    RECORDED = m.RECORDED
    INDEXED = m.INDEXED
    OUTSIDE = m.OUTSIDE
    N_UNNAMED = m.N_UNNAMED
    N_DEPARTURES = m.N_DEPARTURES
    AMONG = getattr(m, "AMONG", {})
    ELSEWHERE = getattr(m, "ELSEWHERE", {})
    NC = getattr(m, "NC", 6)
    p = lat.load()
    f = p.files[FILE]
    paper = next(x for x in p.papers if x["n"] == PAPER)
    if paper["start"] != FILE:
        raise ValueError(f"{ID}: README.md says paper {PAPER} starts at {paper['start']}, the diagram reads {FILE}")

    def short(name):
        """A name as a card has it: without NS, or whole where the file declares it outside NS (PLACE has it so)."""
        return name[len(NS):] if name.startswith(NS) else name

    decls = {short(d.name): d for d in f.decls}
    order = {k: i for i, k in enumerate(decls)}

    # ---------------------------------------------------------------------------------- what the file holds
    if set(decls) | set(ELSEWHERE) != set(PLACE) or set(decls) & set(ELSEWHERE):
        raise ValueError(f"{ID}: the declarations of {FILE}.lean, with ELSEWHERE, and the cards of PLACE differ: "
                         f"{sorted((set(decls) | set(ELSEWHERE)) ^ set(PLACE))}")
    heads = [(lv, t) for _, lv, t in f.headings() if lv > 1]
    if heads != [(lv, t) for lv, t, _ in SECTIONS]:
        raise ValueError(f"{ID}: the headings of {FILE}.lean are {heads}; the diagram says "
                         f"{[(lv, t) for lv, t, _ in SECTIONS]}")
    accent_of = {t: a for _, t, a in SECTIONS}
    section_of = {k: f.under(d)[-1] for k, d in decls.items()}
    among = {t: [k for k in decls if section_of[k] == t and k in AMONG.get(t, [])] for t in AMONG}
    if among != AMONG:
        raise ValueError(f"{ID}: the notions under a heading of statements are {among}; the diagram says {AMONG}")
    stated = {t: [k for k in decls if section_of[k] == t and k not in AMONG.get(t, [])] for t in STATED}
    if stated != STATED:
        raise ValueError(f"{ID}: under its headings of statements {FILE}.lean declares {stated}; the diagram says "
                         f"{STATED}")
    parent, last2 = {}, None             # a heading of statements -> the heading of level 2 it is, or is under
    for lv, t, _ in SECTIONS:
        last2 = t if lv == 2 else last2
        parent[t] = last2
    statements = [k for t in STATED for k in STATED[t]]
    notions = [k for k in decls if k not in statements]
    for k in statements:
        if decls[k].kind != "def" or not re.search(r":\s*Prop\s*:=", p.text_of(decls[k])):
            raise ValueError(f"{ID}: {k} is no longer a `def … : Prop`")
    main = p.compared(PAPER, "main")
    if [s["prop"].name for s in main] != [NS + k for k in statements] + list(ELSEWHERE):
        raise ValueError(f"{ID}: the main theorems of paper {PAPER} in the Challenge file state "
                         f"{[s['prop'].name for s in main]}; the file's statements are {statements}, and ELSEWHERE "
                         f"has {list(ELSEWHERE)}")
    chain = {short(s["prop"].name): s for s in main}
    own = {d.name for d in decls.values()}
    for k, path in ELSEWHERE.items():
        d = chain[k]["prop"]
        if d.file != path or d.name != k:
            raise ValueError(f"{ID}: ELSEWHERE says {path} declares {k}; it is {d.name} in {d.file}")
        if own & set(p.named_in(d)):
            raise ValueError(f"{ID}: {k} names {sorted(own & set(p.named_in(d)))} of {FILE}.lean; band 2 says it "
                             "names nothing of the file, and no arrow is recorded for it")
    drawn = statements + list(ELSEWHERE)
    n_unnamed = sum(1 for ln in f.code if re.match(r"\s*instance\s*:", ln))
    if n_unnamed != N_UNNAMED:
        raise ValueError(f"{ID}: {n_unnamed} lines of {FILE}.lean open an instance without a name; the diagram says "
                         f"{N_UNNAMED}")

    # ---------------------------------------------------------------------------------- the names
    edges, outside = [], collections.defaultdict(set)
    for k, d in decls.items():
        for n in p.named_in(d):
            if n in own:
                edges.append((short(n), k))
            else:
                where = sorted({x.file for x in p.by_name[n] if x.file in p.visible(FILE)})
                if len(where) != 1:
                    raise ValueError(f"{ID}: {k} names {n}, which {where} declare")
                outside[k].add((where[0], n))
    if sorted(edges) != sorted(EXPECTED):
        raise ValueError(f"{ID}: the arrows and the names read from {FILE}.lean differ: "
                         f"{sorted(set(edges) ^ set(EXPECTED))}")
    by_file = collections.defaultdict(set)
    for k, ns in outside.items():
        for path, n in ns:
            by_file[path].add(n)
    if {k: len(v) for k, v in sorted(by_file.items())} != OUTSIDE:
        raise ValueError(f"{ID}: the file names declarations of {({k: len(v) for k, v in sorted(by_file.items())})}; "
                         f"the diagram says {OUTSIDE}")
    # the same arrows, as a build records them (lean-refs.json; no Lean is built here)
    graph = lat.read_refs()["graph"]
    if own - set(graph):
        raise ValueError(f"{ID}: src/lean-refs.json's graph has no {sorted(own - set(graph))}: add {FILE} to `graph` "
                         "in tools/meta-lean-refs.json and run tools/lean-refs.py")
    lean = sorted((short(a), short(b)) for b in own for a in graph[b] if a in own)
    if set(EXPECTED) & set(RECORDED) or lean != sorted(EXPECTED + RECORDED):
        raise ValueError(f"{ID}: the references Lean records among the declarations of {FILE}.lean "
                         f"(src/lean-refs.json) are not the arrows with RECORDED: "
                         f"{sorted(set(lean) ^ set(EXPECTED + RECORDED))}")
    unwritten = collections.defaultdict(list)
    for a, b in sorted(RECORDED):
        unwritten[a].append(b)
    against = (f"**Against a build.** Each of the {len(EXPECTED)} arrows is also a reference Lean records from the "
               "compiled B to the compiled A, by `lean-refs.json`, read once from a build of the folder at this "
               "commit (diagram F7). " + (
                   f"Lean records {len(RECORDED)} more among these cards, where the text of B does not write the "
                   "name of A, and no arrow is drawn for them: "
                   + "; ".join(f"`{a}` in " + ", ".join(f"`{b}`" for b in bs) for a, bs in unwritten.items()) + "."
                   if RECORDED else "It records no other among these cards."))
    for a, b in EXPECTED:
        if PLACE[a][0] >= PLACE[b][0]:
            raise ValueError(f"{ID}: PLACE draws {a} in row {PLACE[a][0]}, not above {b}, which names it")
    n_in = sum(1 for a, b in EXPECTED if b in statements)
    if any(a in statements for a, _ in EXPECTED):
        raise ValueError(f"{ID}: a statement names another; the header and band 2 say that none does")

    # ---------------------------------------------------------------------------------- the index
    indexed = collections.defaultdict(list)
    for e in p.index(PAPER):                 # the reader raises on a name the file does not declare
        for n in e["files"].get(FILE, []):
            indexed[short(e["found"][(FILE, n)][0].name)].append(e["item"])
    if dict(sorted(indexed.items())) != INDEXED:
        raise ValueError(f"{ID}: docs/INDEX.md lists the declarations of {FILE} as {dict(sorted(indexed.items()))}; "
                         f"the diagram says {INDEXED}")
    dep = [ln[2:].strip() for ln in lat.section(p.doc("docs/departures.md"), f"Paper {PAPER}",
                                                 "docs/departures.md").split("\n") if ln.startswith("- ")]
    if len(dep) != N_DEPARTURES:
        raise ValueError(f"{ID}: docs/departures.md has {len(dep)} bullets under Paper {PAPER}; the diagram says "
                         f"{N_DEPARTURES}")
    further = p.compared(PAPER, "further")
    n_rows = 1 + max(r for r, _, _ in PLACE.values())
    s_rows = len({PLACE[k][0] for k in drawn})
    if {PLACE[k][0] for k in drawn} != set(range(n_rows - s_rows, n_rows)) or \
            any(PLACE[k][0] >= n_rows - s_rows for k in notions):
        raise ValueError(f"{ID}: PLACE no longer sets the notions in the first rows and the statements in the last")
    ctx = types.SimpleNamespace(p=p, f=f, decls=decls, statements=statements, notions=notions, s_rows=s_rows,
                                outside=outside, elsewhere=list(ELSEWHERE))
    # What a poster with a main statement of another file adds to four sentences; nothing where there is none.
    other_file = " and ".join(f"`{k}`, a proposition of `{path}.lean`" for k, path in ELSEWHERE.items())

    c = Canvas(ID, f"Paper {PAPER}, statement by statement: the {num(len(statements))} propositions of `{FILE}.lean` and the "
               f"{len(notions)} notions they are written in",
               f"Paper {PAPER} of the folder `{lat.FOLDER}/` is “{lat.plain(paper['title'])}”. The folder's README "
               f"counts {paper['main']} main statements for it and names `{FILE}.lean` as the place to start. "
               f"That file declares {len(decls)} names: {len(statements)} propositions, each a `def … : Prop` that "
               f"states a printed result, and {len(notions)} notions, the definitions the propositions are written "
               "in. " + (f"The README's count has {num(len(ELSEWHERE))} more, {other_file}, drawn after the file's. "
                         if ELSEWHERE else "") + "This diagram draws all of them, each with its text and its docstring whole, and an arrow "
               "wherever the text of one names another. Under a statement stands the chain of diagram R1: the "
               "theorem that states it with `sorry`, the configuration that names that theorem, and the theorem "
               "of the same name in the proofs. **No Lean is built** to draw this diagram: the arrows are read "
               "from the text, and compared with the references a build recorded once (`lean-refs.json`), as the "
               "header of band 2 says. The diagram does not compare a "
               "proposition with the paper: the paper is a PDF file, which the diagram links and does not read. "
               "The docstrings are the file's own account of what each proposition says.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: `{FILE}.lean` for every card, its "
               "headings and its head; `README.md` for the paper's title and counts; `Challenge/`, the "
               "`comparator-*.json` and the files of `proof/` for the chain under a statement; `docs/INDEX.md` for "
               "the printed numbers; `docs/departures.md`; `PaperDetails/` for the further statements; and "
               "`lean-refs.json` of this repository, read from a build of the folder, for the references the "
               "arrows are compared with. The arrows, "
               "the placing and the colours are the diagram's own; the arrows are read from the text as the header "
               "of band 2 says.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    c.aliases = {k: d.name for k, d in decls.items()}

    def at(d, short=False):
        name = d.file.rsplit("/", 1)[-1] if short else d.file
        return linked(p.decl_url(d), code(f"{name}.lean:{d.line}", 60))

    # ---------------------------------------------------------------------------------- band 1: the file
    y = band(c, X0, c.y, f"1 · The file `{FILE}.lean`",
             f"{f.n_lines} lines. Left: its headings, with the declarations under each; the colours are the key to "
             "band 2. Then three paragraphs of the comment at its head, quoted whole: what the paper proves, the "
             "conventions of the statements, and where the rest of the paper is stated.")
    proves, conv, where = (f.said("What the paper proves"), f.said("Conventions"), f.said("Where things are"))
    assumed = f.said("What is assumed")
    if not (proves and conv and where and assumed):
        raise ValueError(f"{ID}: the head of {FILE}.lean no longer has “What the paper proves”, “What is assumed”, "
                         "“Conventions” and “Where things are”")
    tw = [560, 130, 110]
    rows = []
    for lv, t, a in SECTIONS:
        ks = [k for k in decls if section_of[k] == t]
        rows.append({"cells": [("    " if lv == 3 else "") + t, str(len(ks)),
                               str(sum(1 for k in ks if k in statements)) if t in STATED else ""], "accent": a})
    rows.append({"cells": ["All", str(len(decls)), str(len(statements))], "accent": "grey"})
    ht = c.table(X0, y, [("Heading of the file", tw[0]), ("Declarations", tw[1]), ("Statements", tw[2])], rows,
                 size=S)
    orow = [[f"`{path}`", ", ".join(f"`{n}`" for n in sorted(ns)),
             str(sum(1 for k in decls if any(q == path for q, _ in outside[k])))]
            for path, ns in sorted(by_file.items())]
    ow = [250, 430, 120]
    c.text(X0, y + ht + 34 + 15, "Names of other files in the text of the declarations", 15, "muted", bold=True)
    ht2 = c.table(X0, y + ht + 34 + 30, [("File", ow[0]), ("Declarations the text names", ow[1]),
                                        ("Named by", ow[2])], orow, size=S)
    left_h = ht + 34 + 30 + ht2
    lw = sum(tw)
    qx = X0 + lw + G
    qw = (X1 - qx - 2 * G) / 3
    items = [rich(t) for t in paragraphs(proves)]
    src = linked(p.file_url(FILE), code(FILE + ".lean", 60))
    quoted = [
        dict(name="What the paper proves", accent=lat.PAPER_ACCENT[PAPER], pill="quoted", formula=[],
             say=items[0], bullets=items[1:], foot=[f"{src}, the head, “What the paper proves” · "
                                                    f"**What is assumed.** {rich(assumed)}"]),
        dict(name="Conventions", accent="grey", pill="quoted", formula=[], say=rich(conv),
             bullets=[f"**The README**, on all four papers: {rich(t)}" for t in paragraphs(
                 p.readme_section("Not formalized, or formalized weaker than printed"))[:1]],
             foot=[f"{src}, the head, “Conventions”; "
                   f"{linked(p.doc_url('README.md'), code(lat.FOLDER + '/README.md'))}, “Not formalized, or "
                   "formalized weaker than printed”"]),
        dict(name="Where things are, and the paper", accent="grey", pill="quoted", formula=[], say=rich(where),
             bullets=[f"**The paper** {linked(p.doc_url(paper['pdf']), code(paper['pdf'], 70))}, a PDF file this "
                      "diagram does not read.",
                      f"**The file's {num(len(statements))} statements** are "
                      + (f"{len(statements)} of " if ELSEWHERE else "") + f"the README's {paper['main']} main "
                      "statements of the paper: "
                      + " and ".join(f"{n} under " + ("the file's heading " if i == 0 else "") + f"“{t}”"
                                     for i, (t, n) in enumerate(collections.Counter(
                                         parent[t] for t in STATED for _ in STATED[t]).items()))
                      + (f". The other is {other_file}" if ELSEWHERE else "")
                      + ". The README's "
                      f"{paper['further']} further statements are propositions of `PaperDetails/`, listed in band 3."],
             foot=[f"{src}, the head, “Where things are”"]),
    ]
    hh = max([node(c, 0, 0, qw, draw=False, **kw) for kw in quoted] + [left_h])
    for i, kw in enumerate(quoted):
        node(c, qx + i * (qw + G), y, qw, h=hh, **kw)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the graph
    y = band(c, X0, y, f"2 · The {len(notions)} notions and the {len(drawn)} statements",
             f"A card is a declaration: its name without the namespace `{NS[:-1]}`, its text whole, comments left "
             f"out, and its docstring whole in italics. Rows 1 to {n_rows - s_rows} are the notions, placed so that "
             f"a card stands below all it names; the last {num(s_rows)} rows are the statements, placed by the "
             "notions they name and not in the file's order. **An arrow from A to B** says that the text of B "
             f"names A: {len(EXPECTED) - n_in} between two notions, {n_in} from a notion to a statement; no "
             "statement names another. " + m.reading(ctx) + " " + against
             + (f" The card {' and '.join(f'`{k}`' for k in ELSEWHERE)} is not a declaration of this file: it is "
                f"{other_file}, which a main theorem of the paper states. Its text names nothing of this file, and "
                "no arrow is read for it." if ELSEWHERE else ""))
    y += c.legend(X0, y, [("box", a, t) for _, t, a in SECTIONS]
                  + ([("box", "grey", "a main statement that another file declares")] if ELSEWHERE else [])
                  + [("arrow", "muted", "A → B: the text of B names A (the arrow takes A's colour)")],
                  title="Legend") + 26 + 40
    CW = (WW - (NC - 1) * G) / NC

    def colx(i):
        return X0 + i * (CW + G)

    def wid(k):
        return PLACE[k][2] * CW + (PLACE[k][2] - 1) * G

    def other(k):
        cnt = collections.Counter(path for path, _ in outside[k])
        return ", ".join(f"`{path}` {n}" for path, n in sorted(cnt.items()))

    def chain_bullets(k):
        s = chain[k]
        cfg = next(q for q in p.configs if q["file"] == s["config"])
        return [
            f"**With `sorry`** `{s['challenge'].name}`, {at(s['challenge'])}, under the heading "
            f"“{rich(s['heading'])}”: theorem {cfg['names'].index(s['name']) + 1} of the "
            f"{len(cfg['names'])} that {linked(p.doc_url(cfg['file']), code(cfg['file'], 60))} names.",
            f"**Proved** by the theorem of the same name at {at(s['proof'])}, "
            f"{len(p.files[s['proof'].file].body(s['proof']))} lines of code with its statement.",
        ]

    cards = {}
    for k, d in decls.items():
        acc = accent_of[section_of[k]]
        cols = columns(wid(k))
        formula = lean_lines(f.body(d), cols, 60)
        say = " ".join(rich(t) for t in paragraphs(d.doc)) if d.doc else None
        foot = [f"**Lean** {at(d, short=True)}"
                + (" · **Index** " + ", ".join(INDEXED[k]) if k in INDEXED else "")
                + (f" · **Names of** {other(k)}" if outside[k] else "")]
        bullets = chain_bullets(k) if k in statements else []
        cards[k] = dict(name=k, accent=acc, formula=formula, say=say, bullets=bullets, foot=foot,
                        pill=section_of[k] if k in statements else d.kind, title_mono=True, anchor=d.name)
    for k, path in ELSEWHERE.items():
        d = chain[k]["prop"]
        cards[k] = dict(name=k, accent="grey", formula=lean_lines(p.files[path].body(d), columns(wid(k)), 60),
                        say=" ".join(rich(t) for t in paragraphs(d.doc)) if d.doc else None,
                        bullets=chain_bullets(k), pill="another file", title_mono=True, anchor=d.name,
                        foot=[f"**Lean** {at(d)}, not a declaration of `{FILE}.lean`"])
    byrow = collections.defaultdict(list)
    for k, (r, col, span) in PLACE.items():
        byrow[r].append(k)
    if sorted(byrow) != list(range(len(byrow))):
        raise ValueError(f"{ID}: the rows of PLACE are {sorted(byrow)}")
    pos, rowof = {}, {}
    slot = None
    for r in sorted(byrow):
        ks = sorted(byrow[r], key=lambda k: PLACE[k][1])
        taken = [i for k in ks for i in range(PLACE[k][1], PLACE[k][1] + PLACE[k][2])]
        if len(taken) != len(set(taken)) or max(taken) >= NC:
            raise ValueError(f"{ID}: PLACE sets two cards of row {r} on one column, or one outside the grid")
        hh = max(node(c, 0, 0, wid(k), draw=False, **cards[k]) for k in ks)
        for k in ks:
            node(c, colx(PLACE[k][1]), y, wid(k), h=hh, **cards[k])
            pos[k], rowof[k] = (colx(PLACE[k][1]), y, wid(k), hh), r
        free = [i for i in range(NC) if i not in taken]
        if r == max(byrow) and len(free) >= 2 and free == list(range(free[0], NC)):
            slot = (colx(free[0]), y, len(free) * CW + (len(free) - 1) * G, hh)
        y += hh + (VG if r < max(byrow) else 0)
    if slot is None:
        raise ValueError(f"{ID}: the last row of PLACE no longer leaves its last columns free for the key")
    key_title, key = m.key(ctx)
    c.card(slot[0], slot[1], slot[2], key_title, key, "grey", h=slot[3], size=S, tint=False)
    draw_arrows(c, pos, rowof, sorted(EXPECTED, key=lambda e: (order[e[0]], order[e[1]])),
                lambda a: cards[a]["accent"], VG, G, X0, X1, NC, colx)
    y += 80

    # ---------------------------------------------------------------------------------- band 3: beside the file
    y = band(c, X0, y, f"3 · The {len(further)} further statements, and what the folder says differs from the paper",
             f"The README counts {paper['further']} further statements for paper {PAPER}: propositions of "
             "`PaperDetails/` that a theorem of the Challenge file states under the heading "
             f"“{rich(further[0]['heading'])}”. The table lists them in the Challenge file's order; no card "
             "draws them.")
    fw = [420, 330, 900, 330, 330]
    frow = []
    for s in further:
        d = s["prop"]
        doc = [rich(t) for t in paragraphs(d.doc)] if d.doc else []
        frow.append([f"`{d.name[len(NS):] if d.name.startswith(NS) else d.name}`", at(d),
                     abridge(doc[0], 230) if doc else "", at(s["challenge"]), at(s["proof"])])
    ht = c.table(X0, y, [(f"Proposition, without `{NS}`", fw[0]), ("Stated at", fw[1]),
                         ("Its docstring, first paragraph, abridged where marked …", fw[2]),
                         ("Stated with `sorry` at", fw[3]), ("Proved at", fw[4])], frow, size=S)
    rx = X0 + sum(fw) + G
    rw = X1 - rx
    dsrc = linked(p.doc_url("docs/departures.md"), code(lat.FOLDER + "/docs/departures.md", 60))
    h1 = c.card(rx, y, rw, f"Where the Lean statements differ from paper {PAPER}, quoted",
                [rich(t) for t in dep] + [f"{dsrc}, section “Paper {PAPER}”, whole. Its section “In all papers” "
                                          "applies as well and is not quoted here."],
                "amber", size=S)
    c.card(rx, y + h1 + 30, rw, "Read: this diagram", [
        f"**Checked at build time:** that `{FILE}.lean` declares these {len(decls)} names under these headings; "
        f"that the names read from its text are the {len(EXPECTED)} arrows, no more and no fewer, and that "
        f"the references `lean-refs.json` records among the cards are those arrows and {len(RECORDED)} more; that its "
        f"{num(len(statements))} propositions" + (f", and then {' and '.join(f'`{k}`' for k in ELSEWHERE)},"
                                                  if ELSEWHERE else "")
        + f" are, in order, those of the {num(len(main))} main theorems of paper {PAPER} in "
        f"`{main[0]['challenge'].file}.lean`, each with one theorem of the same name in the proofs; that "
        "`docs/INDEX.md` lists the file's declarations under the printed numbers the cards give.",
        "**Not checked:** that a proposition says what the paper prints, or that a docstring describes its "
        "proposition. No Lean is built to draw this diagram and it runs no Comparator; what a build and a run "
        "of Comparator showed is on diagram F7."
        + (" " + m.UNNAMED if N_UNNAMED else ""),
    ], "red", size=S, h=max(ht - h1 - 30, 0) or None)
    return c
