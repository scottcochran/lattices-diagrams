"""R4 — Paper 3, statement by statement: the 19 propositions of PaperDefs/P03.lean that state the paper's main
results, and the 32 notions of the same file they are written in.

Every card is a declaration of the file, read at build time (lat.py): its text whole, its docstring whole. An
arrow from A to B says that the text of B names A, as lat.Proof.resolve reads a name. The records are checked as
R3's are; the drawing is paper.py's, which R3 shares."""
import types

import paper

ID, SLUG = "R4", "paper3"

W = 3400
G = 96                    # a gutter between two statements carries up to 18 arrows
S = 13.5
VG = 132                  # between two rows of the graph: the lane the arrows turn in

PAPER = 3
FILE = "PaperDefs/P03"
NS = "QL.P03."            # the namespace of every declaration of the file; the cards and the records leave it out

# The headings of the file after its title, (level, title, accent) in the file's order. The accents are the
# diagram's own; a card takes the accent of the last heading above its declaration. The two headings that have
# sections under them and no declaration of their own take the colour of their first section.
SECTIONS = [
    (2, "Quantum algorithms that use a circuit", "blue"),
    (3, "Programs on the machine", "blue"),
    (3, "Coherent calls", "teal"),
    (2, "Distinguishers", "violet"),
    (3, "Circuits as distinguishers", "violet"),
    (3, "The distributions of Part 1", "pink"),
    (3, "LWE in Part 2", "red"),
    (2, "Preprocessing", "green"),
    (2, "Section 21: the two kinds of reductions in the hypotheses, and the conclusion", "grey"),
    (2, "Main theorems", "brown"),
    (2, "Further theorems", "amber"),
]
# The propositions under the last two headings, in the file's order: the 19 statements.
STATED = {
    "Main theorems": ["Theorem_A", "Abstract_converse", "Abstract_Regev", "Theorem_B", "Theorem_C", "Theorem_20_1",
                      "Corollary_18_9", "Abstract_exponents"],
    "Further theorems": ["Theorem_5_1", "Corollary_5_2", "Corollary_12_1", "Proposition_13_1", "Proposition_16_5",
                         "Overview_moduli", "Corollary_18_10", "Corollary_19_4", "Proposition_20_4", "Theorem_21_2",
                         "Corollary_21_3"],
}
# The declarations under a heading of statements that are not statements: two numbers Theorem 20.1 is written in.
AMONG = {"Main theorems": ["criticalRank", "hermiteExponent"]}
# Where each declaration of the file is drawn: (row, first column, columns), in a grid of six columns. The
# diagram's own. Rows 0 to 5 are the notions, rows 6 to 12 the statements, each two columns wide.
PLACE = {
    "roundedLWE": (0, 0, 1), "PublicKey": (0, 1, 1), "digits": (0, 2, 1),
    "circuitAnswer": (0, 3, 1), "IsDistinguisher": (0, 4, 1), "noiseModLattice": (0, 5, 1),
    "publicKeyLaw": (1, 0, 1), "encryptionLaw": (1, 1, 1), "publicKeyDigits": (1, 2, 1),
    "circuitAdvantage": (1, 3, 1), "ShortDual": (1, 4, 1), "fourierCoefficient": (1, 5, 1),
    "BreaksDecisionLWE": (2, 0, 1), "BreaksEncryption": (2, 1, 1), "FindsInTime": (2, 2, 1),
    "TwoForms": (2, 3, 1), "DecodesQuotient": (2, 4, 1), "IsDenseSublattice": (2, 5, 1),
    "withWidths": (3, 0, 1), "IsSolverUpToLength": (3, 1, 1), "SolvesInTime": (3, 2, 1),
    "TwoForms.FindsInLinearTime": (3, 3, 1), "AttacksLWE": (3, 4, 1), "criticalRank": (3, 5, 1),
    "Calls": (4, 0, 1), "IsBlackBox": (4, 1, 1), "IsLinearInGates": (4, 2, 1),
    "QuasiPolynomialTime": (4, 3, 1), "hermiteExponent": (4, 5, 1),
    "SolvesByCalls": (5, 0, 1), "SolvesLWEByCalls": (5, 1, 1), "ImprovesSIVP": (5, 2, 1),
    "Abstract_converse": (6, 0, 2), "Theorem_A": (6, 2, 2), "Theorem_5_1": (6, 4, 2),
    "Corollary_5_2": (7, 0, 2), "Abstract_Regev": (7, 2, 2), "Corollary_12_1": (7, 4, 2),
    "Theorem_B": (8, 0, 2), "Overview_moduli": (8, 2, 2), "Proposition_16_5": (8, 4, 2),
    "Corollary_18_10": (9, 0, 2), "Theorem_20_1": (9, 2, 2), "Proposition_20_4": (9, 4, 2),
    "Corollary_18_9": (10, 0, 2), "Corollary_19_4": (10, 2, 2), "Theorem_C": (10, 4, 2),
    "Abstract_exponents": (11, 0, 2), "Theorem_21_2": (11, 2, 2), "Corollary_21_3": (11, 4, 2),
    "Proposition_13_1": (12, 0, 2),
}
# The arrows, (named, namer): the text of the second names the first. 25 between two notions, 51 from a notion
# to a statement; no statement names another. Each was read against the file by eye on 2026.12.06.
EXPECTED = [
    ("AttacksLWE", "Corollary_18_10"), ("AttacksLWE", "Overview_moduli"), ("AttacksLWE", "Proposition_16_5"),
    ("AttacksLWE", "Theorem_20_1"), ("AttacksLWE", "Theorem_B"), ("BreaksDecisionLWE", "Corollary_12_1"),
    ("BreaksEncryption", "Abstract_Regev"), ("BreaksEncryption", "Corollary_12_1"), ("Calls", "SolvesByCalls"),
    ("Calls", "SolvesLWEByCalls"), ("DecodesQuotient", "Theorem_5_1"), ("FindsInTime", "SolvesInTime"),
    ("ImprovesSIVP", "Corollary_21_3"), ("ImprovesSIVP", "Theorem_21_2"), ("IsBlackBox", "Abstract_exponents"),
    ("IsDenseSublattice", "Theorem_5_1"), ("IsDistinguisher", "Abstract_converse"),
    ("IsDistinguisher", "BreaksDecisionLWE"), ("IsDistinguisher", "BreaksEncryption"),
    ("IsDistinguisher", "Corollary_5_2"), ("IsDistinguisher", "Theorem_A"), ("IsLinearInGates", "Corollary_21_3"),
    ("IsLinearInGates", "ImprovesSIVP"), ("IsSolverUpToLength", "Corollary_18_9"),
    ("IsSolverUpToLength", "IsBlackBox"), ("IsSolverUpToLength", "IsLinearInGates"),
    ("IsSolverUpToLength", "Proposition_20_4"), ("IsSolverUpToLength", "Theorem_20_1"),
    ("PublicKey", "encryptionLaw"), ("PublicKey", "publicKeyDigits"), ("PublicKey", "publicKeyLaw"),
    ("QuasiPolynomialTime", "Abstract_exponents"), ("QuasiPolynomialTime", "Corollary_21_3"),
    ("QuasiPolynomialTime", "Theorem_21_2"), ("ShortDual", "Theorem_5_1"), ("ShortDual", "Theorem_A"),
    ("SolvesByCalls", "Corollary_18_10"), ("SolvesByCalls", "Overview_moduli"),
    ("SolvesByCalls", "Proposition_16_5"), ("SolvesByCalls", "Proposition_20_4"), ("SolvesByCalls", "Theorem_20_1"),
    ("SolvesByCalls", "Theorem_B"), ("SolvesInTime", "Abstract_Regev"), ("SolvesInTime", "Corollary_12_1"),
    ("SolvesLWEByCalls", "Theorem_20_1"), ("TwoForms", "Corollary_5_2"), ("TwoForms", "Theorem_A"),
    ("TwoForms", "TwoForms.FindsInLinearTime"), ("TwoForms.FindsInLinearTime", "Corollary_5_2"),
    ("TwoForms.FindsInLinearTime", "Theorem_A"), ("circuitAdvantage", "Abstract_converse"),
    ("circuitAdvantage", "BreaksDecisionLWE"), ("circuitAdvantage", "BreaksEncryption"),
    ("circuitAdvantage", "Corollary_5_2"), ("circuitAdvantage", "Theorem_A"), ("circuitAnswer", "circuitAdvantage"),
    ("criticalRank", "Corollary_19_4"), ("criticalRank", "Theorem_20_1"), ("digits", "Abstract_converse"),
    ("digits", "BreaksEncryption"), ("digits", "Corollary_5_2"), ("digits", "Theorem_A"),
    ("digits", "publicKeyDigits"), ("encryptionLaw", "BreaksEncryption"),
    ("fourierCoefficient", "IsDenseSublattice"), ("hermiteExponent", "Theorem_20_1"),
    ("noiseModLattice", "Abstract_converse"), ("noiseModLattice", "Theorem_5_1"), ("noiseModLattice", "Theorem_A"),
    ("publicKeyDigits", "BreaksDecisionLWE"), ("publicKeyDigits", "BreaksEncryption"),
    ("publicKeyLaw", "BreaksDecisionLWE"), ("roundedLWE", "Corollary_5_2"), ("roundedLWE", "publicKeyLaw"),
    ("withWidths", "Calls"), ("withWidths", "IsBlackBox"),
]
# The printed numbers under which docs/INDEX.md lists a declaration of the file, by declaration. The document
# calls its lists a selection: 24 of the file's 51 declarations are in one, 27 in none.
INDEXED = {
    "Abstract_Regev": ["Remark 12.3"],
    "Abstract_converse": ["Theorem A"],
    "Abstract_exponents": ["Theorem 21.2"],
    "AttacksLWE": ["Definition 3.1"],
    "Corollary_12_1": ["Corollary 12.1"],
    "Corollary_18_10": ["Theorem B", "Corollary 18.10"],
    "Corollary_18_9": ["Fact 2.2", "Corollary 18.9"],
    "Corollary_19_4": ["Theorem C", "Corollary 19.4"],
    "Corollary_21_3": ["Corollary 21.3"],
    "Corollary_5_2": ["Theorem A", "Corollary 5.2"],
    "DecodesQuotient": ["Theorem 5.1"],
    "ImprovesSIVP": ["Theorem 21.2"],
    "IsDenseSublattice": ["Theorem 5.1"],
    "IsLinearInGates": ["Definition 21.1"],
    "Overview_moduli": ["Theorem B", "Remark 18.7"],
    "Proposition_13_1": ["Proposition 13.1"],
    "Proposition_16_5": ["Proposition 16.5"],
    "Proposition_20_4": ["Theorem 20.1", "Definition 20.2", "Proposition 20.4"],
    "Theorem_20_1": ["Theorem 20.1"],
    "Theorem_21_2": ["Theorem 21.2"],
    "Theorem_5_1": ["Theorem 5.1"],
    "Theorem_A": ["Theorem A"],
    "Theorem_B": ["Theorem B"],
    "Theorem_C": ["Theorem C"],
}
# The files of other libraries' folders whose declarations the file's text names, with the number of names.
OUTSIDE = {"CryptoDefs/Foundations": 1, "PaperDefs/Common/Circuits": 13, "PaperDefs/Common/Encodings": 6,
           "PaperDefs/Common/Lattices": 14, "PaperDefs/Common/Probability": 7, "PaperDefs/Common/Programs": 12}
