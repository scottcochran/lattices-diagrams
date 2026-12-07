"""R5 — Paper 2, statement by statement: the 23 propositions of PaperDefs/P02.lean that state the paper's main
results, the one main statement that PaperDefs/Common/Circuits.lean declares, and the 33 notions of the file
they are written in.

Every card but one is a declaration of the file, read at build time (lat.py): its text whole, its docstring
whole. An arrow from A to B says that the text of B names A, as lat.Proof.resolve reads a name. The records are
checked as R3's are; the drawing is paper.py's, which R3 and R4 share."""
import types

import paper

ID, SLUG = "R5", "paper2"

W = 3400
G = 128                   # a gutter between two statements carries up to 23 arrows
S = 13.5
VG = 132                  # between two rows of the graph: the lane the arrows turn in

PAPER = 2
FILE = "PaperDefs/P02"
NS = "QL.P02."            # the namespace of every declaration of the file but one; the cards leave it out

# The headings of the file after its title, (level, title, accent) in the file's order. The accents are the
# diagram's own; a card takes the accent of the last heading above its declaration. "Further theorems" has three
# parts and no declaration of its own; the four have one colour, and grey is kept for the card of ELSEWHERE.
SECTIONS = [
    (2, "The successive minima problem, the subspace avoiding problem and Hermite-SVP, in rank `n`", "blue"),
    (2, "The vectors that Theorems A and C find, and the smoothing filtration (Section 3)", "teal"),
    (2, "The problems that the oracles solve, beyond those of `Common/Lattices`", "violet"),
    (2, "Random integer lattices (Definition 12.2) and perturbed Haar-random lattices (Definition 16.5)", "pink"),
    (3, "Haar-random lattices", "red"),
    (2, "What a classical reduction does with an oracle, and a quantum one with a circuit", "green"),
    (2, "Main theorems", "brown"),
    (2, "Further theorems", "amber"),
    (3, "Part 1: SIS", "amber"),
    (3, "Part 2: random lattices", "amber"),
    (3, "Part 3: LWE", "amber"),
]
# The propositions under the headings of statements, in the file's order: 23 statements.
STATED = {
    "Main theorems": [
        "Theorem_A", "Abstract_SIS", "Theorem_B", "Abstract_random_lattices", "Theorem_C", "Abstract_LWE",
        "Corollary_18_2", "Abstract_GapSVP"],
    "Part 1: SIS": [
        "Statement_minimaFiltrationSolves", "Corollary_9_1ab", "Corollary_9_1c", "Corollary_9_1_parameters",
        "Theorem_10_2", "Theorem_11_1", "Corollary_11_2", "Corollary_11_2_parameters"],
    "Part 2: random lattices": [
        "Proposition_13_5", "Corollary_16_4", "Corollary_16_6", "Theorem_17_2", "Corollary_17_5"],
    "Part 3: LWE": [
        "Theorem_18_1", "Proposition_23_1a"],
}
# The declarations under a heading of statements that are not statements: the hypotheses of Theorem C and of
# Corollary 18.2 on the numbers, the number ε and the statement of Theorem C for one constant; and the statement
# of Corollary 9.1 (c) for one problem.
AMONG = {"Main theorems": ["AdmissibleNumbers", "smoothingError", "TheoremCWith", "GapNumbersAdmissible"],
         "Part 1: SIS": ["SolverYieldsSIS"]}
