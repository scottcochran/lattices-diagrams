"""F7 — What a build showed: the axioms the 385 compared theorems rest on, Comparator's verdicts, and which of the
folder's declarations the theorems use, are stated with, and do not use.

The other diagrams read the folder as text. This one reads src/lean-refs.json, which tools/lean-refs.py wrote once
from a build of the folder at the pin and from a run of Comparator on that build; no Lean is built to draw it. The
build of the diagrams checks the file against the source (lat.read_refs) and this module records what it expects of
the file: the counts (COUNTS), the kinds (KINDS), the axioms (AXIOMS), the comparison of `Challenge/` with the
proofs (COMPARED), Comparator's verdicts and tools (VERDICTS, TOOLS), the libraries (BY_LIBRARY), the theorems by
configuration, paper and tier (TIERS), the folders of `proof/QL` (BY_FOLDER), the files with the most unused
declarations (TOP), and the reading of names set against Lean's references (READ, NOT_RECORDED)."""
import collections
import statistics

import lat
from cards import band
from lat import code, linked, rich
from lib import Canvas

ID, SLUG = "F7", "build"

W = 3400
S = 13

# Compiled constants of the folder's modules outside `Challenge/`, those the 385 theorems use, and those they are
# stated with; declarations the reader finds outside `Challenge/`, those joined to a constant, and of the joined
# those used, not used, and stated with.
COUNTS = (276336, 159369, 4061, 88905, 88905, 74410, 14495, 2230)
# By kind of constant: all, used, stated with.
KINDS = {"ctor": [4176, 3277, 289], "def": [90893, 43492, 2790], "inductive": [3119, 2568, 181],
         "opaque": [363, 4, 0], "recursor": [3119, 523, 25], "theorem": [174666, 109505, 776]}
# The axioms each of the 385 theorems reaches, the library's declarations included, by the walk of
# tools/lean-refs.lean and by Lean's `#print axioms`; and how many constants the walk from all of them reaches.
AXIOMS = ["Classical.choice", "Quot.sound", "propext"]
N_REACHED = 282987
# `Challenge/`, read in an environment of its own: its constants, those whose value is `sorry`, those the proofs
# declare under the same name, those of them with the same type, and those that are compared theorems.
COMPARED = (385, 385, 385, 385, 385)
# Comparator's run: (configuration, theorems, its last line), and the lines in which it accepts with each kernel.
VERDICTS = [("comparator-machine.json", 63, "Your solution is okay!"),
            ("comparator-paper1.json", 185, "Your solution is okay!"),
            ("comparator-papers2to4.json", 137, "Your solution is okay!")]
