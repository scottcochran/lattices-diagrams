"""R3 — Paper 4, statement by statement: the eight propositions of PaperDefs/P04.lean that state the paper's main
results, and the 22 notions of the same file they are written in.

Every card is a declaration of the file, read at build time (lat.py): its text whole, its docstring whole. An
arrow from A to B says that the text of B names A, as lat.Proof.resolve reads a name. The build fails if the
file's declarations are not the keys of PLACE, if its headings are not SECTIONS, if the names read are not
EXPECTED, if the propositions under the last two headings are not STATED or are not the propositions of the
paper's main theorems in the Challenge file, or if docs/INDEX.md lists the file's declarations under other
printed numbers than INDEXED. The drawing is paper.py's, which R4 shares."""
import re
import types

import paper

ID, SLUG = "R3", "paper4"

W = 3400
G = 64
S = 13.5
VG = 132                  # between two rows of the graph: the lane the arrows turn in

PAPER = 4
FILE = "PaperDefs/P04"
NS = "QL.P04."            # the namespace of every declaration of the file; the cards and the records leave it out

# The headings of the file after its title, (level, title, accent) in the file's order. The accents are the
# diagram's own; a card takes the accent of the last heading above its declaration.
SECTIONS = [
    (2, "Programs that solve a lattice problem with a test for decision LWE as their oracle", "teal"),
    (3, "Reductions with a large modulus", "blue"),
    (3, "Polynomial-time algorithms for GapSVP", "green"),
    (3, "Polynomial moduli", "violet"),
    (2, "Regev's encryption scheme (Definition 8.1)", "pink"),
    (2, "Main theorems", "brown"),
    (2, "Further theorems", "amber"),
]
# The propositions under the last two headings, in the file's order: the eight statements.
STATED = {
    "Main theorems": ["Theorem_1_2", "Theorem_1_3", "Corollary_1_4a", "Corollary_1_4b", "Corollary_8_3",
                      "Abstract_polynomialModuli"],
    "Further theorems": ["Statement_secondReduction", "Corollary_8_4"],
}
# Where each declaration of the file is drawn: (row, first column, columns), in a grid of six columns. The
# diagram's own. Rows 0 to 3 are the notions, rows 4 to 6 the statements, each two columns wide.
PLACE = {
    "Parameters": (0, 0, 1), "Parameters.α": (0, 1, 1), "DecidesWith": (0, 2, 1),
    "PublicKey": (0, 3, 1), "Ciphertext": (0, 4, 1), "sampleCount": (0, 5, 1),
    "Parameters.Bounded": (1, 0, 1), "Parameters.Distinguishes": (1, 1, 1), "Parameters.input": (1, 2, 1),
    "keyPair": (1, 3, 1), "encryption": (1, 4, 1), "decryption": (1, 5, 1),
    "PolynomialOnBases": (2, 0, 1), "Parameters.Decides": (2, 1, 1), "SolvesGapSVP": (2, 2, 1),
    "cpaAdvantage": (2, 3, 1), "decryptionError": (2, 4, 1), "noiseRate": (2, 5, 1),
    "Parameters.factor": (3, 0, 1), "largestExponent": (3, 1, 1), "HardInDimension": (3, 2, 2),
    "EncryptionFromGapSVP": (3, 4, 2),
    "Theorem_1_2": (4, 0, 2), "Theorem_1_3": (4, 2, 2), "Corollary_1_4a": (4, 4, 2),
    "Statement_secondReduction": (5, 0, 2), "Corollary_8_4": (5, 2, 2), "Corollary_1_4b": (5, 4, 2),
    "Corollary_8_3": (6, 0, 2), "Abstract_polynomialModuli": (6, 2, 2),
}
# The arrows, (named, namer): the text of the second names the first. 29 between two notions, 23 from a notion
# to a statement; no statement names another.
EXPECTED = [
    ("Ciphertext", "EncryptionFromGapSVP"), ("Ciphertext", "cpaAdvantage"), ("Ciphertext", "decryption"),
    ("Ciphertext", "encryption"),
    ("DecidesWith", "Parameters.Decides"), ("DecidesWith", "SolvesGapSVP"),
    ("EncryptionFromGapSVP", "Corollary_1_4a"), ("EncryptionFromGapSVP", "Corollary_1_4b"),
    ("HardInDimension", "Abstract_polynomialModuli"), ("HardInDimension", "Corollary_8_3"),
    ("Parameters", "Corollary_8_4"), ("Parameters", "Statement_secondReduction"), ("Parameters", "Theorem_1_2"),
    ("Parameters", "Theorem_1_3"),
    ("Parameters.Bounded", "Corollary_8_4"), ("Parameters.Bounded", "Statement_secondReduction"),
    ("Parameters.Bounded", "Theorem_1_2"), ("Parameters.Bounded", "Theorem_1_3"),
    ("Parameters.Decides", "Corollary_8_4"), ("Parameters.Decides", "Statement_secondReduction"),
    ("Parameters.Decides", "Theorem_1_2"), ("Parameters.Decides", "Theorem_1_3"),
    ("Parameters.Distinguishes", "Parameters.Decides"),
    ("Parameters.factor", "Corollary_8_4"), ("Parameters.factor", "Statement_secondReduction"),
    ("Parameters.factor", "Theorem_1_2"), ("Parameters.factor", "Theorem_1_3"),
    ("Parameters.input", "Parameters.Decides"),
    ("Parameters.α", "Parameters.Bounded"), ("Parameters.α", "Parameters.Distinguishes"),
    ("Parameters.α", "Parameters.factor"),
    ("PolynomialOnBases", "EncryptionFromGapSVP"), ("PolynomialOnBases", "HardInDimension"),
    ("PublicKey", "EncryptionFromGapSVP"), ("PublicKey", "cpaAdvantage"), ("PublicKey", "encryption"),
    ("PublicKey", "keyPair"),
    ("SolvesGapSVP", "EncryptionFromGapSVP"), ("SolvesGapSVP", "HardInDimension"),
    ("cpaAdvantage", "EncryptionFromGapSVP"),
    ("decryption", "decryptionError"),
    ("decryptionError", "EncryptionFromGapSVP"),
    ("encryption", "cpaAdvantage"), ("encryption", "decryptionError"),
    ("keyPair", "cpaAdvantage"), ("keyPair", "decryptionError"),
    ("largestExponent", "Abstract_polynomialModuli"), ("largestExponent", "Corollary_1_4b"),
    ("largestExponent", "Corollary_8_3"),
    ("noiseRate", "EncryptionFromGapSVP"),
    ("sampleCount", "EncryptionFromGapSVP"), ("sampleCount", "noiseRate"),
]
# The printed numbers under which docs/INDEX.md lists a declaration of the file, by declaration. The document
# calls its lists a selection: 14 of the file's 30 declarations are in one, 16 in none.
INDEXED = {
    "Abstract_polynomialModuli": ["Corollary 8.3"],
    "Corollary_1_4a": ["Corollary 1.4"],
    "Corollary_1_4b": ["Corollary 1.4"],
    "Corollary_8_3": ["Corollary 1.4", "Corollary 8.3"],
    "Corollary_8_4": ["Theorem 1.3", "Corollary 8.4"],
    "EncryptionFromGapSVP": ["Table 1.1"],
    "Parameters": ["Theorem 1.2"],
    "SolvesGapSVP": ["Definition 1.1"],
    "Statement_secondReduction": ["Theorem 1.2"],
    "Theorem_1_2": ["Theorem 1.2"],
    "Theorem_1_3": ["Theorem 1.3"],
    "cpaAdvantage": ["Definition 8.1"],
    "encryption": ["Definition 8.1"],
    "keyPair": ["Definition 8.1"],
}
# The files of other libraries' folders whose declarations the file's text names, with the number of names.
OUTSIDE = {"PaperDefs/Common/Encodings": 3, "PaperDefs/Common/Lattices": 5, "PaperDefs/Common/Probability": 7,
           "PaperDefs/Common/Programs": 6}
