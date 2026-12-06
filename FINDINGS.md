# What the posters found

Read from the folder `lattices/` of anthropics/formal-math at `LATTICES_COMMIT` = `6bb031d7ec`, as text. Each
line names the recorded value it rests on; when the pin moves or a record changes, read the line again. Nothing
here comes from a build, and none of it has been sent to the folder's authors: its README says it accepts no
contributions.

## The folder's counts hold

1. **The README's 132, 190 and 63 are the files' counts, name for name.** The three comparator configurations
   name 385 theorems; they are the theorems of the three Challenge files in order; 132 stand under a heading
   "the theorems (`PaperDefs/`)", 190 under "the details (`PaperDetails/`)", 63 in `Challenge/Machine.lean`; by
   paper, 81 + 104, 24 + 35, 19 + 35 and 8 + 16, as the README's table has it. R1: `COUNTS`, `CONFIGS`.
2. **Every compared name has one proposition and one theorem behind it.** Each of the 322 theorems of the
   papers is `theorem N : _root_.P := by sorry` with `P` defined once, as a `def … : Prop`, in the folder its
   heading names; each of the 385 names is declared once outside `Challenge/`, as a theorem: 301 in
   `proof/QL/Papers`, 21 in `proof/QL/Named`, 63 in `proof/CryptoConsistency/Theorems`. The Solution files
   import the file of 322 directly and reach the 63 on the machine through `CryptoConsistency`. R1: `WHERE`,
   and the reader's own checks.
3. **`sorry` stands where the README says.** 385 lines of code hold the word, all in `Challenge/`, one for each
   theorem; none elsewhere; no line begins with `axiom`. A search of the text with comments left out, not a
   check by Lean. R1: `N_SORRY`, `N_AXIOM`.

## Where the files say more than the documents

4. **Two lakefile comments name fewer imports than the files have.** The comment on `PaperDefs` says it
   "imports Mathlib and CryptoDefs", and that on `PaperDetails` "Mathlib, CryptoDefs and PaperDefs"; 1 `import`
   line of `PaperDefs` and 4 of `PaperDetails` name a module of `Batteries`. The comments on `CryptoDefs`,
   `CryptoMeta` and `QLMeta` name exactly what the files import. Batteries is a dependency of Mathlib, so this
   changes nothing a reader has to trust; the comment is short by one name. R2: `BEYOND`, `OUTSIDE`.
5. **No library marked Trusted imports one that is not.** The five the lakefile's comments mark Trusted
   (`CryptoDefs`, `ConsistencyDefs`, `PaperDefs`, `PaperDetails`, `Challenge`) import each other, Mathlib and
   Batteries, and nothing of `proof/`. R2: `IMPORTS`, and a computed sentence.
6. **153 of the 4,328 Lean files are imported by no file.** 143 are in `QL`. The lakefile builds a library by a
   glob over its folder, so each is built; whether a compared theorem uses it, the import lines do not say, and
   nothing here does. One file, `scripts/PrintAxioms.lean`, is in no library; the README runs it on its
   own, with `lake env lean`. R2: `N_UNIMPORTED`, `UNOWNED`.
7. **"Main" means two things for paper 4.** The README counts 8 main statements for the paper, the 8
   propositions of `PaperDefs/P04.lean`. The file itself sets 6 under its heading "Main theorems" and 2,
   `Statement_secondReduction` and `Corollary_8_4`, under "Further theorems"; the README's 16 "further
   statements" are other propositions, in `PaperDetails/`. R3: `STATED`.
8. **The eight statements of paper 4 are three families.** Four name the same four notions (`Parameters`,
   `Parameters.Bounded`, `Parameters.Decides`, `Parameters.factor`); two are `EncryptionFromGapSVP` at one
   choice of its arguments; two are `HardInDimension`. No statement names another. R3: `EXPECTED`.
9. **`docs/INDEX.md` lists 14 of the file's 30 declarations**, under 8 printed numbers, and none the file does
   not declare. The document calls its lists a selection. R3: `INDEXED`. Finding 10 has the same for every
   file.

## The folder's two documents, against its files

10. **Every file and every name of `docs/INDEX.md` is in the Lean files.** The document lists 744 items (408,
    139, 126 and 71 for papers 1 to 4), no item twice, and under them 993 files and 5,207 names. Each file
    exists, and each name is declared in the file the document gives for it: 5,119 by a keyword, 88 as a field
    of a structure or class declared there. F2: `ITEMS`, `N_NAMES`, `FILES`, and the reader's own check
    (`Proof.index`).
