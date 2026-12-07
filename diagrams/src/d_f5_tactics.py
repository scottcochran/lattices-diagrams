"""F5 — How the proof is written: the tactic steps of the Lean source, by family and by word.

Reads src/lean-tactics.json (lat.read_tactics), written by tools/tactics.py from the text of every `.lean` file of
the folder lattices/ at LATTICES_COMMIT with the proof-posters plugin's count-tactics.py: the words that open
tactic steps, sorted into the families of tools/tactic-families.toml. Nothing was elaborated, so a count is of
words as written. Laid out as the families, each family's words, the words used most, the tactics the folder's
own files declare, the steps that close a goal without a checked proof or ask the editor for one, and what no
family holds. The build fails if the totals (TOTALS), the steps by family (COUNTS), the words used most (TOP),
the folder's own tactics (OWN), those findings (FINDINGS) or the steps of what was counted by eye (EYE) differ
from what is recorded here."""
import collections

import lat
from cards import band
from lat import code, linked
from lib import Canvas
from tactics import FAMILY_ACCENT, bars, fmt, pct, source

ID, SLUG = "F5", "tactics"

W = 3400
G = 64
S = 13.5
# The totals of the count, as recorded when this poster was written.
TOTALS = {"files": 4328, "declarations": 90551, "declarations_with_by": 48569, "tactic_declarations": 48568,
          "steps": 351458, "classified": 349321, "unclassified": 2137, "unclassified_words": 1041,
          "sorry_tokens": 385}
# The steps of each family, the largest first.
COUNTS = {"structure": 185709, "simp": 45438, "rewriting": 41134, "order": 32062, "own": 12090,
          "combinators": 9092, "algebra": 7382, "search": 6916, "logic": 4010, "casts": 3359, "analysis": 1744,
          "trust": 385, "left-in": 0}
# The twelve words with the most steps, in order.
TOP = ["have", "rw", "exact", "simp", "obtain", "refine", "omega", "simpa", "<;>", "positivity", "poly", "rintro"]
# The tactic words the folder's files declare: words, declarations of them, by the keyword of each word's first
# declaration, the words that open a step somewhere, and the steps they open.
OWN = {"words": 73, "declared": 77, "syntax": 29, "macro": 35, "elab": 9, "seen": 57, "steps": 12090}
# Every step of the families trust and left-in, by file and word: (steps, declarations).
FINDINGS = {
    ("Challenge/Machine.lean", "sorry"): (63, 63),
    ("Challenge/Paper1.lean", "sorry"): (185, 185),
    ("Challenge/Papers2to4.lean", "sorry"): (137, 137),
}
# What was read by eye when this poster was written, with the count's figure for each. The first is the
# declaration with the most steps; by eye it has one fewer, 188. The next five are theorems Comparator is given.
# The last four are words that are a tactic and also a name: the steps the count gives the word, of which, by
# eye, 10, 2, 42 and 13 are the tactic.
EYE = {
    "QL.Pointer.steps_markC": 189,
    "QL.P03.theorem_B_asymptotic": 41, "QL.P04.abstract_polynomialModuli": 8, "QL.P04.corollary_1_4a": 7,
    "QL.P04.corollary_8_3": 5, "QL.P04.theorem_1_2": 0,
    "fits": 17, "entry": 5, "powers": 43, "push": 15,
}
TOP_N = 30