KERNELS = ["nanoda kernel accepts the solution", "Lean default kernel accepts the solution"]
# The commits of the tools of that run, as the folder's script printed them, first ten characters.
TOOLS = {"comparator": "d03acab154", "lean4export": "076e8e5770", "nanoda": "0da9f98fea", "landrun": "811cfff51c"}
# By library: files, constants, constants used, declarations joined, declarations used, declarations stated with.
BY_LIBRARY = {
    "ConsistencyDefs": [7, 154, 92, 52, 52, 52],
    "Crypto": [247, 17411, 9968, 4459, 4086, 0],
    "CryptoConsistency": [106, 5943, 3669, 1269, 1247, 0],
    "CryptoDefs": [8, 1027, 541, 134, 134, 128],
    "CryptoMeta": [4, 538, 84, 101, 49, 0],
    "PaperDefs": [18, 1952, 1427, 765, 765, 765],
    "PaperDetails": [170, 3924, 2823, 1455, 1429, 1285],
    "QL": [3188, 222406, 127912, 72499, 60037, 0],
    "QLMeta": [8, 447, 43, 94, 18, 0],
    "QLStatement": [565, 22534, 12810, 8077, 6593, 0],
    "Solution": [3, 0, 0, 0, 0, 0],
}
# The libraries the README says a reader has to trust the definitions of, beside Mathlib.
TRUSTED = ["CryptoDefs", "PaperDefs", "PaperDetails", "ConsistencyDefs"]
# By configuration, paper and tier: theorems; those whose type is one proposition and nothing else; the declarations
# each is stated with, the fewest, the median (the lower of two) and the most; the declarations each reaches, the
# same three; the longest chain of declarations from each, the same three.
TIERS = {
    ("comparator-machine.json", None, "machine"): [63, 0, (1, 130, 161), (5, 2226, 4271), (3, 40, 47)],
    ("comparator-paper1.json", 1, "main"): [81, 81, (3, 125, 196), (8, 17722, 28598), (4, 94, 100)],
    ("comparator-paper1.json", 1, "further"): [104, 104, (1, 127, 351), (16, 6024, 29296), (8, 70, 100)],
    ("comparator-papers2to4.json", 2, "main"): [24, 24, (1, 166, 232), (146, 10582, 20301), (19, 78, 99)],
    ("comparator-papers2to4.json", 2, "further"): [35, 35, (18, 173, 284), (627, 10580, 20388), (29, 77, 99)],
    ("comparator-papers2to4.json", 3, "main"): [19, 19, (5, 204, 223), (873, 22116, 27766), (34, 82, 117)],
    ("comparator-papers2to4.json", 3, "further"): [35, 35, (6, 184, 244), (124, 18209, 27763), (18, 82, 117)],
    ("comparator-papers2to4.json", 4, "main"): [8, 8, (171, 175, 186), (11967, 12352, 13982), (95, 95, 99)],
    ("comparator-papers2to4.json", 4, "further"): [16, 16, (1, 337, 388), (172, 12000, 13041), (21, 95, 98)],
}
# The folders of `proof/QL`: files, declarations joined, declarations the theorems use.
BY_FOLDER = {
    "Algebra": [33, 273, 250], "Algo": [87, 2232, 1790], "Analysis": [69, 834, 606], "Circuit": [15, 116, 115],
    "Cited": [137, 4770, 3273], "Close": [62, 1180, 1013], "Comb": [29, 248, 231], "Complexity": [1, 7, 6],
    "Consistency": [73, 920, 0], "Crypto": [5, 32, 24], "Data": [86, 1853, 1817], "Extract": [11, 189, 23],
    "Gauss": [68, 813, 779], "Given": [21, 467, 277], "Host": [65, 1685, 1525], "Ket": [25, 328, 302],
    "Lattice": [172, 2194, 1976], "LinAlg": [129, 1558, 1524], "Machine": [83, 1196, 1146],
    "Minimal": [16, 202, 197], "Named": [108, 1018, 146], "Num": [56, 784, 643], "NumberField": [33, 412, 380],
    "P01": [590, 18282, 14372], "P02": [164, 6060, 5236], "P03": [140, 5223, 4601], "P04": [57, 2432, 2296],
    "Papers": [84, 1436, 1378], "Poly": [52, 860, 538], "Prob": [103, 1133, 988], "Quantum": [340, 9725, 9009],
    "Run": [103, 1476, 1362], "Tactic": [14, 127, 62], "Text": [127, 1980, 1724], "Tree": [25, 444, 425],
    "Witness": [4, 10, 3],
}
# The files with the most declarations not used, most first, then by path: (file, not used, declarations joined).
TOP = [
    ("proof/QL/P01/StabCalls", 99, 99), ("proof/QL/Named/P02", 78, 78), ("proof/QL/P01/Written/Slots", 75, 75),
    ("proof/QL/P01/Zero/Given", 72, 72), ("proof/QL/P01/MaxSlope/Stronger", 70, 70),
    ("proof/QL/Consistency/Turing/Oracle", 69, 69), ("proof/QL/P01/Rank2/Cycle", 69, 69),
    ("proof/QL/Cited/Reg09/States/Step", 66, 66), ("proof/QL/P01/Eight/Isometry/ModuleLIP", 66, 66),
    ("proof/QL/P01/Claims/Lattices/Examples", 65, 65), ("proof/QL/Poly/Tactic/Stages", 62, 63),
    ("proof/QL/P01/Claims/Numbers/Ranks", 61, 61),
]
# Files: all the file counts; those with every joined declaration used; those with declarations and none used;
# those the walk reaches no constant of.
FILES = (4324, 2513, 622, 645)
# The reading of names set against the build, for the declarations of the graph's libraries. By library of the
# declaration whose text is read: declarations; pairs (A, B) where the text of B names A, by lat.Proof.named_in;
# pairs where the compiled B refers to A; pairs that are both.
READ = {
    "ConsistencyDefs": [52, 135, 221, 135],
    "CryptoDefs": [134, 303, 570, 293],
    "PaperDefs": [765, 2426, 4119, 2414],
    "PaperDetails": [1455, 5095, 8914, 5054],
}
# The pairs read from the text that Lean does not record, (named, namer, why). The why was read in the file by eye,
# once, 2026.12.07, except "mutual", which the build computes: "mutual", both are written in one `mutual` block,
# and Lean compiles each without a reference to the other; "unfolded", the text names the declaration where Lean
# keeps only what it unfolds to; and four kinds of misreading, where the reader took another name for a
# declaration of the same last name: "field" (a field of the structure), "bound" (an argument or a `variable`),
# "dot" (a field or function after a dot), "constructor" (a constructor of the inductive type).
NOT_RECORDED = [
    ("Crypto.Prog.bindingClassical", "Crypto.Prog.classical", "mutual"),
    ("Crypto.Prog.bindingLength", "Crypto.Prog.length", "mutual"),
    ("Crypto.Prog.classical", "Crypto.Prog.bindingClassical", "mutual"),
    ("Crypto.Prog.length", "Crypto.Prog.bindingLength", "mutual"),
    ("Crypto.Prog.length", "QL.Common.Template.Step.Formed", "dot"),
    ("Crypto.Prog.length", "QL.P01.Theorem_Ba", "dot"),
    ("Crypto.Prog.length", "QL.P01.Theorem_Ba_detailed", "dot"),
    ("Crypto.Prog.length", "QL.P02.DilateReduce.Reaches", "dot"),
    ("Crypto.Prog.length", "QL.P02.DilateReduce.Returns", "dot"),
    ("Crypto.blocks", "QL.Common.Template", "field"),
    ("Crypto.nextPow2", "Crypto.LenExpr", "constructor"),
    ("Crypto.qubits", "Crypto.Prog.Control.push", "bound"),
    ("Crypto.qubits", "Crypto.Prog.StackFrame", "field"),
    ("Crypto.qubits", "Crypto.Prog.Uses", "field"),
    ("Crypto.qubits", "Crypto.Prog.ret", "dot"),
    ("Crypto.qubits", "Crypto.Resources", "field"),
    ("Crypto.qubits", "QL.Common.Template", "field"),
    ("Crypto.qubits", "QL.LasVegasOn", "field"),
    ("Crypto.qubits", "QL.P01.ApproximatesOnIdeals", "bound"),
    ("Crypto.uniform", "QL.P01.DrawnInFamily", "field"),
    ("Crypto.uniform", "QL.P01.ModuleLWE.Numbers.Sampled", "field"),
    ("Crypto.uniform", "QL.P01.ModuleLWE.Numbers.SampledForRounding", "field"),
    ("Crypto.words", "QL.P01.IsSummandList", "bound"),
    ("Crypto.words", "QL.P01.entry", "bound"),
    ("Crypto.words", "QL.P01.listString", "bound"),
    ("QL.Cryptography.Process.bind", "QL.Cryptography.Process.call", "dot"),
    ("QL.Cryptography.Process.bind", "QL.Cryptography.Process.law", "dot"),
    ("QL.Cryptography.Process.bind", "QL.Cryptography.Process.run", "dot"),
    ("QL.Cryptography.Process.bind", "QL.Cryptography.guessAdvantage", "dot"),
    ("QL.Given.pow", "QL.Given.Valid", "field"),
    ("QL.ModuleLattices.steps", "QL.P01.ApproximatesOnIdeals", "bound"),
    ("QL.Negacyclic.map", "QL.P01.Theorem_21_2a", "dot"),
    ("QL.Negacyclic.map", "QL.P01.Theorem_D_NTRU", "dot"),
    ("QL.Negacyclic.map", "QL.P01.Theorem_D_NTRU_detailed", "dot"),
    ("QL.Negacyclic.map", "QL.P01.afterAnswer", "dot"),
    ("QL.Negacyclic.map", "QL.P01.rankTwoBase", "dot"),
    ("QL.Negacyclic.map", "QL.P01.squarePiece", "dot"),
    ("QL.P01.ModuleLWE.sample", "QL.P01.DrawnInFamily", "field"),
    ("QL.P01.form", "QL.P01.Approximates", "field"),
    ("QL.P01.form", "QL.P01.Approximation", "field"),
    ("QL.P01.form", "QL.P01.ChainInput.Valid", "field"),
    ("QL.P01.form", "QL.P01.LevelTwoInput", "field"),
    ("QL.P01.form", "QL.P01.SamplingInstance", "field"),
    ("QL.P01.image", "QL.P01.LevelTwoInput", "field"),
    ("QL.P04.Fam.At", "QL.P04.Par.Kept", "unfolded"),
    ("QL.P04.Par.F", "QL.P04.Par.Adm", "bound"),
    ("QL.P04.Par.F", "QL.P04.Par.Approximates", "dot"),
    ("QL.P04.Par.F", "QL.P04.Par.realModel", "dot"),
    ("QL.P04.Par.F", "QL.P04.Par.repetition", "bound"),
    ("QL.ProgramTable.Describes", "QL.ProgramTable.DescribesBinding", "mutual"),
    ("QL.ProgramTable.Describes", "QL.ProgramTable.DescribesInstruction", "mutual"),
    ("QL.ProgramTable.DescribesBinding", "QL.ProgramTable.DescribesInstruction", "mutual"),
    ("QL.ProgramTable.DescribesInstruction", "QL.ProgramTable.Describes", "mutual"),
    ("QL.Promise.Answer", "QL.ModuleLattices.certSig", "dot"),
    ("QL.Promise.Answer", "QL.ModuleLattices.filtrationProblem", "dot"),
    ("QL.Promise.Answer", "QL.P01.Corollary_9_11", "dot"),
    ("QL.Promise.Answer", "QL.Recorded", "dot"),
    ("QL.Sieve.Node", "QL.Sieve.Tree.fintype", "unfolded"),
    ("QL.Withholds", "QL.WithholdsBound", "mutual"),
    ("QL.WithholdsBound", "QL.Withholds", "mutual"),
    ("QL.renameBound", "QL.renameCalls", "mutual"),
    ("QL.renameCalls", "QL.renameBound", "mutual"),
    ("QL.runs", "QL.Common.PolyOracleProgram.RunsTemplates", "field"),
]
WHY = {"mutual": "one `mutual` block", "unfolded": "Lean unfolds it", "field": "misread: a field",
       "bound": "misread: a bound name", "dot": "misread: after a dot", "constructor": "misread: a constructor"}