# The main statement of the paper that this file does not declare, with the file that does: the Challenge file
# states it last under the paper's heading, as the theorem QL.standardGatesExist.
ELSEWHERE = {"QL.StandardGatesExist": "PaperDefs/Common/Circuits"}
# Where each card is drawn: (row, first column, columns), in a grid of six columns. The diagram's own. Rows 0 to
# 5 are the notions, a column for each of six groups, set so that the arrows into the statements are spread over
# the two gutters and the two margins they can run in; rows 6 to 12 are statements two columns wide, and row 13
# has three statements one column wide.
# QL.Euclid.IsSmooth has its whole name: the file declares it under _root_, outside QL.P02.
PLACE = {
    "dilation": (0, 0, 1), "SMP": (0, 1, 1), "AllSublattices": (0, 2, 1), "SolvesWith": (0, 3, 1),
    "xMatrix": (0, 4, 1), "AdmissibleNumbers": (0, 5, 1),
    "tent": (1, 0, 1), "SAP": (1, 1, 1), "QL.Euclid.IsSmooth": (1, 2, 1), "FindMinimaAndClosest": (1, 3, 1),
    "IsModuleLattice": (1, 4, 1), "smoothingError": (1, 5, 1),
    "latticeWeight": (2, 0, 1), "HSVP": (2, 1, 1), "smoothTerm": (2, 2, 1), "SolverYieldsSIS": (2, 3, 1),
    "ModuleSIS": (2, 4, 1), "GapNumbersAdmissible": (2, 5, 1),
    "randomLattice": (3, 0, 1), "latticeProblem": (3, 1, 1), "SmoothingFiltration": (3, 2, 1),
    "SolvesWithCircuit": (3, 3, 1), "ShortInKernel": (3, 4, 1),
    "MapsOnto": (4, 0, 1), "HermiteSVPOrDual": (4, 1, 1), "points": (4, 2, 1), "SolvesGapSVP": (4, 3, 1),
    "Collision": (4, 4, 1), "TheoremCWith": (4, 5, 1),
    "IsPerturbedHaar": (5, 0, 1), "PrimalDualPair": (5, 1, 1), "BasisBetween": (5, 2, 1),
    "gaussianDensity": (5, 3, 1),
    "Theorem_A": (6, 0, 2), "Abstract_SIS": (6, 2, 2), "Statement_minimaFiltrationSolves": (6, 4, 2),
    "Corollary_9_1ab": (7, 0, 2), "Corollary_9_1c": (7, 2, 2), "Theorem_10_2": (7, 4, 2),
    "Theorem_11_1": (8, 0, 2), "Corollary_11_2": (8, 2, 2), "Theorem_B": (8, 4, 2),
    "Abstract_random_lattices": (9, 0, 2), "Proposition_13_5": (9, 2, 2), "Corollary_16_4": (9, 4, 2),
    "Corollary_16_6": (10, 0, 2), "Theorem_17_2": (10, 2, 2), "Corollary_17_5": (10, 4, 2),
    "Theorem_C": (11, 0, 2), "Abstract_LWE": (11, 2, 2), "Theorem_18_1": (11, 4, 2),
    "Proposition_23_1a": (12, 0, 2), "Corollary_18_2": (12, 2, 2), "Abstract_GapSVP": (12, 4, 2),
    "Corollary_9_1_parameters": (13, 0, 1), "Corollary_11_2_parameters": (13, 1, 1),
    "QL.StandardGatesExist": (13, 2, 1),
}
# The arrows, (named, namer): the text of the second names the first. 19 between two notions, 61 from a notion
# to a statement; no statement names another. Each was read against the file by eye on 2026.12.06.
EXPECTED = [
    ("AdmissibleNumbers", "Abstract_LWE"), ("AdmissibleNumbers", "Proposition_23_1a"),
    ("AdmissibleNumbers", "TheoremCWith"), ("AdmissibleNumbers", "Theorem_18_1"), ("AllSublattices", "TheoremCWith"),
    ("AllSublattices", "Theorem_10_2"), ("AllSublattices", "Theorem_A"), ("BasisBetween", "Proposition_23_1a"),
    ("BasisBetween", "Theorem_18_1"), ("Collision", "Corollary_11_2"), ("Collision", "Corollary_11_2_parameters"),
    ("FindMinimaAndClosest", "Corollary_11_2"), ("FindMinimaAndClosest", "Corollary_9_1ab"),
    ("FindMinimaAndClosest", "SolverYieldsSIS"), ("FindMinimaAndClosest", "Theorem_11_1"),
    ("GapNumbersAdmissible", "Corollary_18_2"), ("HSVP", "Abstract_random_lattices"), ("HSVP", "HermiteSVPOrDual"),
    ("HSVP", "PrimalDualPair"), ("HSVP", "Theorem_B"), ("HermiteSVPOrDual", "Corollary_16_6"),
    ("HermiteSVPOrDual", "Theorem_B"), ("IsModuleLattice", "Theorem_10_2"), ("IsPerturbedHaar", "Corollary_16_6"),
    ("MapsOnto", "IsPerturbedHaar"), ("MapsOnto", "Proposition_13_5"), ("ModuleSIS", "Theorem_10_2"),
    ("PrimalDualPair", "Theorem_17_2"), ("QL.Euclid.IsSmooth", "smoothTerm"), ("SAP", "Abstract_SIS"),
    ("SAP", "Corollary_9_1c"), ("SAP", "Statement_minimaFiltrationSolves"), ("SAP", "latticeProblem"),
    ("SMP", "Abstract_SIS"), ("SMP", "Corollary_9_1c"), ("SMP", "Statement_minimaFiltrationSolves"),
    ("SMP", "latticeProblem"), ("ShortInKernel", "Corollary_9_1ab"), ("SmoothingFiltration", "Theorem_17_2"),
    ("SolverYieldsSIS", "Corollary_9_1c"), ("SolvesGapSVP", "Abstract_GapSVP"), ("SolvesGapSVP", "Corollary_18_2"),
    ("SolvesWith", "Abstract_SIS"), ("SolvesWith", "Abstract_random_lattices"), ("SolvesWith", "Corollary_16_4"),
    ("SolvesWith", "Corollary_16_6"), ("SolvesWith", "FindMinimaAndClosest"), ("SolvesWith", "Proposition_23_1a"),
    ("SolvesWith", "Theorem_10_2"), ("SolvesWith", "Theorem_17_2"), ("SolvesWith", "Theorem_A"),
    ("SolvesWith", "Theorem_B"), ("SolvesWithCircuit", "Abstract_GapSVP"), ("SolvesWithCircuit", "Abstract_LWE"),
    ("SolvesWithCircuit", "Corollary_18_2"), ("SolvesWithCircuit", "TheoremCWith"),
    ("SolvesWithCircuit", "Theorem_18_1"), ("TheoremCWith", "Proposition_23_1a"), ("TheoremCWith", "Theorem_18_1"),
    ("TheoremCWith", "Theorem_C"), ("dilation", "Proposition_13_5"), ("dilation", "latticeWeight"),
    ("gaussianDensity", "Proposition_13_5"), ("latticeProblem", "Corollary_17_5"),
    ("latticeWeight", "randomLattice"), ("points", "BasisBetween"), ("points", "Theorem_18_1"),
    ("randomLattice", "Abstract_random_lattices"), ("randomLattice", "Corollary_16_4"),
    ("randomLattice", "Proposition_13_5"), ("randomLattice", "Theorem_17_2"), ("randomLattice", "Theorem_B"),
    ("smoothTerm", "BasisBetween"), ("smoothTerm", "SmoothingFiltration"), ("smoothingError", "Proposition_23_1a"),
    ("smoothingError", "TheoremCWith"), ("smoothingError", "Theorem_18_1"), ("tent", "Proposition_13_5"),
    ("tent", "latticeWeight"), ("xMatrix", "IsModuleLattice"),
]
# The printed numbers under which docs/INDEX.md lists a declaration of the file, by declaration. The document
# calls its lists a selection: 34 of the file's 56 declarations are in one, 22 in none.
INDEXED = {
    "Abstract_GapSVP": ["Corollary 18.2"],
    "Abstract_SIS": ["Definition 1.2", "Theorem A"],
    "Abstract_random_lattices": ["Theorem B"],
    "AdmissibleNumbers": ["Theorem C"],
    "AllSublattices": ["Definition 1.2"],
    "Corollary_11_2": ["Corollary 11.2"],
    "Corollary_11_2_parameters": ["Corollary 11.2"],
    "Corollary_16_4": ["Corollary 16.4"],
    "Corollary_16_6": ["Corollary 16.6"],
    "Corollary_17_5": ["Corollary 17.5"],
    "Corollary_18_2": ["Corollary 18.2"],
    "Corollary_9_1_parameters": ["Corollary 9.1"],
    "Corollary_9_1ab": ["Corollary 9.1"],
    "Corollary_9_1c": ["Corollary 9.1"],
    "GapNumbersAdmissible": ["Corollary 18.2"],
    "HermiteSVPOrDual": ["Definition 12.1"],
    "IsPerturbedHaar": ["Definition 13.3", "Definition 16.5"],
    "ModuleSIS": ["Definition 10.1"],
    "PrimalDualPair": ["Definition 17.1"],
    "Proposition_13_5": ["Proposition 13.5"],
    "Proposition_23_1a": ["Theorem 18.1", "Proposition 23.1"],
    "QL.Euclid.IsSmooth": ["Definition 3.1"],
    "SmoothingFiltration": ["Definition 3.8"],
    "Statement_minimaFiltrationSolves": ["Definition 1.2"],
    "TheoremCWith": ["Theorem C", "Theorem 18.1", "Definition 20.1", "Proposition 23.1"],
    "Theorem_10_2": ["Theorem A", "Theorem 10.2"],
    "Theorem_11_1": ["Theorem 11.1"],
    "Theorem_17_2": ["Definition 3.8", "Theorem 17.2"],
    "Theorem_18_1": ["Theorem 18.1"],
    "Theorem_A": ["Theorem A"],
    "Theorem_B": ["Theorem B"],
    "Theorem_C": ["Table 2", "Theorem C"],
    "randomLattice": ["Definition 12.2"],
    "smoothTerm": ["Definition 3.4"],
}
# The files of other libraries' folders whose declarations the file's text names, with the number of names.
OUTSIDE = {"PaperDefs/Common/Circuits": 10, "PaperDefs/Common/Encodings": 5, "PaperDefs/Common/Lattices": 30,
           "PaperDefs/Common/Probability": 3, "PaperDefs/Common/Programs": 10}