11. **The index reaches a part of each library, by its own account a selection.** It names 14 of the 18 files
    of `PaperDefs`, 76 of the 170 of `PaperDetails`, 343 of the 565 of `QLStatement` and 560 of the 3,188 of
    `QL`. F2: `FILES`.
12. **The names of the index found 3 declarations this repository's reader had missed.** `QL.P02.closestText`,
    `QL.P02.Rand.pairs` and `QL.LatData.firstDual` are written with the keyword on the indented line after the
    modifiers (`@[expose] noncomputable` and then `def`). The reader now reads such a pair of lines, and finds
    89,300 declarations where it found 89,297. A fault of the reader, not of the folder; what else the reader
    misses is not known. R2's count of declarations; `diagrams/README.md`, "What is not checked".
13. **289 of the 322 compared propositions of the papers are listed in the index**: 114 of the 132 main
    statements and 175 of the 190 further ones; by paper, 65 of 81 and 96 of 104, 22 of 24 and 33 of 35, 19 of
    19 and 31 of 35, 8 of 8 and 15 of 16. Of the 33 not listed, 18 have a name that begins `Abstract_` or
    `Statement_`, which carries no printed number, and 10 are in the namespace `QL.Minimal`. The index is by
    printed number, so a statement without one has no item to stand under. F2: `LISTED`, and computed counts.
14. **The index marks five items "not stated"; `docs/departures.md` and the README name two of them.** The two
    are Remark 25.20 of paper 1 and Remark 6.4 of paper 4, the remarks the documents call not formalized. The
    other three are tables: Table 31.2 of paper 1, Table 3.1 and Table 4.1 of paper 4. Remark 25.20 has a
    file all the same, in `proof/QLStatement`, after its note "(open questions)". F2: `NOT_STATED`; F1:
    `NOT_FORMALIZED`.
15. **Every printed number in a bullet of `docs/departures.md` is the number of exactly one item of the
    index.** 11 of the 14 bullets on single papers write 21 numbers between them; 3 write none, nor do the 6
    bullets on all papers. Each of the document's 9 code runs names a folder or a file the folder has, or is
    the pattern `…_detailed`, which 16, 18, 16 and 4 compared propositions of papers 1 to 4 end with, all in
    `PaperDetails`. F1: `REFERS`, `CODE`, `N_DETAILED`.

## The imports

16. **The longest chain of imports has 105 files and ends outside the libraries.** Its last file is
    `scripts/PrintAxioms.lean`, the only file with a chain of that length; the file before it is
    `Solution/Papers2to4.lean`, so the longest chain inside the libraries has 104. From the bottom it has 1
    file of `proof/Crypto`, then 6 of `proof/QL/Tactic`, 1 of `Num`, 25 of `Poly`, 14 of `Data`, 24 of `Run`, 3
    of `Host`, 6 of `Close`, 5 of `Quantum`, 1 of `P02`, 16 of `P03` and 1 of `Papers`. It enters no folder
    twice, and it has no file of `proof/QL/P01` or `proof/QL/P04`. At 10 of its 104 steps another import has an
    equally long chain below it, so it is one of several. The 105 files hold 20,436 of the folder's 650,600
    lines of code. T1: `PATH`; R2: `N_CHAIN`.

## Paper 3, statement by statement

17. **"Main" means two things for paper 3 as well, and its heading holds two notions.** The README counts 19
    main statements for the paper, the 19 propositions of `PaperDefs/P03.lean`. The file sets 8 under its
    heading "Main theorems" and 11 under "Further theorems"; the README's 35 "further statements" are other
    propositions, in `PaperDetails/`. Two definitions that are not propositions, `criticalRank` and
    `hermiteExponent`, stand under "Main theorems" before `Theorem_20_1`, which names both. R4: `STATED`,
    `AMONG`.
18. **The 19 statements name 23 of the file's 32 notions, and none names another statement.** Of the 76 names
    one declaration's text has of another, 25 are between notions and 51 from a statement to a notion. Four
    statements (`Theorem_B`, `Proposition_16_5`, `Overview_moduli`, `Corollary_18_10`) name `AttacksLWE` and
    `SolvesByCalls` and no other; `Theorem_20_1` names those two and four more; `Theorem_A` names seven, the
    most. `Theorem_C` and `Proposition_13_1` name no declaration of the file: their text is in the names of
    `PaperDefs/Common/` alone. Each of the 9 notions no statement names is named by another notion. R4:
    `EXPECTED`.