KIND = {"axiom": "axiom", "ctor": "constructor", "def": "definition", "inductive": "inductive type",
        "opaque": "opaque", "quot": "quotient", "recursor": "recursor", "theorem": "theorem"}
TIER = {"machine": "the machine", "main": "main theorems", "further": "further statements"}


def three(xs):
    return (min(xs), statistics.median_low(xs), max(xs))


def span(v):
    return f"{v[0]:,} · {v[1]:,} · {v[2]:,}"


def pct(part, whole):
    return f"{100 * part / whole:.1f}%" if part else ""


def build():
    p = lat.load()
    t = lat.read_refs()
    k, d, by_file = t["constants"], t["declarations"], t["by_file"]
    counts = (k["all"], k["used"], k["stated_with"], d["read"], d["joined"], d["used"], d["unused"],
              d["stated_with"])
    if counts != COUNTS or d["unjoined"] or d["joined_as_written"]:
        raise ValueError(f"F7: src/lean-refs.json counts {counts}, with {d['unjoined']} not joined and "
                         f"{d['joined_as_written']} joined by the name as written; the diagram says COUNTS {COUNTS} "
                         "and none of either")
    if k["kinds"] != KINDS:
        raise ValueError(f"F7: the constants by kind are {k['kinds']}; the diagram says KINDS")
    for th in t["theorems"]:
        if th["axioms"] != AXIOMS or sorted(th["print_axioms"]) != AXIOMS:
            raise ValueError(f"F7: {th['theorem']} reaches the axioms {th['axioms']}, and `#print axioms` gives "
                             f"{th['print_axioms']}; the diagram says {AXIOMS}")
    if t["axioms"] != {"reached": N_REACHED, "axioms": AXIOMS}:
        raise ValueError(f"F7: the walk from all the theorems gives {t['axioms']}; the diagram says {N_REACHED} and "
                         f"{AXIOMS}")
    if "sorryAx" in AXIOMS:
        raise ValueError("F7: AXIOMS holds sorryAx: the card “Reading the counts” says no theorem rests on a `sorry`")
    permitted = {c["file"]: sorted(c["axioms"]) for c in p.configs}
    if any(v != AXIOMS for v in permitted.values()):
        raise ValueError(f"F7: the configurations permit {permitted}; the card says each permits the three axioms")
    ch = t["challenge"]
    compared = (ch["constants"], ch["sorry"], ch["there"], ch["same_type"], ch["theorems"])
    if compared != COMPARED or ch["differing"] or ch["kinds"] != {"theorem": COMPARED[0]}:
        raise ValueError(f"F7: of `Challenge/` src/lean-refs.json counts {compared}, of the kinds {ch['kinds']}, "
                         f"with {ch['differing'][:4]} differing; the diagram says COMPARED {COMPARED}, theorems "
                         "only, none differing")
    cmp = t["comparator"]
    verdicts = [(c["configuration"], c["theorems"], c["verdict"]) for c in cmp["configurations"]]
    if not cmp["run"] or verdicts != VERDICTS or any(c["kernels"] != KERNELS or not c["nanoda"]
                                                    for c in cmp["configurations"]):
        raise ValueError(f"F7: src/lean-refs.json gives Comparator's verdicts as {verdicts}; the diagram says "
                         f"VERDICTS {VERDICTS}, each with the lines {KERNELS}")
    tools = {x: cmp["tools"][x][:10] for x in TOOLS}
    if tools != TOOLS:
        raise ValueError(f"F7: Comparator's run names the tools {tools}; the diagram says TOOLS {TOOLS}")
    lib_files = collections.Counter(p.files[q].library for q in by_file)
    by_library = {lib: [lib_files[lib]] + v[:4] + [v[4]] for lib, v in sorted(t["by_library"].items())}
    if by_library != BY_LIBRARY:
        raise ValueError("F7: the libraries and BY_LIBRARY differ for "
                         f"{sorted(x for x in set(by_library) | set(BY_LIBRARY) if by_library.get(x) != BY_LIBRARY.get(x))}"
                         f": {by_library}")
    stated_in = sorted(lib for lib, v in by_library.items() if v[5])
    if stated_in != sorted(TRUSTED):
        raise ValueError(f"F7: the theorems are stated with declarations of {stated_in}; the diagram says TRUSTED")
    trust = next((s for s in p.readme.split("\n") if s.startswith("**What a reader has to trust:**")), None)
    if trust is None or any(f"`{lib}/`" not in trust.split(";")[0] for lib in TRUSTED):
        raise ValueError(f"F7: {lat.FOLDER}/README.md no longer says “What a reader has to trust” with {TRUSTED}")
    row4 = p.formalized[3]
    if "`proof/QL/`" not in row4["where"] or row4["by"] != "`lake build`":
        raise ValueError("F7: the fourth row of README.md's table “What is formalized” no longer gives `proof/QL/` "
                         f"to `lake build`: {row4}")
    rows = {x["theorem"]: x for x in t["theorems"]}
    groups = collections.defaultdict(list)
    for n, s in p.statements.items():
        groups[s["config"], s["paper"], s["tier"]].append(n)
    tiers = {}
    for key, ns in groups.items():
        n_is = sum(1 for n in ns if rows[n]["is"] is not None)
        wrong = [n for n in ns if rows[n]["is"] != (p.statements[n]["prop"].name if p.statements[n]["prop"] else None)]
        if wrong:
            raise ValueError(f"F7: the type of {wrong[:4]} is not the proposition the reader pairs it with, and "
                             "nothing else")
        tiers[key] = [len(ns), n_is, three([rows[n]["stated_with"][1] for n in ns]),
                      three([rows[n]["reaches"][1] for n in ns]), three([rows[n]["chain"] for n in ns])]
    if tiers != TIERS:
        raise ValueError(f"F7: by configuration, paper and tier the theorems give {tiers}; the diagram says TIERS")
    tally = collections.defaultdict(lambda: [0, 0, 0])
    for q, v in by_file.items():
        if q.startswith("proof/QL/") and q.count("/") > 2:
            b = tally[q.split("/")[2]]
            b[0], b[1], b[2] = b[0] + 1, b[1] + v[2], b[2] + v[3]
    by_folder = {f: tally[f] for f in sorted(tally)}
    if by_folder != BY_FOLDER:
        raise ValueError("F7: the folders of proof/QL and BY_FOLDER differ for "
                         f"{sorted(f for f in set(by_folder) | set(BY_FOLDER) if by_folder.get(f) != BY_FOLDER.get(f))}")
    most = sorted(((q, v[2] - v[3], v[2]) for q, v in by_file.items()), key=lambda x: (-x[1], x[0]))[:len(TOP)]
    if most != TOP:
        raise ValueError(f"F7: the files with the most declarations not used are {most}, the diagram says TOP")
    files = (len(by_file), sum(1 for v in by_file.values() if v[2] == v[3]),
             sum(1 for v in by_file.values() if v[2] and not v[3]), sum(1 for v in by_file.values() if not v[1]))
    if files != FILES:
        raise ValueError(f"F7: the files count {files}; the diagram says FILES {FILES}")
    # the reading of names, set against the references of the graph
    graph = t["graph"]
    decl_lib = {x.name: f.library for q, f in p.files.items() for x in f.decls if x.name in graph
                and any(q == g or q.startswith(g + "/") for g in t["graph_files"])}
    if set(decl_lib) != set(graph):
        raise ValueError("F7: the graph of src/lean-refs.json names declarations the reader does not find in "
                         f"{t['graph_files']}")
    text = set()
    for q, f in p.files.items():
        if any(q == g or q.startswith(g + "/") for g in t["graph_files"]):
            for x in f.decls:
                text.update((n, x.name) for n in p.named_in(x) if n in graph and n != x.name)
    lean = {(a, b) for b, xs in graph.items() for a in xs}
    read = {}
    for lib in sorted(set(decl_lib.values())):
        tx = {e for e in text if decl_lib[e[1]] == lib}
        ln = {e for e in lean if decl_lib[e[1]] == lib}
        read[lib] = [sum(1 for v in decl_lib.values() if v == lib), len(tx), len(ln), len(tx & ln)]
    if read != READ or sorted(text - lean) != [(a, b) for a, b, _ in NOT_RECORDED]:
        raise ValueError(f"F7: the names read from the text and the references of the graph give {read}, with "
                         f"{sorted(text - lean)} read and not recorded; the diagram says READ and NOT_RECORDED")
    if any(k not in WHY for _, _, k in NOT_RECORDED):
        raise ValueError("F7: NOT_RECORDED gives a reason that WHY does not word")

    def block(name):
        """The line of the `mutual` that is open where the declaration stands, or None."""
        d = next(x for q, f in p.files.items() if p.files[q].library != "Challenge" for x in f.decls
                 if x.name == name)
        for i in range(d.line - 2, -1, -1):
            ln = p.files[d.file].code[i].strip()
            if ln in ("mutual", "end"):
                return (d.file, i) if ln == "mutual" else None
        return None
    together = sorted((a, b) for a, b in text - lean if block(a) and block(a) == block(b))
    if together != [(a, b) for a, b, k in NOT_RECORDED if k == "mutual"]:
        raise ValueError(f"F7: the pairs not recorded whose two declarations stand in one `mutual` block are "
                         f"{together}; NOT_RECORDED marks others")
    n_why = collections.Counter(k for _, _, k in NOT_RECORDED)
    n_mis = sum(v for k, v in n_why.items() if WHY[k].startswith("misread"))
    used_share = 100 * d["used"] / d["joined"]
    n_th = len(t["theorems"])
    reaches = [x["reaches"][1] for x in t["theorems"]]
    circled = sum(len(x) for x in t["circles"])
    odd = sorted(n for x in t["circles"] for n in x for q in p.by_name[n]
                 if p.files[q.file].library != "Challenge" and q.kind not in ("inductive", "structure"))
    if odd:
        raise ValueError(f"F7: {odd} stand in a circle and are not inductive types or structures; the card says "
                         "that every one is")

    c = Canvas(ID, f"What a build showed: three axioms under the {n_th} compared theorems, Comparator's three "
               f"verdicts, and the {d['used']:,} of {d['joined']:,} declarations the theorems use",
               "The other diagrams read the folder's source as text. This one draws what **a build of the folder** "
               f"showed, at this commit, with the Lean and the Mathlib it pins: Lean compiled every file, each of "
               f"the {n_th} theorems the comparator configurations name rests on the axioms "
               + ", ".join(f"`{a}`" for a in AXIOMS) + " and no other, each theorem of `Challenge/` has the type of "
               "the proved theorem of its name, and Comparator, run once on that build with the folder's own "
               f"script, accepted all {len(VERDICTS)} configurations. A walk from the {n_th} theorems through what "
               f"each compiled declaration refers to reaches {d['used']:,} of the {d['joined']:,} declarations of "
               f"the source and leaves {d['unused']:,}; a walk from their statements alone reaches "
               f"{d['stated_with']:,}, all in the four libraries the README says a reader has to trust. **No Lean "
               "is built to draw the diagram**: the build and the run were read once into `lean-refs.json`, which "
               "is checked against the source each time. **Not used is not unproved**: every declaration counted "
               "here compiled with the rest. The diagram does not read the papers and does not say that a "
               "statement matches its paper.",
               W, f"`lean-refs.json` of this repository, written by `tools/lean-refs.py` from a build of "
               f"`{lat.REPO}` at {p.commit}, the folder `{lat.FOLDER}/`, with Lean {p.lean} and Mathlib at "
               f"`{p.mathlib[:10]}`, and from the logs of a run of Comparator on that build; the source of the "
               "folder for its files, declarations, libraries and comparator configurations; `README.md`, quoted. "
               "The joining of source declarations to compiled ones, the walks and the counts are this "
               "repository's own.",
               state=f"State drawn: {lat.REPO} at {p.commit}, folder {lat.FOLDER}/")
    X0, X1 = c.x0, c.x1
    readme = linked(p.doc_url("README.md"), code(lat.FOLDER + "/README.md", 60))

    # ---------------------------------------------------------------------------------- band 1: the build
    y = band(c, X0, c.y, "1 · What the build and Comparator showed",
             f"{readme}, “How to check it”, names two checks: `lake build` with `scripts/PrintAxioms.lean`, and "
             "Comparator, “the fuller check”. Both were run once, by hand, outside the build of these diagrams.")
    aw = [330, 110, 250, 420, 330]
    c.text(X0, y + 15, "The three configurations", 15, "muted", bold=True)
    arows = []
    for cfg, v in zip(p.configs, cmp["configurations"]):
        arows.append({"cells": [linked(p.doc_url(cfg["file"]), code(cfg["file"], 40)), str(len(cfg["names"])),
                                f"`{cfg['challenge']}.lean`", ", ".join(f"`{a}`" for a in AXIOMS),
                                f"“{v['verdict']}”, both kernels"], "accent": "amber"})
    arows.append({"cells": ["all", str(n_th), f"{ch['sorry']} with `sorry`, {ch['same_type']} of the same type",
                            f"the same three for each of the {n_th}", f"{len(verdicts)} of {len(p.configs)} accepted"],
                  "accent": "grey"})
    ha = c.table(X0, y + 30, [("Configuration", aw[0]), ("Theorems", aw[1]), ("Stated with `sorry` in", aw[2]),
                              ("Axioms each theorem reaches", aw[3]), ("Comparator", aw[4])], arows, size=S)
    kw = [250, 170, 170, 170, 170]
    c.text(X0, y + 30 + ha + 39, "The compiled constants of the folder's files outside `Challenge/`, by kind", 15,
           "muted", bold=True)
    krows = [[KIND[x], f"{v[0]:,}", f"{v[1]:,}", f"{v[0] - v[1]:,}", f"{v[2]:,}" if v[2] else ""] for x, v in
             sorted(k["kinds"].items(), key=lambda kv: (-kv[1][0], kv[0]))]
    krows.append(["all", f"{k['all']:,}", f"{k['used']:,}", f"{k['all'] - k['used']:,}", f"{k['stated_with']:,}"])
    hk = c.table(X0, y + 30 + ha + 54, [("Kind", kw[0]), ("Constants", kw[1]), ("Used", kw[2]), ("Not used", kw[3]),
                                        ("Stated with", kw[4])], krows, size=S)
    tool = cmp["tools"]
    tw = [140, 330]
    tx = X0 + sum(kw) + 50
    c.text(tx, y + 30 + ha + 39, "The run of Comparator, as noted by hand", 15, "muted", bold=True)
    trows = [[x, f"`{tool[x]}`"] for x in TOOLS] + [[x, rich(tool[x])] for x in sorted(tool) if x not in TOOLS]
    htl = c.table(tx, y + 30 + ha + 54, [("Of the run", tw[0]), ("`tools/meta-lean-refs.json` says", tw[1])],
                  trows, size=S)
    left = 30 + ha + 54 + max(hk, htl)
    kx = X0 + sum(aw) + 60
    hc = c.card(kx, y + 30, X1 - kx, "Reading the counts", [
        f"**The axioms.** `tools/lean-refs.lean` walks from the {n_th} theorems through the type and the value of "
        f"every declaration they reach, Mathlib's and Lean's included ({t['axioms']['reached']:,} constants "
        "together), and collects for each theorem the axioms it reaches: the three, for each. They are the three "
        "every configuration permits. The walk is that script's own. Lean's `#print axioms`, run in the same "
        f"build by the folder's `scripts/PrintAxioms.lean`, gives the same three for each of the {n_th}, and so "
        "does the README. No `sorryAx` is among them, so no compared theorem rests on a `sorry`.",
        f"**`Challenge/` and the proofs.** The folder declares each compared theorem twice under one name: in "
        "`Challenge/` with `sorry` for its proof, and in `proof/` with its proof. One Lean environment cannot "
        f"hold both, so the script reads two. `Challenge/` compiles to {ch['constants']} constants, all theorems, "
        f"all {ch['sorry']} with `sorry` for their value; the proofs declare all {ch['there']} names as theorems, "
        f"and all {ch['same_type']} have the same universe parameters and the same type as their namesake, up to "
        "the names of bound variables. The constants a type names are compared by name: that a name means the "
        "same in both is what Comparator checks, and this script does not.",
        f"**Comparator.** The folder's `.github/scripts/comparator-check.sh` was run on the build, one "
        f"configuration at a time, with the tools at the commits the folder pins. For each of the "
        f"{len(verdicts)} configurations the log has the lines “{KERNELS[0]}” and “{KERNELS[1]}” and ends "
        f"“{VERDICTS[0][2]}”. By the README that says that `Solution/` proves exactly the statements of "
        "`Challenge/` from the three axioms, and that the proofs replay in Lean's kernel and in nanoda. It does "
        "not say that a statement says what its paper prints. The table at the left gives the tools and what "
        "this repository noted of the sandbox.",
        f"**Constants and declarations.** A constant is anything the compiled files hold: {k['all']:,} outside "
        "`Challenge/`, most of them made by Lean beside what the source declares (a proof taken out of a "
        "definition, an equation lemma, a constructor). A declaration is what the reader of the other diagrams "
        f"finds in the source by its keyword: {d['read']:,} outside `Challenge/`, every one joined to the "
        "constant of its file with its name.",
        f"**Used, and stated with.** A constant is used when the walk from the {n_th} theorems reaches it: from a "
        "constant to all that its type or value refers to, from an inductive type to its constructors, from a "
        "constructor or a recursor to its type. It is stated with when the walk from the types of the theorems "
        f"alone reaches it. A declaration is used, or stated with, when its constant is: {d['used']:,} are used "
        f"({used_share:.1f}%), {d['stated_with']:,} of them stated with, and {d['unused']:,} are not used.",
        "**What was not checked.** The build and the run were made once, on one machine, and what they showed is "
        "in `lean-refs.json`; the diagrams' own build checks that file against the source's bytes, its "
        "declarations and this commit, and cannot check which constant refers to which, the axioms, or repeat "
        "the run. The papers were not read.",
    ], "grey", size=13.5, tint=False)
    y += max(left, 30 + hc) + 60

    # ---------------------------------------------------------------------------------- band 2: by library
    y = band(c, X0, y, "2 · By library, and by configuration, paper and tier",
             f"{readme} says: “{rich(trust)}”")
    fw = [230, 90, 130, 150, 130, 120, 120, 120]
    order = sorted(by_library, key=lambda x: (x not in TRUSTED, -by_library[x][3], x))
    frows = [{"cells": [f"`{lib}`", f"{v[0]:,}", f"{v[1]:,}", f"{v[3]:,}", f"{v[5]:,}" if v[5] else "", f"{v[4]:,}",
                        f"{v[3] - v[4]:,}" if v[3] - v[4] else "", pct(v[3] - v[4], v[3])],
              "accent": lat.LIB_ACCENT.get(lib, "grey")} for lib, v in ((x, by_library[x]) for x in order)]
    tot = [sum(v[i] for v in by_library.values()) for i in range(6)]
    frows.append({"cells": ["all, outside `Challenge`", f"{tot[0]:,}", f"{tot[1]:,}", f"{tot[3]:,}", f"{tot[5]:,}",
                            f"{tot[4]:,}", f"{tot[3] - tot[4]:,}", pct(tot[3] - tot[4], tot[3])], "accent": "grey"})
    hf = c.table(X0, y, [("Library", fw[0]), ("Files", fw[1]), ("Constants", fw[2]), ("Declarations", fw[3]),
                         ("Stated with", fw[4]), ("Used", fw[5]), ("Not used", fw[6]), ("Share not used", fw[7])],
                 frows, size=S)
    tx = X0 + sum(fw) + 50
    gw = [330, 110, 130, 210, 250, 170]
    grows = []
    for (cfg, paper, tier), v in tiers.items():
        what = "the machine" if paper is None else f"paper {paper}, {TIER[tier]}"
        grows.append({"cells": [what, str(v[0]), str(v[1]) if v[1] else "", span(v[2]), span(v[3]), span(v[4])],
                      "accent": lat.PAPER_ACCENT.get(paper, "grey")})
    c.text(tx, y + 15, f"The {n_th} theorems: fewest · median · most", 15, "muted", bold=True)
    hg = c.table(tx, y + 30, [("Theorems of", gw[0]), ("Theorems", gw[1]), ("Type is one proposition", gw[2]),
                              ("Declarations stated with", gw[3]), ("Declarations reached", gw[4]),
                              ("Longest chain", gw[5])], grows, size=S)
    kx = tx + sum(gw) + 50
    n_prop = sum(v[1] for v in tiers.values())
    hk = c.card(kx, y + 30, X1 - kx, "Reading the tables", [
        f"**What a statement uses.** The walk from the types of the {n_th} theorems reaches {d['stated_with']:,} "
        f"declarations, and every one is in " + ", ".join(f"`{x}`" for x in TRUSTED[:-1]) + f" or `{TRUSTED[-1]}`: "
        "none in `proof/`. So the libraries the README names are, with Mathlib and Lean, all that the compiled "
        "statements refer to. "
        + " ".join(f"`{x}`: {by_library[x][5]:,} of {by_library[x][3]:,}." for x in TRUSTED)
        + " The declarations of those libraries no statement reaches are definitions and lemmas beside the "
        "statements.",
        f"**One proposition.** The type of {n_prop} of the {n_th} theorems is one name and nothing else, "
        "`theorem t : P`, and `P` is the proposition the reader of the other diagrams pairs the theorem with from "
        f"the text. The other {n_th - n_prop} are the theorems on the machine, which write their statement out.",
        f"**Reached.** A theorem reaches between {min(reaches):,} and {max(reaches):,} declarations of the folder; "
        "the median of a group is the lower of its two middle values. The longest chain is the greatest number of "
        "declarations, each referring to the next, from the theorem down; diagram T2 draws the longest of all.",
        f"**Circles.** {circled} declarations refer to each other in {len(t['circles'])} circles. Every one is an "
        "inductive type or a structure of the source, declared with the others of its circle; a chain passes "
        "each declaration once.",
    ], "grey", size=13.5, tint=False)
    y += max(hf, 30 + hg, 30 + hk) + 60

    # ---------------------------------------------------------------------------------- band 3: proof/QL
    n_ql = by_library["QL"]
    y = band(c, X0, y, f"3 · The {len(by_folder)} folders of `proof/QL`, and the declarations the theorems do not use",
             f"{readme}, “What is formalized”, fourth row: “{rich(row4['what'])}”, in {rich(row4['where'])}, "
             f"checked by {rich(row4['by'])}. A declaration no compared theorem uses is checked by the build alone.")
    qw = [180, 80, 130, 110, 110, 110]
    names = sorted(by_folder)
    half = -(-len(names) // 2)
    hq = 0
    for i in range(2):
        qrows = [{"cells": [f"`{f}`", f"{v[0]:,}", f"{v[1]:,}", f"{v[2]:,}", f"{v[1] - v[2]:,}" if v[1] - v[2] else "",
                            pct(v[1] - v[2], v[1])],
                  "accent": lat.PAPER_ACCENT.get(int(f[2]) if f.startswith("P0") else None, "grey")}
                 for f, v in ((f, by_folder[f]) for f in names[i * half:(i + 1) * half])]
        if i == 1:
            tq = [sum(v[j] for v in by_folder.values()) for j in range(3)]
            qrows.append({"cells": ["all 36", f"{tq[0]:,}", f"{tq[1]:,}", f"{tq[2]:,}", f"{tq[1] - tq[2]:,}",
                                    pct(tq[1] - tq[2], tq[1])], "accent": "grey"})
        hq = max(hq, c.table(X0 + i * (sum(qw) + 40), y, [("Folder", qw[0]), ("Files", qw[1]),
                                                          ("Declarations", qw[2]), ("Used", qw[3]),
                                                          ("Not used", qw[4]), ("Share", qw[5])], qrows, size=S))
    tx = X0 + 2 * sum(qw) + 40 + 50
    tw2 = [470, 110, 130]
    c.text(tx, y + 15, f"The {len(TOP)} files with the most declarations not used", 15, "muted", bold=True)
    ht = c.table(tx, y + 30, [("File", tw2[0]), ("Not used", tw2[1]), ("Declarations", tw2[2])],
                 [{"cells": [linked(p.file_url(q), code(q, 46)), str(n), str(m)], "accent": "grey"}
                  for q, n, m in most], size=S)
    kx = tx + sum(tw2) + 50
    none_used = sorted(f for f, v in by_folder.items() if v[1] and not v[2])
    mostly = sorted((f for f, v in by_folder.items() if v[2] and 2 * (v[1] - v[2]) > v[1]),
                    key=lambda f: (-(by_folder[f][1] - by_folder[f][2]) / by_folder[f][1], f))
    hk = c.card(kx, y + 30, X1 - kx, "Reading the table", [
        f"**Most of `proof/QL` is used.** Of its {n_ql[3]:,} declarations the {n_th} theorems use {n_ql[4]:,} and "
        f"do not use {n_ql[3] - n_ql[4]:,} ({pct(n_ql[3] - n_ql[4], n_ql[3])}).",
        (f"**No declaration is used** of " + ", ".join(f"`{f}` ({by_folder[f][1]:,})" for f in none_used) + ". "
         if none_used else "")
        + "**More than half are not used** in " + ", ".join(
            f"`{f}` ({by_folder[f][1] - by_folder[f][2]:,} of {by_folder[f][1]:,})" for f in mostly) + ".",
        f"**By file.** In {files[1]:,} of the {files[0]:,} files outside `Challenge/` every declaration is used, "
        f"the files without declarations among them; in {files[2]:,} files with declarations none is. Counting "
        f"every constant, those Lean made included, the walk reaches none of {files[3]:,} files.",
        "**What the count does not say.** Why a declaration is not used. The README's table gives the papers' "
        "lemmas and the programs to `lake build`, not to Comparator: a result stated for its own sake, with no "
        "compared theorem above it, is counted here as not used, and so is a lemma that only automation could "
        "have applied and did not. This diagram did not sort them, and does not list them: `lean-refs.json` has "
        "the count of each file.",
    ], "grey", size=13.5, tint=False)
    y += max(hq, 30 + ht, 30 + hk) + 60

    # ---------------------------------------------------------------------------------- band 4: the reading of names
    n_text, n_lean, n_both = (sum(v[i] for v in read.values()) for i in (1, 2, 3))
    y = band(c, X0, y, "4 · The reading of names, set against the build",
             "Diagrams R1 and R3 to R8 read which declaration's text names which. For the "
             f"{len(graph):,} declarations of " + ", ".join(f"`{g}/`" for g in t["graph_files"])
             + ", `lean-refs.json` holds the references Lean records between them, and this band sets the two "
             "side by side: a pair is (A, B), where the text of B names A, or the compiled B refers to A.")
    rw = [230, 150, 170, 190, 170, 190]
    rrows = [{"cells": [f"`{lib}`", f"{v[0]:,}", f"{v[1]:,}", f"{v[3]:,}", str(v[1] - v[3]) if v[1] - v[3] else "",
                        f"{v[2] - v[3]:,}"], "accent": lat.LIB_ACCENT.get(lib, "grey")} for lib, v in read.items()]
    rrows.append({"cells": ["all", f"{len(graph):,}", f"{n_text:,}", f"{n_both:,}", str(n_text - n_both),
                            f"{n_lean - n_both:,}"], "accent": "grey"})
    hr = c.table(X0, y, [("Library of B", rw[0]), ("Declarations", rw[1]), ("Pairs read from text", rw[2]),
                         ("Of them, Lean records", rw[3]), ("Lean does not", rw[4]),
                         ("Lean records, text does not name", rw[5])], rrows, size=S)
    nw = [380, 330, 190]
    half = (len(NOT_RECORDED) + 1) // 2
    tx = X1 - 2 * sum(nw) - 50
    c.text(tx, y + 15, f"The {len(NOT_RECORDED)} pairs read from the text that Lean does not record", 15, "muted",
           bold=True)
    hn = 0
    for i, part in enumerate((NOT_RECORDED[:half], NOT_RECORDED[half:])):
        hn = max(hn, c.table(tx + i * (sum(nw) + 50), y + 30,
                             [("The text of B", nw[0]), ("was read as naming A", nw[1]), ("Why, by eye", nw[2])],
                             [[f"`{b}`", f"`{a}`", WHY[k]] for a, b, k in part], size=S))
    hk = c.card(X0, y + hr + 40, tx - 50 - X0, "Reading the comparison", [
        f"**The text reading is nearly a part of Lean's.** {n_both:,} of the {n_text:,} pairs read from the text "
        f"are references Lean records; {n_text - n_both} are not, and the table lists them with a reason for "
        f"each, read in the file by eye once, 2026.12.07. **{n_mis} are misreadings**: a field, a bound name, a "
        "name after a dot or a constructor that the reader took for a declaration of the same last name. "
        f"**{n_why['mutual']} are written and not compiled**: the two declarations stand in one `mutual` block "
        "and each names the other, and Lean compiles each from the recursors of the types, with no reference "
        f"to the other; the build checks which pairs stand so. **{n_why['unfolded']} are unfolded**: the text "
        "names `Fam.At` in the type of a term and `Node` in `inferInstanceAs`, and the compiled term holds what "
        "the name unfolds to.",
        f"**Lean records {n_lean - n_both:,} more.** A reference where the text of B does not write A's name: "
        "through a `variable` line above B, a type Lean fills in, a notation, an instance, or a projection whose "
        "type mentions A. The reading of text was not made to find those.",
        "**Where the diagrams use it.** R3, R4 and R5 draw the arrows of one file each and fail unless every "
        "arrow is a reference of this graph; they record the references that are not arrows. R6 names the "
        "pairs not recorded among its nine files, all misreadings. R7 and R8 count names by file and are not "
        "compared pair by pair.",
        "**What it does not show.** A reference Lean records says that the compiled term names a constant, "
        "directly or through constants Lean made beside the source; it does not say where in the text, or why.",
    ], "grey", size=13.5, tint=False)
    y += max(hr + 40 + hk, 30 + hn)
    return c
