"""F4 — The cited works: the 20 folders of proof/QL/Cited/, the 35 files of proof/QLStatement/Cited/, and the 68
keys of cited works that the comments of the Lean files write in square brackets.

The papers cite other works, and the folder states and proves what it uses of some of them: proof/QL/Cited/ has a
folder for each of 20, proof/QLStatement/Cited/ the statements and the printed algorithms. The README of
proof/QLStatement/ says how the folder's keys differ from those of the papers' bibliographies. This diagram has a
card for each of the 20 folders, a row for each of the 35 statement files, and a row for each key the comments
write, with the README's note on it. The bibliographies are in the papers, PDF files, which the diagram does not
read: it does not say what work a key stands for beyond the folder's own words. Everything is read at build time
(lat.py); the records below are what the files are expected to give."""
import collections
import re

import lat
from cards import band, node
from lat import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "F4", "cited"

TOP = "proof/QL/Cited"
STOP = "proof/QLStatement/Cited"
W = 3400
G = 48
S = 13.5
PER_ROW = 5

# The folders of proof/QL/Cited/: (files, declarations, theorems).
FOLDERS = {
    "ALNS20": (4, 131, 111), "AR05": (1, 14, 12), "BLPRS13": (10, 431, 338), "DH11": (3, 103, 85),
    "FIPS204": (1, 17, 14), "GINX16": (2, 96, 80), "GMSS99": (2, 22, 22), "GN08": (6, 258, 219),
    "GPV08": (1, 5, 3), "HBD17": (16, 667, 558), "LM09": (5, 124, 117), "LS19": (27, 1055, 905),
    "MM11": (3, 112, 82), "MP12": (2, 78, 69), "MP13": (10, 333, 280), "MV13": (8, 387, 323),
    "Mic08": (4, 100, 91), "PRS17": (3, 110, 93), "PT18": (5, 141, 126), "Reg09": (24, 586, 490),
}
# For each folder, the `import` lines that name one of its files from outside it, by where the importing file
# stands: a folder of proof/QL/, written with `Cited/` before it where it is another of the 20.
IMPORTS = {
    "ALNS20": {"Consistency": 1, "Named": 2, "P02": 2},
    "AR05": {"Cited/Reg09": 1},
    "BLPRS13": {"Consistency": 1, "Named": 3, "P01": 1, "P04": 5},
    "DH11": {"Named": 2, "P02": 2},
    "FIPS204": {"P01": 1},
    "GINX16": {"Named": 1, "P03": 1},
    "GMSS99": {"Cited/LM09": 2, "Cited/Mic08": 1, "Cited/Reg09": 1, "Named": 2, "P02": 1},
    "GN08": {"Cited/ALNS20": 1, "Cited/MV13": 3},
    "GPV08": {"Cited/MP13": 1, "P01": 1},
    "HBD17": {"Named": 4, "P01": 2},
    "LM09": {"Cited/DH11": 2, "Cited/PRS17": 2, "Consistency": 3, "Named": 2},
    "LS19": {"Consistency": 1, "Named": 3, "P01": 13},
    "MM11": {"Consistency": 1, "Named": 1, "P02": 4, "P03": 1},
    "MP12": {"Consistency": 1, "Named": 2},
    "MP13": {"Consistency": 1, "Named": 2},
    "MV13": {"Cited/ALNS20": 1, "Cited/Mic08": 1, "Named": 2, "P02": 1, "P04": 1},
    "Mic08": {"Cited/DH11": 2, "Consistency": 1, "Named": 2, "P02": 4, "P03": 1},
    "PRS17": {"Named": 2},
    "PT18": {"Named": 1, "P01": 3},
    "Reg09": {"Cited/BLPRS13": 1, "Cited/MP12": 4, "Cited/PRS17": 7, "Consistency": 7, "Named": 4, "P01": 1,
              "P02": 3, "P03": 1, "P04": 1},
}
# The files of proof/QLStatement/Cited/, by the folder under it ("" for the files directly in it): (files, lines
# without the licence header, declarations).
FILES = {"": (12, 1070, 103), "Lemmas": (2, 106, 7), "Text": (21, 4208, 598)}
# The keys the comments of the Lean files write in square brackets: key -> (times, files).
KEYS = {
    "ABW82": (3, 1), "AKS04": (3, 2), "ALNS20": (8, 4), "ALS21": (11, 6), "AR05": (3, 2), "BF02": (2, 2),
    "BLPRS13": (31, 20), "Bab16": (9, 8), "Bab86": (10, 7), "Ban93": (3, 3), "Ben18": (2, 1), "Ben73": (1, 1),
    "BvH16": (18, 5), "CDLP13": (3, 2), "Che13": (1, 1), "Cou23": (1, 1), "DH11": (34, 12), "DORS08": (1, 1),
    "DS01": (6, 2), "DvW22": (13, 4), "FHL80": (1, 1), "FIMSS14": (5, 4), "FPS22": (8, 5), "GGH96": (1, 1),
    "GINX16": (11, 4), "GMSS99": (25, 15), "GN08": (28, 6), "GPV08": (13, 10), "GR02": (2, 2), "Gra84": (1, 1),
    "HBD17": (52, 27), "KB79": (1, 1), "LLL82": (56, 29), "LM09": (57, 16), "LMPV17": (3, 1), "LRR26": (28, 15),
    "LS15": (10, 4), "LS19": (3, 3), "MM11": (29, 12), "MP12": (10, 8), "MP13": (27, 13), "MR07": (14, 8),
    "MS20": (1, 1), "MSW15": (3, 3), "MV10": (3, 3), "MV13": (47, 13), "MW16": (7, 2), "Mic08": (44, 14),
    "NC00": (1, 1), "NRS01": (1, 1), "Neu17": (2, 1), "OD14": (3, 1), "PR06": (1, 1), "PRS17": (34, 18),
    "PS21": (2, 2), "PT18": (25, 13), "RS23": (6, 1), "RS24": (12, 5), "RS62": (1, 1), "Reg04": (1, 1),
    "Reg09": (55, 33), "SD16": (2, 2), "SSTX09": (29, 11), "Sie45": (3, 2), "Ste02": (1, 1), "Sto00": (2, 2),
    "Tro12": (4, 2), "Was97": (1, 1),
}
# The words of the shape of a key that comments write outside brackets, and not before a dot and a name: word ->
# times. The first 14 are among KEYS; the last two are in no bracket at all. `P01` to `P04`, the folder's names
# for the four papers, are of that shape and are left out.
UNBRACKETED = {"LS19": 204, "Reg09": 74, "BLPRS13": 35, "PRS17": 25, "AKS04": 17, "AR05": 12, "MP12": 6,
               "GPV08": 3, "HBD17": 2, "ABW82": 1, "Ban93": 1, "GINX16": 1, "MP13": 1, "RS24": 1,
               "BHMT02": 9, "LS17": 8}