# Lines of the file that open an `instance` without a name: none.
N_UNNAMED = 0
UNNAMED = ""
# The bullets of docs/departures.md under "Paper 2".
N_DEPARTURES = 2


HEADING = "What a classical reduction does with an oracle, and a quantum one with a circuit"
# The references Lean records among the cards that are not arrows (src/lean-refs.json, read from a build): none.
RECORDED = []


def reading(ctx):
    """The end of band 2's header: how a name of this file is read, and what is not an arrow."""
    if ("QL.Euclid.IsSmooth", "smoothTerm") not in EXPECTED or \
            not all(("PaperDefs/Common/Circuits", "QL.Common.AttacksLWE") in ctx.outside[k]
                    for k in ("TheoremCWith", "Abstract_LWE", "Theorem_18_1")):
        raise ValueError("R5: the header of band 2 gives `Euclid.IsSmooth` in `smoothTerm` and `AttacksLWE` in three "
                         "cards as examples, and the names read no longer have them")
    return ("A name is read as the text writes it: under the namespaces around the declaration and those it "
            "opens. That is a reading of the text, not Lean's resolution of the name; each arrow was also read "
            "against the file by eye when it was recorded. The names of Mathlib and of Lean are not read. One card "
            "has its whole name, `QL.Euclid.IsSmooth`: the file declares it under `_root_`, outside its own "
            "namespace, and `smoothTerm` writes it `Euclid.IsSmooth`. `AttacksLWE` in the text of `TheoremCWith`, "
            "`Abstract_LWE` and `Theorem_18_1` is a declaration of `PaperDefs/Common/Circuits.lean`; band 1 counts "
            "it among the names of other files.")