def build():
    p = lat.load()
    tc = lat.read_tactics()
    t, fams = tc["totals"], tc["families"]
    words = sorted(((w, f, x) for f, fe in fams.items() for w, x in fe["words"].items()),
                   key=lambda z: (-z[2]["steps"], z[0]))
    own = tc["own"]
    how = collections.Counter(o["how"] for o in own)
    named = {x["name"]: x for x in tc["named"]}
    step_of = {w: x["steps"] for w, _, x in words}
    got = {
        "TOTALS": t,
        "COUNTS": {k: f["steps"] for k, f in fams.items()},
        "TOP": [w for w, _, _ in words[:12]],
        "OWN": {"words": len(own), "declared": sum(o["declared"] for o in own), "syntax": how["syntax"],
                "macro": how["macro"], "elab": how["elab"], "seen": sum(1 for o in own if o["steps"]),
                "steps": sum(o["steps"] for o in own)},
        "FINDINGS": {(x["file"], x["word"]): (x["steps"], x["declarations"]) for x in tc["findings"]},
        "EYE": {k: (tc["longest"][0]["steps"] if k == tc["longest"][0]["declaration"] else
                    named[k]["steps"] if k in named else step_of.get(k)) for k in EYE},
    }
    for name, want in (("TOTALS", TOTALS), ("COUNTS", COUNTS), ("TOP", TOP), ("OWN", OWN), ("FINDINGS", FINDINGS),
                       ("EYE", EYE)):
        if got[name] != want or list(got[name]) != list(want):
            raise ValueError(f"F5: {name} is {got[name]}, written for {want}: re-read lean-tactics.json and the "
                             "poster's sentences" + (", and count by eye again" if name == "EYE" else ""))
    if sorted(set(FAMILY_ACCENT) - {"unclassified"}) != sorted(fams):
        raise ValueError(f"F5: the families are {sorted(fams)}, the poster colours {sorted(FAMILY_ACCENT)}")
    if got["OWN"]["steps"] != fams["own"]["steps"] or sorted(o["word"] for o in own) != \
            sorted(list(fams["own"]["words"]) + fams["own"]["never"]):
        raise ValueError("F5: the words of the family `own` are not the words lean-tactics.json says the folder "
                         "declares")
    # band 6 says where every `sorry` is: one in each theorem of the three Challenge files, and nowhere else
    challenge = {c["challenge"] + ".lean": len(c["names"]) for c in p.configs}
    if {f: n for (f, _), (n, _) in FINDINGS.items()} != challenge or t["sorry_tokens"] != sum(challenge.values()) \
            or tc["areas"]["Challenge"]["steps"] != t["sorry_tokens"]:
        raise ValueError("F5: band 6 says every trust step is the `sorry` of a theorem of a Challenge file, and "
                         f"that the token occurs nowhere else; the files have {challenge} theorems and the token "
                         f"occurs {t['sorry_tokens']} times")
    others = [q for q, f in p.files.items() if f.library != "Challenge"]
    if p.count_code(r"(?<![\w'.])sorry(?![\w'?!])", others):
        raise ValueError("F5: band 6 says no file outside Challenge holds the word `sorry` in its code; the "
                         "reader finds one")
    steps, ntac = t["steps"], t["tactic_declarations"]
    added = {f: list(e["added"]) for f, e in fams.items() if f != "own"}
    n_added = sum(len(x) for x in added.values())
    axioms = sorted({a for c in p.configs for a in c["axioms"]})

    c = Canvas(ID, "How the proof is written: the tactic steps of the Lean source, by family and by word",
               "A Lean proof is written as tactics and checked as a term. The term is what the kernel sees; the "
               "tactics are only in the source. This diagram reads them there. The "
               f"{fmt(t['files'])} `.lean` files of the folder hold {fmt(t['declarations'])} declarations, "
               f"{fmt(t['declarations_with_by'])} of them with a tactic block, and {fmt(steps)} tactic steps. A "
               "**step** is the word that opens it, as written: `simp`, `rw`, `exact`. Each word is sorted into "
               f"one of {len(fams)} **families**, which are this diagram's grouping and not Lean's. One family is "
               f"of another kind: `own` holds the {len(own)} tactics that the folder's own files declare, which "
               f"open {fmt(fams['own']['steps'])} steps. **Nothing was elaborated and no Lean was built**: a count "
               "is of words in the text, by a lexical rule, and says how the proof is written, not what a tactic "
               "did or how hard a step is.",
               W, f"`diagrams/src/lean-tactics.json`, counted from every `.lean` file of the folder `{lat.FOLDER}/` "
               f"of `{lat.REPO}` at {p.commit} by rule {tc['rule']} of `count-tactics.py` in the `proof-posters` "
               "plugin (version 0.5.0), and sorted by `tools/tactic-families.toml` (sha256 "
               f"{tc['families_sha256'][:12]}…), the plugin's families with {n_added} words and the family `own` "
               "added here; the three comparator configurations for the axioms they permit. Every count is the "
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
        "**A step** is counted where the text starts one: after `by`, on a new line at the column of its block, "
        "after `;`, `<;>` or a bullet, and after a combinator such as `try`. A line indented further continues "
        "the step above. So `nlinarith [h1, h2]` is one step whatever it searches, and `simp` is one step "
        "whether it closes one goal or forty.",
        "**Not counted**: a proof written as a term, with no `by`; a tactic run inside another (the `simp` that "
        "`field_simp` calls); what a macro expands to, so a step of the folder's own `poly` is one step whatever "
        "it runs. **Miscounted**: a structure field written with arguments after a tactic block, and a term "
        "that opens a continued line, are read as steps, and land in band 7 or, where the word is also a "
        "tactic's, in its family. `count-tactics.py` states the rule and each such case.",
        "**A family** groups words by the kind of move: `ring` and `field_simp` normalise an identity, "
        "`linarith` and `positivity` prove an inequality. The sentence under each family in band 3 is the "
        f"grouping's own. The grouping is the plugin's, with {n_added} words added here that these files write "
        "and the plugin's file lacks; band 3 names them. Whether a word of those families is Lean's or "
        "Mathlib's is not shown: the count does not read it. **The family `own`** groups by where a word comes "
        "from instead: band 5 says how it is read from the files.",
    ]
    nums = [
        f"**{fmt(t['declarations'])} declarations** in {fmt(t['files'])} files, by the rule's count of "
        "declarations, which also counts an `example`, an `opaque` and an `axiom` and so is not the count of "
        f"the other diagrams; **{fmt(t['declarations_with_by'])}** "
        f"({pct(t['declarations_with_by'], t['declarations'])}) have a tactic block. The others are "
        "definitions, structures, and proofs written as terms.",
        f"**{fmt(steps)} steps**, {fmt(t['classified'])} in a family ({pct(t['classified'], steps)}); "
        f"{fmt(t['unclassified'])} under {fmt(t['unclassified_words'])} words that no family holds.",
        f"**{fmt(steps // ntac)} steps** to a declaration with a tactic block, on average, rounded down. "
        "Diagram F6 gives the spread, and where in the folder the steps are.",
        f"**Checked by eye** against the count when this diagram was written: `QL.Pointer.steps_markC`, the "
        f"declaration with the most steps ({EYE['QL.Pointer.steps_markC']} by the rule and 188 by eye: the rule "
        "takes the name `steps_flag`, which opens a continued line of a term, for a step), and five theorems "
        "Comparator is given, where the two agree: "
        + ", ".join(f"`{n}` ({EYE[n] or 'none: its proof is a term'})" for n in list(EYE)[1:6]) + ".",
    ]
    hk = max(c.card(0, 0, span(3), "How to read the diagram", key, draw=False, size=S),
             c.card(0, 0, span(2), "The source in numbers", nums, draw=False, size=S))
    c.card(colx(0), y, span(3), "How to read the diagram", key, "grey", h=hk, size=S, tint=False)
    c.card(colx(3), y, span(2), "The source in numbers", nums, "teal", h=hk, size=S, tint=False)
    y += hk + 50

    # ---------------------------------------------------------------------------------- the families
    top3 = list(fams)[:3]
    y = band(c, X0, y, f"2 · The {len(fams)} families",
             "Each family's steps, to scale, with its share of all steps and the share of the declarations with a "
             f"tactic block that hold at least one of its steps. The first three, {top3[0]}, {top3[1]} and "
             f"{top3[2]}, hold {pct(sum(fams[f]['steps'] for f in top3), steps)} of the steps.")
    y += bars(c, X0, y, WW, [(f, e["steps"], FAMILY_ACCENT[f],
                              f"{fmt(e['steps'])} steps · {pct(e['steps'], steps)} · in "
                              f"{pct(e['declarations'], ntac)} of declarations") for f, e in fams.items()],
              labelw=200, rowh=34, textw=430) + 50

    # ---------------------------------------------------------------------------------- each family's words
    y = band(c, X0, y, "3 · Each family's words",
             "Every word of the family that the files use, with its steps, and the family's words they never use. "
             "The first sentence of each card is the grouping's description of the family; the last names the "
             "words added to the family in this repository. The family `own` is in band 5.")
    order = [f for f in fams if f != "own"]
    for i0 in range(0, len(order), 4):
        row = order[i0:i0 + 4]
        cw = (WW - 3 * G) / 4
        bodies = []
        for f in row:
            e = fams[f]
            body = [f"**The grouping says** it {e['say']}."]
            if e["words"]:
                body.append(" · ".join(f"`{w}` {fmt(v['steps'])}" for w, v in e["words"].items()))
            body.append(("**Never used:** " + ", ".join(f"`{w}`" for w in e["never"])) if e["never"]
                        else "**Every word of the family is used.**")
            body.append(("**Added here:** " + ", ".join(f"`{w}`" for w in added[f])) if added[f]
                        else "**No word added here.**")
            bodies.append(body)
        h = max(c.card(0, 0, cw, f, b, draw=False, size=S) for f, b in zip(row, bodies))
        for i, (f, b) in enumerate(zip(row, bodies)):
            acc = FAMILY_ACCENT[f] if FAMILY_ACCENT[f] != "faint" else "grey"
            c.card(X0 + i * (cw + G), y, cw, f"{f} · {fmt(fams[f]['steps'])} steps", b, acc, h=h, size=S, tint=False)
        y += h + 28
    y += 22

    # ---------------------------------------------------------------------------------- the words used most
    y = band(c, X0, y, f"4 · The {TOP_N} words used most",
             f"They hold {pct(sum(v['steps'] for _, _, v in words[:TOP_N]), steps)} of all steps. The bar is the "
             "word's steps, in its family's colour, both columns to the scale of the first word; the last figure "
             "is the share of declarations with a tactic block that use the word at least once.")
    half = TOP_N // 2
    hw = (WW - G) / 2
    for i in range(2):
        part = words[i * half:(i + 1) * half]
        bars(c, X0 + i * (hw + G), y, hw,
             [(w, v["steps"], FAMILY_ACCENT[f],
               f"{fmt(v['steps'])} · {pct(v['steps'], steps)} · {f} · in {pct(v['declarations'], ntac)}")
              for w, f, v in part], labelw=170, mono=True, top=words[0][2]["steps"], textw=400)
    y += half * 30 + 50

    # ---------------------------------------------------------------------------------- the folder's own tactics
    seen = [o for o in own if o["steps"]]
    never = [o for o in own if not o["steps"]]
    libs = collections.Counter(p.files[o["file"][:-len(".lean")]].library for o in own)
    y = band(c, X0, y, f"5 · The {len(own)} tactics the folder's own files declare",
             "A word is in the family `own` when a file of the folder declares it as a tactic: a line that opens "
             "with `syntax`, `macro` or `elab`, after any attribute and `local`, `scoped` or `private`, whose "
             "head ends with `: tactic`. The word is the first quoted string of that head. This is read from the "
             "text by `tools/tactics.py`, which stops unless the words it finds are the words of the family; the "
             "build checks that each word stands in such a line at the file and line given here. What a word "
             "expands to or runs is not read. A file and line opens the declaration in the source.")
    third = (len(own) + 2) // 3
    tw = (WW - 2 * 28) / 3
    ocols = [("Word", 190, {"mono": True}), ("By", 80, {"mono": True}),
             ("First declared at", tw - 190 - 80 - 90 - 130 - 80),
             ("Steps", 90), ("Declarations with one", 130), ("Times declared", 80)]
    oh = 0
    for i in range(3):
        part = own[i * third:(i + 1) * third]
        rows = [[o["word"], o["how"], linked(source(p, o["file"], o["line"]), code(f"{o['file']}:{o['line']}", 70)),
                 fmt(o["steps"]) if o["steps"] else "none", fmt(o["declarations"]) if o["steps"] else "",
                 str(o["declared"])] for o in part]
        oh = max(oh, c.table(X0 + i * (tw + 28), y, ocols, rows, size=S))
    y += oh + 28
    said = [
        f"**{len(own)} words in {OWN['declared']} declarations**: by the keyword of a word's first declaration "
        f"in path order, {how['macro']} with `macro`, {how['syntax']} with `syntax` and {how['elab']} with "
        "`elab`. By the library of that file: "
        + ", ".join(f"{n} in {k}" for k, n in sorted(libs.items(), key=lambda kv: (-kv[1], kv[0]))) + ".",
        f"**{len(seen)} of them open a step** somewhere in the folder, {fmt(fams['own']['steps'])} steps in all, "
        f"{pct(fams['own']['steps'], steps)} of the steps, in {pct(fams['own']['declarations'], ntac)} of the "
        f"declarations with a tactic block. `{seen[0]['word']}` and `{seen[1]['word']}` hold "
        f"{pct(seen[0]['steps'] + seen[1]['steps'], fams['own']['steps'])} of them.",
        f"**{len(never)} open no step** where the rule looks: "
        + ", ".join(f"`{o['word']}`" for o in never) + ". The count does not say that they are unused: a word "
        "written inside another tactic's macro, or after another word on its line, opens no step.",
        "**A word that is also a name is counted where a step is due.** Read by eye when this diagram was "
        f"written: of the {EYE['fits']} steps of `fits`, 10 are the tactic and 7 a field or a hypothesis of that "
        f"name; of the {EYE['entry']} of `entry`, 2; of the {EYE['powers']} of `powers`, 42. The same holds in "
        f"another family: of the {EYE['push']} steps of `push`, 13 are `push Not`. The other words were not "
        "read so.",
        "**Not found by this reading**: a tactic declared another way than by these three keywords with a "
        "quoted word, and the folder's own attributes, terms and commands, which are not tactics (band 7 counts "
        "the attributes).",
    ]
    y += c.card(X0, y, WW, "Read with care", said, "red", size=S, tint=False) + 50

    # ---------------------------------------------------------------------------------- trust and left-in
    y = band(c, X0, y, "6 · Steps that close a goal unchecked, and searches left in",
             "Two families are findings and not styles. **trust**: `sorry`, `admit` and `native_decide` close a "
             "goal without a proof the kernel checks. **left-in**: `exact?`, `simp?` and the like ask the editor "
             "for a proof, and are normally replaced by its answer.")
    trust = [x for x in tc["findings"] if x["family"] == "trust"]
    left = [x for x in tc["findings"] if x["family"] == "left-in"]
    lw = WW * 0.5
    frows = [{"cells": [x["word"], f"`{x['file']}`", fmt(x["steps"]), fmt(x["declarations"]),
                        linked(source(p, x["file"], x["line"]), code(x["first"], 60))], "accent": "amber"}
             for x in trust + left]
    fh = c.table(X0, y, [("Word", 110, {"mono": True}), ("File", 330), ("Steps", 100),
                         ("Declarations with one", 150), ("The first of them", lw - 110 - 330 - 100 - 150)],
                 frows, size=S)
    rx = X0 + lw + G
    said = [
        f"**{fmt(t['sorry_tokens'])} trust steps, all `sorry`, in three files**, those of the library "
        "`Challenge`. Each theorem there is stated with `sorry` for its proof: the files pose what the tool "
        f"Comparator is to compare, and diagram R1 shows how. The token `sorry` occurs {fmt(t['sorry_tokens'])} "
        f"times in the folder's `.lean` files, the same steps, one in each of the {fmt(len(p.statements))} "
        "theorems the three configurations name, and in the code of no other file.",
        ("**No left-in step.** Never used: " + ", ".join(f"`{w}`" for w in fams["left-in"]["never"]) + ".")
        if not left else f"**{len(left)} left-in steps**, listed on the left.",
        "**Never used** of the family trust: " + ", ".join(f"`{w}`" for w in fams["trust"]["never"]) + ".",
        "**The check that counts** is not this one. A word in the text is a hint; the axioms a theorem's term "
        "rests on are the fact, and Lean reports them only after a build. The comparator configurations permit "
        + ", ".join(f"`{a}`" for a in axioms) + ". No Lean was built here and Comparator was not run, so this "
        "diagram confirms nothing about axioms; it found no word in the source that says otherwise. Diagram F7 "
        "draws the axioms a build of the folder reported.",
    ]
    sh = c.card(rx, y, X1 - rx, "What was found", said, "amber", size=S, tint=False)
    y += max(fh, sh) + 50

    # ---------------------------------------------------------------------------------- unclassified, attributes
    rest, arest = tc["unclassified_rest"], tc["attributes_rest"]
    y = band(c, X0, y, "7 · What no family holds, and the attributes",
             f"Left: the {len(tc['unclassified'])} words with the most steps that no family holds, of "
             f"{fmt(t['unclassified_words'])}. They are of two kinds, not told apart here: tactics the grouping "
             "lacks, and words the rule misreads as steps, such as the fields `map_smul'` and `right_inv` of a "
             "structure, or a name with a capital that opens a continued line. Right: the attributes written "
             "most, counted where the text writes `@[…]` or `attribute […]`; some are the folder's own, which "
             "this count does not tell from Lean's.")
    uw = WW * 0.62
    un = tc["unclassified"]
    third = (len(un) + 2) // 3
    tw = (uw - 2 * 24) / 3
    uh = 0
    for i in range(3):
        part = un[i * third:(i + 1) * third]
        rows = [[x["word"], fmt(x["steps"]), fmt(x["declarations"])] for x in part]
        if i == 2:
            rows.append([f"… {fmt(rest['words'])} more", fmt(rest["steps"]), ""])
        uh = max(uh, c.table(X0 + i * (tw + 24), y, [("Word", tw - 130 - 150, {"mono": True}), ("Steps", 130),
                                                     ("Declarations", 150)], rows, size=S))
    ax = X0 + uw + G
    aw = (X1 - ax - 24) / 2
    at = tc["attributes"]
    ahalf = (len(at) + 1) // 2
    ah = 0
    for i in range(2):
        arows = [[x["attribute"], fmt(x["uses"])] for x in at[i * ahalf:(i + 1) * ahalf]]
        if i == 1:
            arows.append([f"… {fmt(arest['attributes'])} more", fmt(arest["uses"])])
        ah = max(ah, c.table(ax + i * (aw + 24), y, [("Attribute", aw - 170, {"mono": True}), ("Times written", 170)],
                             arows, size=S))
    y += max(uh, ah) + 50
    return c