# The README's keys: (keys it gives a different key of the papers for, works it says are cited in proofs only).
COUNTS = (13, 4)
# A key of the papers, as the README gives it, that another document of the folder writes: key -> the documents.
ELSEWHERE = {"RSD24": ["docs/departures.md"]}
# Sentences of the folder's documents that the diagram's own sentences rest on: each must still be there.
SAID = {
    "proof/QLStatement/README.md": "Keys are those of the papers' bibliographies, with these differences:",
    "docs/departures.md": "The reverse Minkowski theorem of [RSD24] is obtained by the proof of [LRR26].",
}


def build():
    p = lat.load()
    r = p.programs_readme()
    name = r["name"]
    if SAID[name] not in r["keys"]:
        raise ValueError(f"F4: {name} no longer says {SAID[name]!r}")
    bullet = next((b for _, bs, _ in p.departures() for b in bs if b.startswith("**Cited subroutines.**")), None)
    if bullet is None or SAID["docs/departures.md"] not in bullet:
        raise ValueError("F4: docs/departures.md no longer has the bullet “Cited subroutines” with the sentence "
                         f"{SAID['docs/departures.md']!r}")
    by_importer = collections.defaultdict(list)
    for k, f in p.files.items():
        for i in f.imports:
            by_importer[i].append(k)

    def place(k):
        """Where a file stands, for a count: the folder under proof/QL/ (with `Cited/` and the folder under it
        for one of the 20), else `proof/QLStatement/` with the folder under it, else the library's folder."""
        ps = k.split("/")
        if ps[:2] == ["proof", "QL"]:
            return "/".join(ps[2:4]) if ps[2] == "Cited" else ps[2]
        if ps[:2] == ["proof", "QLStatement"]:
            return "QLStatement/" + ps[2]
        return ps[1] if ps[0] == "proof" else ps[0]

    # ---------------------------------------------------------------------------------- the 20 folders
    mine = sorted(k for k in p.files if k.startswith(TOP + "/"))
    if any(len(k.split("/")) < 5 for k in mine) or TOP in p.files:
        raise ValueError(f"F4: a file stands directly in {TOP}/; band 2 takes each file in a folder under it")
    files_of = collections.defaultdict(list)
    for k in mine:
        files_of[k.split("/")[3]].append(k)

    def is_thm(d):
        return d.kind in ("theorem", "lemma")

    folders = {fo: (len(ks), sum(len(p.files[k].decls) for k in ks),
                    sum(1 for k in ks for d in p.files[k].decls if is_thm(d))) for fo, ks in sorted(files_of.items())}
    imports = {fo: dict(sorted(collections.Counter(place(u) for k in ks for u in by_importer[k]
                                                   if not u.startswith(f"{TOP}/{fo}/")).items()))
               for fo, ks in sorted(files_of.items())}
    for k in mine:
        other = [u for u in by_importer[k] if not u.startswith("proof/QL/")]
        if other:
            raise ValueError(f"F4: {k} is imported from outside proof/QL/ by {other}; band 2 says no file of "
                             f"{TOP}/ is")

    # ---------------------------------------------------------------------------------- the statement files
    smine = sorted(k for k in p.files if k.startswith(STOP + "/"))

    def spart(k):
        ps = k.split("/")
        return ps[3] if len(ps) > 4 else ""

    files = {}
    for k in smine:
        a = files.setdefault(spart(k), [0, 0, 0])
        a[0] += 1
        a[1] += p.files[k].own_lines
        a[2] += len(p.files[k].decls)
    files = {k: tuple(v) for k, v in sorted(files.items())}

    row = next((x for x in r["lines"] if lat.codes(x["folder"]) == ["Cited"]), None)
    if row is None or [lat.number(row[x], name) for x in ("main", "lemmas", "texts")] != [v[1] for v in files.values()]:
        raise ValueError(f"F4: {name}, Lines, the row `Cited` is {row}; the header of band 3 says its three numbers "
                         f"are the lines of the three groups of files, {[v[1] for v in files.values()]}")

    # ---------------------------------------------------------------------------------- the keys
    cites = {k: f.citations() for k, f in p.files.items()}
    times, in_files, places = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
    for k, cnt in cites.items():
        for key, n in cnt.items():
            times[key] += n
            in_files[key] += 1
            places[key][place(k).split("/")[0] if place(k).startswith("QLStatement/") else place(k)] += n
    keys = {key: (times[key], in_files[key]) for key in sorted(times)}
    mentions = collections.Counter()
    for f in p.files.values():
        mentions += f.mentions()
    bare = {q: mentions[q] - times[q] for q in times if mentions[q] > times[q]}
    never = {q: n for q, n in mentions.items() if q not in times and not re.fullmatch(r"P0\d", q)}
    unbracketed = dict(sorted(bare.items(), key=lambda kv: (-kv[1], kv[0]))) | dict(
        sorted(never.items(), key=lambda kv: (-kv[1], kv[0])))
    if any(mentions[q] < times[q] for q in times) or sorted(q for q in mentions if re.fullmatch(r"P0\d", q)) != [
            "P01", "P02", "P03", "P04"]:
        raise ValueError("F4: a key is counted in brackets more often than in all, or the words `P0n` of the "
                         "comments are not P01 to P04; band 4 says otherwise")
    for got, want, what in ((folders, FOLDERS, f"the folders of {TOP}/ have (files, declarations, theorems)"),
                            (imports, IMPORTS, f"the folders of {TOP}/ are imported from outside, by place,"),
                            (files, FILES, f"the files of {STOP}/ are, by folder, (files, lines, declarations)"),
                            (keys, KEYS, "the comments of the Lean files write in brackets the keys (times, files)"),
                            (unbracketed, UNBRACKETED, "the comments write outside brackets the words")):
        if got != want or list(got) != list(want):
            diff = {k: (got.get(k), want.get(k)) for k in sorted(set(got) | set(want)) if got.get(k) != want.get(k)}
            raise ValueError(f"F4: {what} {got}; the diagram says {want}; they differ at {diff}")
    if (len(r["differences"]), len(r["proofs_only"])) != COUNTS:
        raise ValueError(f"F4: {name}, Keys of cited works, has {len(r['differences'])} differences and "
                         f"{len(r['proofs_only'])} works cited in proofs only; the diagram says {COUNTS}")
    ours = {a: (b, n) for a, b, n in r["differences"]}
    only = dict(r["proofs_only"])
    for key in list(ours) + list(only):
        if key not in KEYS:
            raise ValueError(f"F4: {name} gives the key {key}, which no comment of the Lean files writes in "
                             "brackets; band 4 says each of its keys is written")
    for key in only:
        if any(not k.startswith("proof/QL/") for k, cnt in cites.items() if key in cnt):
            raise ValueError(f"F4: {key}, which {name} says is cited in proofs only, is written outside proof/QL/")
    docs = {d: p.doc(d) for d in p.documents()}

    def written(key, text):
        return re.search(r"(?<![\w+'])" + re.escape(key) + r"(?![\w+'])", text) is not None

    elsewhere = {}
    for a, (b, _) in ours.items():
        if any(written(b, f.text) for f in p.files.values()):
            raise ValueError(f"F4: a Lean file writes {b}, the papers' key for {a}; band 4 says none does")
        ds = [d for d, t in docs.items() if d != name and written(b, t)]
        if ds:
            elsewhere[b] = ds
    if elsewhere != ELSEWHERE:
        raise ValueError(f"F4: the papers' keys that a document other than {name} writes are {elsewhere}; the "
                         f"diagram says {ELSEWHERE}")
    quiet = sorted(key for key in KEYS if key not in only
                   and all(k.startswith("proof/QL/") for k, cnt in cites.items() if key in cnt))
    named_for = collections.defaultdict(set)      # key -> the files and folders named with it
    for k in p.files:
        ps = k.split("/")
        for i, comp in enumerate(ps):
            m = re.match(lat._KEYW, comp)
            if m and m.group() in KEYS:
                named_for[m.group()].add(("/".join(ps[:i + 1]), i < len(ps) - 1))
    no_key = sorted(fo for fo in FOLDERS if fo not in KEYS)
    n_cites = sum(a for a, _ in KEYS.values())
    n_files = sum(a for a, *_ in FOLDERS.values())
    n_decls = sum(b for _, b, _ in FOLDERS.values())
    n_thms = sum(t for *_, t in FOLDERS.values())
    n_sfiles = sum(a for a, *_ in FILES.values())
    paper_of = {}                # folder -> the papers whose folder of proof/QL/ imports it
    for fo, imp in IMPORTS.items():
        paper_of[fo] = sorted(int(q[1:]) for q in imp if re.fullmatch(r"P0\d", q))

    c = Canvas(ID, f"The cited works: the {len(FOLDERS)} folders of `{TOP}/`, the {n_sfiles} files of `{STOP}/` and "
               f"the {len(KEYS)} keys the comments write",
               f"The four papers cite other works, and the folder `{lat.FOLDER}/` states and proves what it uses of "
               f"some of them. `{TOP}/` has {len(FOLDERS)} folders, each named with the key of a work, with "
               f"{n_files} files, {n_decls:,} declarations and {n_thms:,} theorems; `{STOP}/` has {n_sfiles} files "
               "of statements and of printed algorithms. The comments of the Lean files cite a work by a key in "
               f"square brackets, `[Reg09, Theorem 3.1]`: {len(KEYS)} keys, {n_cites} times. The README of "
               "`proof/QLStatement/` says the keys “are those of the papers' bibliographies”, but for "
               f"{COUNTS[0]} it lists, and names {COUNTS[1]} works cited in proofs only. **The bibliographies are "
               "in the papers, PDF files, which this diagram does not read**: what work a key stands for is said "
               "here only in the folder's own words, and no key is checked against a bibliography. **No Lean was "
               "built**: a card says what a folder holds and who imports it, not that a cited result is proved.",
               W, f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`: the files of `{TOP}/` and `{STOP}/`, "
               "their titles, heads, declarations and `import` lines; the comments of all "
               f"{len(p.files):,} Lean files for the keys; `{name}`, “Keys of cited works”; `docs/departures.md` "
               f"and the other {len(docs) - 2} Markdown documents of the folder for the papers' keys. The colours "
               "and the reading of a key are the diagram's own.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0

    def src(k, limit=60, strip=""):
        return linked(p.file_url(k), code(k.removeprefix(strip) + ".lean", limit))

    def doc(nm):
        return linked(p.doc_url(nm), f"`{lat.FOLDER}/{nm}`")

    def tree(q):
        return f"{p.tree}/{q}"

    def counted(cnt, fmt=lambda q: f"`{q}/`"):
        return ", ".join(f"{fmt(q)} {v}" for q, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))

    # ---------------------------------------------------------------------------------- band 1: what is said
    y = band(c, X0, c.y, "1 · What the folder says of the works it cites, and how this diagram reads a citation",
             "Two cards of quotations, each paragraph whole, and one of the diagram's own.")
    qw = (WW - 2 * G) / 3
    quoted = [
        dict(name="Keys of cited works", accent="grey", pill="quoted", formula=[], say=rich(r["keys"]),
             foot=[f"{doc(name)}, the section “Keys of cited works”, whole"]),
        dict(name="Cited subroutines", accent="grey", pill="quoted", formula=[],
             say=rich(re.sub(r"^\*\*Cited subroutines\.\*\*\s*", "", bullet)),
             bullets=[f"**The README of `proof/QLStatement/`, “Three tiers”, in its third item:** "
                      + rich(next(s_ + "." for s_ in r["tiers"][2][1].split(". ")
                                  if s_.startswith("`Base/Routines` has the routines")))],
             foot=[f"{doc('docs/departures.md')}, “In all papers”, the bullet “Cited subroutines”, whole; "
                   f"{doc(name)}, one sentence"]),
    ]
    reading = [
        "**A citation** is, for this diagram, a key in square brackets in a comment of a Lean file: a word of "
        "letters that opens with a capital and ends with two digits and at most one small letter, where it opens "
        "a bracket (`[Reg09, Theorem 3.1]`) or follows another key inside one (`[GMSS99; AR05, Appendix A]`).",
        "**Counted apart:** a word of that shape in a comment outside brackets (`LS19, Section 10`, in a title), "
        "where no dot and name follow it; it can be a citation or the name of a namespace, and band 4 has it in "
        "a column of its own. **Not read:** a work cited by a name (`FIPS 204`); a word before a dot and a name "
        "(`Reg09.point`); anything in code, where a bracket opens with a namespace (`simp [Reg09.point]`). A "
        "work can be cited more often than its row says.",
        f"**A folder of `{TOP}/` is named with a key.** {len(FOLDERS) - len(no_key)} of the {len(FOLDERS)} names "
        "are keys the comments write in brackets; "
        + (", ".join(f"`{q}`" for q in no_key) + " is not, and is not of the shape of a key." if len(no_key) == 1
           else ", ".join(f"`{q}`" for q in no_key) + " are not.")
        + " That a folder holds the results of the work of its key is the folder's naming and the titles of its "
        "files; the diagram does not check it.",
    ]
    hh = max(max(node(c, 0, 0, qw, draw=False, **kw) for kw in quoted),
             c.card(0, 0, qw, "How a citation is read", reading, "red", size=S, draw=False))
    for i, kw in enumerate(quoted):
        node(c, X0 + i * (qw + G), y, qw, h=hh, **kw)
    c.card(X0 + 2 * (qw + G), y, qw, "How a citation is read", reading, "red", size=S, h=hh)
    y += hh + 70

    # ---------------------------------------------------------------------------------- band 2: the 20 folders
    none_paper = sorted(fo for fo, ps in paper_of.items() if not ps)
    y = band(c, X0, y, f"2 · The {len(FOLDERS)} folders of `{TOP}/`: {n_files} files, {n_decls:,} declarations, "
             f"{n_thms:,} theorems",
             "A card is a folder, in the order of the names. It has the folder's files, lines of code, "
             "declarations and theorems; in quotation marks, the titles of its first three files by path that "
             "have one; the `import` lines that name one of its files from outside it, by the folder of "
             "`proof/QL/` of the importing file (no file outside `proof/QL/` imports one); the files of "
             f"`{STOP}/` its files import; and how often the comments of the Lean files write its key. **A card "
             "has the colour of a paper where the folder of exactly one paper's proofs, `proof/QL/P01/` to "
             "`P04/`, imports it directly**, and is grey otherwise: "
             + ", ".join(f"{sum(1 for ps in paper_of.values() if ps == [n])} for paper {n}" for n in (1, 2, 3, 4))
             + f", {sum(1 for ps in paper_of.values() if len(ps) > 1)} for more than one paper, and "
             f"{len(none_paper)} that no paper's folder imports directly ("
             + ", ".join(f"`{q}`" for q in none_paper) + "), which other folders of the 20, `Named/` or "
             "`Consistency/` import. An import says that a file may use another, not what it uses.")
    y += c.legend(X0, y, [("box", lat.PAPER_ACCENT[n], f"imported by `proof/QL/P0{n}/` alone of the four", None)
                          for n in (1, 2, 3, 4)]
                  + [("box", "grey", "by more than one of the four, or by none", None)]) + 14
    cw = (WW - (PER_ROW - 1) * G) / PER_ROW
    cards = []
    for fo, ks in sorted(files_of.items()):
        nf, nd, nt = FOLDERS[fo]
        titles = [(k, p.files[k].title) for k in ks if p.files[k].title][:3]
        simp = sorted({i for k in ks for i in p.files[k].imports if i.startswith(STOP + "/")})
        bullets = [f"{nf} file{'s' if nf != 1 else ''}, {p.code_lines(ks):,} lines of code, {nd:,} declarations, "
                   f"{nt:,} of them theorems.",
                   "**Titles:** " + "; ".join(f"“{rich(t)}” ({src(k, 40, f'{TOP}/{fo}/')})" for k, t in titles)
                   + (f"; and {nf - len(titles)} more files" if nf > len(titles) else "") + ".",
                   "**Imported by:** " + counted(IMPORTS[fo]) + ".",
                   (f"**Imports of `{STOP}/`:** " + ", ".join(src(i, 44, STOP + "/") for i in simp) + "."
                    if simp else f"**Imports of `{STOP}/`:** none."),
                   (f"**Its key in comments:** {KEYS[fo][0]} times in {KEYS[fo][1]} files: "
                    + counted(places[fo]) + "." if fo in KEYS else
                    "**Its key in comments:** the name is not of the shape of a key, and is not counted.")]
        ps = paper_of[fo]
        cards.append(dict(name=fo, accent=lat.PAPER_ACCENT[ps[0]] if len(ps) == 1 else "grey", formula=[],
                          pill=f"{nf} file{'s' if nf != 1 else ''}", bullets=bullets, title_mono=True,
                          anchor=f"{TOP}/{fo}".replace("/", "."),
                          foot=[linked(tree(f"{TOP}/{fo}"), code(f"{TOP}/{fo}/", 60))]))
    for i in range(0, len(cards), PER_ROW):
        row = cards[i:i + PER_ROW]
        hh = max(node(c, 0, 0, cw, draw=False, **kw) for kw in row)
        for j, kw in enumerate(row):
            node(c, X0 + j * (cw + G), y, cw, h=hh, **kw)
        y += hh + 40
    y += 40

    # ---------------------------------------------------------------------------------- band 3: the statements
    s_importers = collections.Counter()
    for k in smine:
        for u in by_importer[k]:
            s_importers[place(u)] += 1
    y = band(c, X0, y, f"3 · The {n_sfiles} files of `{STOP}/`: what is stated of the cited works, and their "
             "printed algorithms",
             "A row is a file, by path: the files directly in the folder, which the README of "
             "`proof/QLStatement/` counts in its main line where a file of the main theorems reaches them, then "
             "`Lemmas/`, then `Text/`, the algorithms as texts. It has the lines after the licence header, the "
             "declarations, the `import` lines that name it by where the importing file stands (a folder of "
             "`proof/QL/`, or `QLStatement/` with the folder under it), and the first paragraph of the comment at "
             "its head, cut at a sentence end where it is long: the folder's own words on the work. A row has a "
             "paper's colour where files of exactly one paper's folders, `proof/QLStatement/P0n/` or "
             "`proof/QL/P0n/`, import it directly. The three groups have the lines the README of "
             "`proof/QLStatement/` gives in the row `Cited` of its table of lines. "
             f"In all, {sum(s_importers.values())} `import` lines name one of the {n_sfiles} files: "
             + counted(s_importers) + ". The statements of papers 1 to 4 in `proof/QLStatement/` import "
             + ", ".join(f"{sum(1 for k in smine if any(u.startswith(f'proof/QLStatement/P0{n}/') for u in by_importer[k]))}"
                         f" of the files for paper {n}" for n in (1, 2, 3, 4)) + ", directly.")
    tw = [470, 90, 130, 560, 0]
    tw[4] = WW - sum(tw)
    rows = []
    for part, (nf, nl, nd) in FILES.items():
        rows.append({"group": (f"`{STOP}/{part}/`" if part else f"Directly in `{STOP}/`")
                              + f" · {nf} files · {nl:,} lines · {nd} declarations", "accent": "grey"})
        for k in [q for q in smine if spart(q) == part]:
            f = p.files[k]
            ps_ = paragraphs(f.head)
            imp = collections.Counter(place(u) for u in by_importer[k])
            pp = sorted({int(q[-1]) for q in imp if re.fullmatch(r"(QLStatement/)?P0\d", q)})
            rows.append({"cells": [src(k, 46, STOP + "/"), str(f.own_lines), str(len(f.decls)),
                                   counted(imp) if imp else "no file", abridge(rich(ps_[0]), 430) if ps_ else ""],
                         "accent": lat.PAPER_ACCENT[pp[0]] if len(pp) == 1 else "grey"})
    y += c.table(X0, y, [(f"File, under `{STOP}/`", tw[0]), ("Lines", tw[1]), ("Declarations", tw[2]),
                         ("`import` lines that name it, by place", tw[3]),
                         ("The comment at its head, first paragraph", tw[4])], rows, size=S) + 80

    # ---------------------------------------------------------------------------------- band 4: the keys
    ordered = sorted(KEYS, key=lambda q: (-KEYS[q][0], q))
    with_folder = [q for q in ordered if q in FOLDERS]
    top_no_folder = [q for q in ordered if q not in FOLDERS][:3]
    once = sum(1 for v in KEYS.values() if v[0] == 1)
    y = band(c, X0, y, f"4 · The {len(KEYS)} keys the comments write in brackets, {n_cites} times, and the README's "
             "note on each",
             "A row is a key, the most written first, in two tables of about one height. It has how often the comments write it "
             "in brackets and in how many files; how often they write it outside brackets; where the bracketed ones "
             "stand, by the folder of `proof/QL/` or by the library; the files and folders of "
             f"`{lat.FOLDER}/` named with it, a folder with `/` after it; and what the README's section “Keys of "
             f"cited works” says of it, in its words. **{len(with_folder)} keys have a folder in `{TOP}/`**; the "
             "most written without one are " + ", ".join(f"`{q}` ({KEYS[q][0]} times)" for q in top_no_folder)
             + f". {once} keys are written once. **{len(bare)} of the keys are also written outside brackets, "
             f"{sum(bare.values())} times**, `{max(bare, key=bare.get)}` {max(bare.values())} times against "
             f"{KEYS[max(bare, key=bare.get)][0]} in brackets; and {len(never)} words of the shape of a key stand in "
             "comments and in no bracket: " + ", ".join(f"`{q}` ({n} times)" for q, n in never.items())
             + ". `P01` to `P04`, the folder's names for the four papers, are of that shape and are not counted. "
             "**Each of the {COUNTS[0]} keys the README gives a different key of "
             f"the papers for is written by the comments, and no Lean file writes a papers' key of the "
             f"{COUNTS[0]}**; "
             + "; ".join(f"{' and '.join(doc(d) for d in ds)} writes `{b}`, where the Lean files write `"
                         + next(a for a, (b2, _) in ours.items() if b2 == b) + "`"
                         for b, ds in ELSEWHERE.items())
             + f". **The {COUNTS[1]} works the README says are cited in proofs only are written in files of "
             f"`proof/QL/` alone**; so are {len(quiet)} other keys, which the README does not list: by its first "
             "sentence they would be keys of the papers' bibliographies, which the diagram cannot check.")
    kw_ = [110, 80, 60, 90, 500, 480, 0]
    tw_all = (WW - G) // 2
    kw_[6] = tw_all - sum(kw_)

    def key_rows(qs):
        out = []
        for q in qs:
            nf_ = sorted(named_for.get(q, ()))
            if q in ours:
                b, n = ours[q]
                note = f"“{q} = {b}" + (f" of paper {n}" if n else "") + "”: the papers' key differs"
            elif q in only:
                note = f"cited in proofs only: “{q} ({only[q]})”"
            else:
                note = ""
            out.append({"cells": [
                (linked(tree(f"{TOP}/{q}"), f"`{q}`") if q in FOLDERS else f"`{q}`"), str(KEYS[q][0]),
                str(KEYS[q][1]), str(bare.get(q, "")), counted(places[q], lambda s_: f"`{s_}/`"),
                " · ".join(linked(tree(path) if is_dir else p.file_url(path),
                                  code(path.removeprefix("proof/") + ("/" if is_dir else ".lean"), 58))
                           for path, is_dir in nf_),
                note], "accent": "amber" if q in ours else "red" if q in only else "grey"})
        return out

    cols = [("Key", kw_[0]), ("In brackets", kw_[1]), ("Files", kw_[2]), ("Outside brackets", kw_[3]),
            ("Where in brackets, by folder of `proof/QL/` or library", kw_[4]),
            ("Files and folders named with it, under `proof/`", kw_[5]), ("The README's note", kw_[6])]
    half = min(range(1, len(ordered)), key=lambda i: (abs(                 # the split that evens the two heights
        c.table(0, 0, cols, key_rows(ordered[:i]), size=S, draw=False)
        - c.table(0, 0, cols, key_rows(ordered[i:]), size=S, draw=False)), i))
    h1 = c.table(X0, y, cols, key_rows(ordered[:half]), size=S)
    h2 = c.table(X0 + tw_all + G, y, cols, key_rows(ordered[half:]), size=S)
    y += max(h1, h2) + 60
    body = [
        f"**Checked at build time:** the {len(FOLDERS)} folders with their files, declarations and theorems, and "
        f"the `import` lines that name them, by place; the {n_sfiles} statement files by folder; the {len(KEYS)} "
        f"keys with how often and in how many files the comments write each, in brackets and outside; that the README lists {COUNTS[0]} "
        f"differences and {COUNTS[1]} works cited in proofs only, that the comments write each of those "
        f"{sum(COUNTS)} keys, that no Lean file writes one of the {COUNTS[0]} papers' keys, which other document "
        f"does, and that the {COUNTS[1]} are written in `proof/QL/` alone.",
        "**Not checked:** the bibliographies. No PDF is read, so no key is set beside a work's authors, title or "
        "year but in the folder's own words, and whether a key is a key of a paper is not known to the diagram. "
        "That a folder or a statement file holds what the cited work proves or prints; that a comment cites the "
        "work for what it says. No Lean was built.",
        f"**Not drawn:** the {n_files} files of `{TOP}/` one by one, and their declarations; `proof/QL/P02/Cited/`, "
        "`proof/QL/Consistency/Cited/` and `proof/QL/Named/Cited*.lean`, which also bear the word; links to the "
        "works themselves, which need the bibliographies and are left to a reader of the papers.",
    ]
    cw2 = (WW - 2 * G) / 3
    hh = max(c.card(0, 0, cw2, "Read: this diagram", [b], "red", size=S, draw=False) for b in body)
    for i, b in enumerate(body):
        c.card(X0 + i * (cw2 + G), y, cw2, "Read: this diagram" if i == 0 else
               "Read: what is not checked" if i == 1 else "Read: what is not drawn", [b], "red", size=S, h=hh)
    return c