def key(ctx):
    """The card beside the last statements: what the arrows into the statements show, counted."""
    above = {}
    for a, b in EXPECTED:
        above.setdefault(b, set()).add(a)

    def reach(k):
        seen, todo = set(), [k]
        while todo:
            for a in above.get(todo.pop(), ()):
                if a not in seen:
                    seen.add(a)
                    todo.append(a)
        return seen

    def names(ks):
        return ", ".join(f"`{k}`" for k in ks[:-1]) + (" and " if len(ks) > 1 else "") + f"`{ks[-1]}`"

    def n_of(ks, noun="statement"):
        return f"{paper.num(len(ks))} {noun}{'s' if len(ks) != 1 else ''}"

    two = ["SolvesWith", "SolvesWithCircuit"]
    if any(ctx.f.under(ctx.decls[k])[-1] != HEADING for k in two):
        raise ValueError(f"R5: {two} no longer stand under the heading the key quotes")
    r = {k: reach(k) for k in ctx.statements}
    oracle = [k for k in ctx.statements if two[0] in r[k]]
    circuit = [k for k in ctx.statements if two[1] in r[k]]
    both = [k for k in oracle if k in circuit]
    neither = [k for k in ctx.statements if k not in oracle and k not in circuit]
    with_c = [k for k in ctx.statements if ("TheoremCWith", k) in EXPECTED]
    body = " ".join(" ".join(ctx.f.body(ctx.decls["Theorem_C"])).split())
    if body != "def Theorem_C : Prop := ∃ C, TheoremCWith C" or "Theorem_C" not in with_c or not both or not neither:
        raise ValueError("R5: the key says `Theorem_C` is `∃ C, TheoremCWith C`, that some statements reach both "
                         f"notions and some neither; the file now has {body!r}, {both} and {neither}")
    none = [k for k in ctx.statements if k not in above]
    bare = [k for k in none if not ctx.outside[k]]
    return "Read: the arrows into the statements", [
        f"**{n_of(oracle).capitalize()} of the file's {len(ctx.statements)} reach `{two[0]}`** by an arrow or a "
        f"chain of arrows, and {paper.num(len(circuit))} reach `{two[1]}`: the two notions under the file's heading "
        f"“{HEADING}” that the statements name. {n_of(both).capitalize()} reach{'es' if len(both) == 1 else ''} "
        f"both: {names(both)}. {n_of(neither).capitalize()} reach neither: {names(neither)}.",
        f"**`TheoremCWith`, a notion under the heading “Main theorems”, is named by {n_of(with_c)}**: "
        f"{names(with_c)}. The text of `Theorem_C` is `∃ C, TheoremCWith C` and no more.",
        f"**{n_of(none).capitalize()} name{'s' if len(none) == 1 else ''} no declaration of the file**: "
        f"{names(none)}."
        + (f" The text of {names(bare)} names no declaration of the folder that the reader finds: it is written "
           "in numbers and in names of Mathlib." if bare else ""),
        "The pill of a statement is the heading of the file it stands under. The statements are placed by what "
        "they name: those on SIS and an oracle first, then those on random lattices, then those on a circuit and "
        "LWE. The last row has the two statements on parameters and the statement that another file declares, "
        "one column wide. The placing and this reading are the diagram's own.",
    ]


def build():
    """The records above, handed to the code the paper posters share, which compares each with the file."""
    return paper.build(types.SimpleNamespace(
        ID=ID, W=W, G=G, S=S, VG=VG, PAPER=PAPER, FILE=FILE, NS=NS, SECTIONS=SECTIONS, STATED=STATED, AMONG=AMONG,
        ELSEWHERE=ELSEWHERE, PLACE=PLACE, EXPECTED=EXPECTED, RECORDED=RECORDED, INDEXED=INDEXED, OUTSIDE=OUTSIDE,
        N_UNNAMED=N_UNNAMED, UNNAMED=UNNAMED, N_DEPARTURES=N_DEPARTURES, reading=reading, key=key))