# Lines of the file that open an `instance` without a name: none.
N_UNNAMED = 0
UNNAMED = ""
# The bullets of docs/departures.md under "Paper 3".
N_DEPARTURES = 4
# The references Lean records among the cards that are not arrows: the text of the second does not write the name
# of the first (src/lean-refs.json, read from a build). Each uses `publicKeyDigits` and writes no `PublicKey`.
RECORDED = [("PublicKey", "BreaksDecisionLWE"), ("PublicKey", "BreaksEncryption")]


def reading(ctx):
    """The end of band 2's header: how a name of this file is read, and what is not an arrow."""
    if ("TwoForms.FindsInLinearTime", "Theorem_A") not in EXPECTED or \
            ("PaperDefs/Common/Circuits", "QL.Common.AttacksLWE") not in ctx.outside["AttacksLWE"]:
        raise ValueError("R4: the header of band 2 gives `A.FindsInLinearTime` in `Theorem_A` and "
                         "`Common.AttacksLWE` in `AttacksLWE` as examples, and the names read no longer have them")
    return ("A name is read as the text writes it: under the namespaces around the declaration and those "
            "it opens, and `A.FindsInLinearTime` as `TwoForms.FindsInLinearTime` where the text binds "
            "`A : TwoForms`. That is a reading of the text, not Lean's resolution of the name; each arrow was also "
            "read against the file by eye when it was recorded. The names of Mathlib and of Lean are not read, "
            "and the fields of the structure `TwoForms` (`A.R`, `A.P`, `A.e`) are not cards. The text of the "
            "card `AttacksLWE` names `Common.AttacksLWE`, a declaration of `PaperDefs/Common/Circuits.lean` and "
            "not the card itself; band 1 counts it among the names of other files.")