19. **Reading R4's arrows against the file found 2 names this repository's reader had missed.** `Theorem_A`
    writes `A.FindsInLinearTime` after `∃ A : TwoForms,` (`PaperDefs/P03.lean:325`) and `Corollary_5_2` writes
    `Alg.FindsInLinearTime` after `∃ Alg : TwoForms,` (line 467): field notation on a variable with a capital
    letter, bound without brackets. The reader took `v.f` for field notation only where `(v : T)` stood in
    brackets or `v` was in lower case; it now reads a binding without brackets too, and gives 76 names where it
    gave 74. The expectations of R1 and R3 came out as they were. R4: `EXPECTED`.
20. **The text of `PaperDefs/P03.lean` names 53 declarations of 6 other files**, 52 of them in five files of
    `PaperDefs/Common/` and 1 in `CryptoDefs/Foundations`. One of them, `QL.Common.AttacksLWE`, has the last
    name of the declaration that names it, `QL.P03.AttacksLWE`. `docs/INDEX.md` lists 24 of the file's 51
    declarations, under 21 printed numbers, and none the file does not declare. R4: `OUTSIDE`, `INDEXED`.

## Paper 2, statement by statement

21. **One of the README's 24 main statements of paper 2 is not in the paper's start file.** 23 are
    propositions of `PaperDefs/P02.lean`. The 24th, `QL.StandardGatesExist` ("There is a standard set of
    gates"), is declared in `PaperDefs/Common/Circuits.lean:165`; the Challenge file states it last under the
    heading "Paper 2, the theorems (`PaperDefs/`)", as `QL.standardGatesExist`
    (`Challenge/Papers2to4.lean:123`). Its text names no declaration of `PaperDefs/P02.lean`. The file sets 8
    statements under "Main theorems" and 15 under the three parts of "Further theorems" (8, 5 and 2); five
    other declarations stand under those headings, four under "Main theorems" and `SolverYieldsSIS` under
    "Part 1: SIS". R5: `STATED`, `AMONG`, `ELSEWHERE`.
22. **One declaration of the file is outside its namespace.** `PaperDefs/P02.lean:104` declares
    `_root_.QL.Euclid.IsSmooth` inside `namespace QL.P02`; the other 55 are in `QL.P02`. R5: `PLACE`, which has
    it by its whole name.
23. **13 of the file's 23 statements reach `SolvesWith` by a chain of names, 6 reach `SolvesWithCircuit`.** The
    two stand under the file's heading "What a classical reduction does with an oracle, and a quantum one with
    a circuit". `Proposition_23_1a` reaches both; 5 reach neither. Of the 80 names one declaration's text has
    of another, 19 are between notions and 61 from a statement to a notion; none is from a statement. The
    statements name 29 of the 33 notions, and each of the other 4 is named by a notion. The text of `Theorem_C`
    is `∃ C, TheoremCWith C`; `Theorem_18_1` and `Proposition_23_1a` name `TheoremCWith` too.
    `Corollary_9_1_parameters` names no declaration of the folder that the reader finds. Read against the file
    by eye, the 80 were what the reader gave. R5: `EXPECTED`.
24. **The reader had taken one heading from a module comment, the one that opens it.** `PaperDefs/P02.lean`
    writes `### Part 1: SIS` (line 387) in the comment that opens with `## Further theorems` (line 385), so 9
    declarations were read as standing under "Further theorems". The reader now takes every heading line of a
    module comment. The headings of `PaperDefs/P03.lean` and `PaperDefs/P04.lean` came out as they were. R5:
    `SECTIONS`.
25. **The text of `PaperDefs/P02.lean` names 59 declarations of 5 other files**, all in `PaperDefs/Common/`, 31
    of them in `Lattices`. `docs/INDEX.md` lists 34 of the file's 56 declarations, under 27 printed numbers,
    and none the file does not declare. R5: `OUTSIDE`, `INDEXED`.

## Not found, because not looked for

Whether any proposition departs from its paper; whether `docs/departures.md` lists every difference; whether an
item of the index is the paper's item of that number; whether any of this survives a build; anything about
paper 1 beyond the counts of R1, the index and the list of differences, and about papers 2 and 3 beyond
those, R4 and R5; anything about `proof/QLStatement/`, the statements on explicit programs, beyond the names the
index gives there.