# Lines of the file that open an `instance` without a name: declarations this diagram does not draw.
N_UNNAMED = 1
# The bullets of docs/departures.md under "Paper 4".
N_DEPARTURES = 3
UNNAMED = (f"{N_UNNAMED} declaration of the file is not drawn: an `instance` without a name, in the namespace "
           "`Parameters`.")
# The references Lean records among the cards that are not arrows: the text of the second does not write the name
# of the first (src/lean-refs.json, read from a build). Six take `x : Parameters` from a `variable` line; in
# `decryptionError` binds `keys` without a type and hands what `encryption` gives to `decryption`.
RECORDED = [
    ("Ciphertext", "decryptionError"), ("Parameters", "Parameters.Bounded"), ("Parameters", "Parameters.Decides"),
    ("Parameters", "Parameters.Distinguishes"), ("Parameters", "Parameters.factor"),
    ("Parameters", "Parameters.input"), ("Parameters", "Parameters.α"), ("PublicKey", "decryptionError"),
]


def reading(ctx):
    """The end of band 2's header: how a name of this file is read, and what is not an arrow."""
    n_var = sum(1 for k, d in ctx.decls.items() if re.search(r"\bx\s*:\s*Parameters\b", d.variables)
                and ("Parameters", k) not in EXPECTED)
    return ("A name is read as the text writes it: under the namespaces around the declaration and those "
            "it opens, and `x.Bounded` as `Parameters.Bounded` where the text binds `x : Parameters`. That is a "
            "reading of the text, not Lean's resolution of the name; each arrow was also read against the file "
            "by eye when it was recorded. The names of Mathlib and of Lean are not read, and the fields of the "
            f"structure `Parameters` (`x.n`, `x.k`) are not cards. {n_var} declarations of the namespace "
            "`Parameters` take `x : Parameters` from a `variable` line above them, which is not in their text: "
            "no arrow runs from `Parameters` to them.")


def key(ctx):
    """The card beside the last statements: the groups the statements fall into, read off the arrows."""
    return "Read: the last three rows", [
        "**Left and middle, rows 5 and 6:** the four statements on a reduction with a large modulus. Each names "
        "the same four notions, `Parameters`, `Parameters.Bounded`, `Parameters.Decides` and `Parameters.factor`, "
        "and differs in the two properties the algorithm decides between and in the time it is given.",
        "**Right, rows 5 and 6:** the two parts of Corollary 1.4, each `EncryptionFromGapSVP` at one choice of "
        "`k` and of the factor.",
        "**Row 7:** Corollary 8.3 and the statement of the abstract, each `HardInDimension` at one dimension and "
        "one factor.",
        "The pill of a statement is the heading of the file it stands under. The grouping is the diagram's own, "
        "read off the arrows.",
    ]


def build():
    """The records above, handed to the code the paper posters share, which compares each with the file."""
    return paper.build(types.SimpleNamespace(
        ID=ID, W=W, G=G, S=S, VG=VG, PAPER=PAPER, FILE=FILE, NS=NS, SECTIONS=SECTIONS, STATED=STATED,
        PLACE=PLACE, EXPECTED=EXPECTED, RECORDED=RECORDED, INDEXED=INDEXED, OUTSIDE=OUTSIDE,
        N_UNNAMED=N_UNNAMED, UNNAMED=UNNAMED,
        N_DEPARTURES=N_DEPARTURES, reading=reading, key=key))