def key(ctx):
    """The card beside the last statement: what the arrows into the statements show, counted."""
    named = {k: sorted(a for a, b in EXPECTED if b == k) for k in ctx.statements}
    none = [k for k in ctx.statements if not named[k]]
    if any(not ctx.outside[k] for k in none):
        raise ValueError("R4: a statement names no declaration at all; the key says each names those of other files")
    pair = ["AttacksLWE", "SolvesByCalls"]
    same = [k for k in ctx.statements if named[k] == pair]
    count = {}
    for a, b in EXPECTED:
        if b in named:
            count[a] = count.get(a, 0) + 1
    ranked = sorted(count.items(), key=lambda t: (-t[1], t[0]))
    top = [t for t in ranked if t[1] >= ranked[5][1]]          # the first six, and all that tie with the sixth
    most = max(len(v) for v in named.values())
    fullest = [k for k in ctx.statements if len(named[k]) == most]
    if "Theorem_20_1" in fullest or not set(pair) <= set(named["Theorem_20_1"]):
        raise ValueError("R4: the key says Theorem_20_1 names AttacksLWE, SolvesByCalls and more, and that "
                         f"another statement names the most; the arrows now give {fullest} with {most}")
    unused = sorted(k for k in ctx.notions if not any(a == k for a, _ in EXPECTED))

    def names(ks):
        return ", ".join(f"`{k}`" for k in ks[:-1]) + (" and " if len(ks) > 1 else "") + f"`{ks[-1]}`"

    return "Read: the arrows into the statements", [
        f"**{paper.num(len(same)).capitalize()} statements name the same two notions**, {names(pair)}, and no "
        f"other of the file: {names(same)}. `Theorem_20_1` names these two and "
        f"{paper.num(len(named['Theorem_20_1']) - 2)} more. {names(fullest)} "
        f"name{'s' if len(fullest) == 1 else ''} {paper.num(most)}, the most of any statement.",
        f"**{paper.num(len(none)).capitalize()} statements name no declaration of the file**: {names(none)}. Their "
        "text is written in the names of other files alone, which the foot of each card counts.",
        "**The notions the statements name most:** " + ", ".join(f"`{a}` in {n}" for a, n in top) + " statements."
        + (f" {paper.num(len(unused)).capitalize()} notion{'s are' if len(unused) > 1 else ' is'} named by no "
           f"declaration of the file: {names(unused)}." if unused else ""),
        "The pill of a statement is the heading of the file it stands under. The statements are placed by what "
        "they name: the results on distinguishers first, then those on attacks on LWE by coherent calls, then "
        "Section 21. The placing and this reading are the diagram's own.",
    ]


def build():
    """The records above, handed to the code the paper posters share, which compares each with the file."""
    return paper.build(types.SimpleNamespace(
        ID=ID, W=W, G=G, S=S, VG=VG, PAPER=PAPER, FILE=FILE, NS=NS, SECTIONS=SECTIONS, STATED=STATED, AMONG=AMONG,
        PLACE=PLACE, EXPECTED=EXPECTED, RECORDED=RECORDED, INDEXED=INDEXED, OUTSIDE=OUTSIDE,
        N_UNNAMED=N_UNNAMED, UNNAMED=UNNAMED,
        N_DEPARTURES=N_DEPARTURES, reading=reading, key=key))
