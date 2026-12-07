# What the posters found

Read from the folder `lattices/` of anthropics/formal-math at `LATTICES_COMMIT` = `6bb031d7ec`, as text. Each
line names the recorded value it rests on; when the pin moves or a record changes, read the line again. Nothing
here comes from a build but the section "What a build showed", and none of it has been sent to the folder's
authors: its README says it accepts no contributions.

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
    89,300 declarations where it found 89,297. A fault of the reader, not of the folder. What else it misread
    a build showed later (67). R2's count of declarations; `diagrams/README.md`, "What is not checked".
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
25. **The text of `PaperDefs/P02.lean` names 58 declarations of 5 other files**, all in `PaperDefs/Common/`, 30
    of them in `Lattices`. The record held 59 and 31 until Phase 4d: one was a misreading (37). `docs/INDEX.md` lists 34 of the file's 56 declarations, under 27 printed numbers,
    and none the file does not declare. R5: `OUTSIDE`, `INDEXED`.

## Paper 1, by part

26. **The start file of paper 1 declares nothing.** `PaperDefs/P01.lean` is 60 lines: a comment, the word
    `module` and 5 `import` lines. The eight files of `PaperDefs/P01/` declare 350 names, and six of them hold the 81 propositions of
    the paper's main theorems: `PartOne` 7, `PartTwo` 27, `PartThree` 6, `PartFour` 7, `PartFive` 26, `Cases`
    8. `Notions` (51 declarations) and `Hermitian` (37) hold none. The start files of papers 2 to 4 declare
    56, 51 and 30. R6: `COUNTS`, `STATED`.
27. **Among the nine files there are 11 `import` lines, and `Cases` is on one of them, the start file's.**
    The start file imports `Cases` and four of the five parts; `PartFive` imports `PartFour`, the parts one to
    four import `Notions`, and `PartThree` imports `Hermitian` as well. `Cases` imports none of the other
    eight; of the folder it imports three files of `CryptoDefs/`, and its head says "The file reads the
    machine and Mathlib only". The names the reader finds in it agree: 58 of its own declarations and 13 of
    four files of `CryptoDefs/`, none of `PaperDefs/Common/` or of the other eight. R6: `EXPECTED`, `OUTSIDE`,
    `NAMED`.
28. **"Main" means two things for paper 1 as well.** Of the 81 propositions the README counts as main
    statements, 57 stand under a heading of their file that begins "Main theorems" and 24 under "Further
    theorems": 1 of 7 in `PartOne`, 7 of 27 in `PartTwo`, 3 of 6 in `PartThree`, 2 of 7 in `PartFour`, 7 of 26
    in `PartFive`, 4 of 8 in `Cases`. The paper's 104 further statements by the README's count are in
    `PaperDetails/P01/`. R6: `SECTIONS`.
29. **`docs/INDEX.md` lists 65 of the 81 under a printed number.** The 16 it does not are the 8 of `Cases`, 7
    of the 9 whose name begins `Abstract_`, and `FiltrationOraclesExist`. By file: `PartOne` 7 of 7, `PartTwo`
    22 of 27, `PartThree` 6 of 6, `PartFour` 6 of 7, `PartFive` 24 of 26, `Cases` 0 of 8. R6: `INDEXED`; the
    names are computed and drawn in the header of band 3.
30. **No statement of paper 1 names another, and the Challenge file keeps each file's order but one.**
    `Challenge/Paper1.lean` takes the files in the order `PartOne`, `PartTwo`, `PartThree`, `PartFour`,
    `PartFive`, `Cases`; within `Cases` its order is not the file's. The theorems of the same names are in
    files of `proof/QL/Papers/P01/` (74) and `proof/QL/Named/` (7). R6: `STATED`; the order within a file and
    the folders are computed.
31. **A file's text names declarations of files it has no `import` line for.** `PartFive` imports `PartFour`
    alone among the nine and names 21 declarations of `Notions`, which `PartFour` imports; six of the eight
    files name declarations of `PaperDefs/Common/Encodings`, which none of the nine imports. These are counts
    of the reader's and were not read against the files by eye. R6: `NAMED`, `EXPECTED`, `OUTSIDE`.
32. **Two arrows were drawn one on the other on R4 and on R5, and looking had not found it.** Drawing R6 put
    the line out of `Cases` on the line into `PartFour`. A count over the committed posters then found 4 such
    places on R4 and 5 on R5, eight of them 7 to 14 pixels long and one of 81, where an arrow left a card at
    the x at which another entered the card below, or went down a gutter at it. `cards.arrows` now orders the
    arrows of a lane so that none does, and `Canvas.check` warns of two arrows on one line. This is a finding
    about the posters, not the folder. `src/cards.py`, `lane_order`; `src/lib.py`, `Canvas.check`.

## The machine

33. **The 13 files that define the machine and the textbook notions declare 186 names and no theorem.**
    `CryptoDefs/` has 7 files with 134 declarations, 98 of them in `Foundations`; `ConsistencyDefs/` has 6 with
    52. By keyword: 123 `def`, 28 `abbrev`, 22 `structure`, 13 `inductive`; no `theorem`, `lemma` or `axiom`.
    The lakefile calls both libraries "Trusted", and the head of `Challenge/Machine.lean` says "The imported
    files hold definitions only". Each library's root file imports its folder's files, declares nothing and is
    imported by no file. R7: `PLACE`, `COUNTS`, `KINDS`, `SAID`.
34. **Among the 13 files and `Challenge/Machine.lean` there are 20 `import` lines, and none of the 14 imports
    another file of the folder.** No file of `CryptoDefs/` imports one of `ConsistencyDefs/`.
    `Challenge/Machine.lean` imports six of the 13 (`Notions`, `Circuits`, `Classes`, `Guests`, `Strings`,
    `Turing`) and reaches the other seven through them. R7: `EXPECTED`, and a check that raises.
35. **The 63 theorems stand under 5 headings of level 2, and the theorems of one heading are proved in one
    file.** 6, 15, 24, 5 and 13 theorems, in `Functions`, `Classes`, `Oracles`, `Circuits` and `Resources` of
    `proof/CryptoConsistency/Theorems/`. Every declaration of `Challenge/Machine.lean` is one of the 63, each
    ends `:= by sorry`, and `comparator-machine.json` names them in the file's order. `Solution/Machine.lean`
    has one `import` line, for `proof/CryptoConsistency.lean`. R7: `SECTIONS`, `WHERE`; the rest raised.
36. **The text of the 63 theorems names 55 of the 186 declarations.** 18 of the 98 of `Foundations`, 3 of 17
    of `Problem`, 2 of 3 of `Notions`, 2 of 6 of `HostProgram`, 1 of 2 of `Complexity`; all 6 of `Turing`, 7 of
    13 of `Classes`, 6 of 8 of `Strings`, 5 of 7 of `Problems`, 4 of 16 of `Circuits`, 1 of 2 of `Guests`; none
    of the 4 of `Blocks` or the 4 of `Probability`. Every theorem names at least one, and none names a
    declaration of another file of the folder. The other 131 are reached, if at all, through the definitions
    that are named; no poster follows a name into a definition. The counts can be short (38). R7: `NAMED`.
37. **Reading the names of the 63 theorems against the file found five kinds of misreading, and one of them
    was in R5's record.** The reader took `x.length` for `Prog.length` and `r.cost` for `Prog.Atom.cost`, where
    `x` and `r` are bound without a type; a bound `P` for `Machine.P`; the field name in `{ time := T, qubits
    := … }` for `Crypto.qubits`; and `call` of `.call` for `Prog.call`. The reader now passes over a name
    that the text binds as a variable, a field or argument name before `:=`, and a name after a dot, and does
    not guess a namespace for `v.f` where `v` is bound without a type. Over `PaperDefs/`, `PaperDetails/`,
    `Challenge/`, `CryptoDefs/` and `ConsistencyDefs/` the names of 151 declarations changed, each by losing
    names. The arrows of R1, R3, R4 and R5 came out as they were. R5's count of names in
    `PaperDefs/Common/Lattices` went from 31 to 30: `QL.Negacyclic.map` had been read from `noise.map` in
    `Proposition_13_5` (`PaperDefs/P02.lean:485`), where `noise` is bound by `let` and `map` is Mathlib's. R6's
    counts lost 8 names in five files. R7: `NAMED`; R5: `OUTSIDE`; R6: `NAMED`; `src/lat.py`, `named_in`,
    `_locals`.
38. **The reader now gives fewer names than the text has, and three of the 8 names R6 lost were right.**
    `Corollary_24_9` writes `semistable.InNP` and `below.InCoNP` (`PaperDefs/P01/PartTwo.lean:408`), where
    `semistable` is bound by `let` to a `Promise`, and `Solution.coefficient` writes `(Sum.elim p.1 p.2
    i.1).coefficients` (line 188): `QL.Promise.InNP`, `QL.Promise.InCoNP` and `QL.Negacyclic.coefficients`
    are no longer read. The other 5 were misreadings of the kinds of 37. In `Challenge/Machine.lean`, 29 of
    the 63 theorems write a name after a dot that follows no name: `.onTrueAnswers` in 12 and `.onAllAnswers`
    in 11, constructors, which the reader does not hold as declarations; `.empty` in 5, which is
    `Crypto.Arity.empty` (`CryptoDefs/Foundations.lean:196`); `(C n).size`, `.outProb` and `.prob` on a
    circuit, `.compute`, `.start`, and `.classical`, `.Uses`, `.result` on `(H.plug A)`. What these would add
    to the counts of 36 was not counted. R7: `N_DOTTED`; R6: `NAMED`.

## The further statements

39. **`PaperDetails/` has 170 files with 1,455 declarations, and 11 of the files hold the 190 further
    statements.** By the folder under it: `Common/` 86 files and 439 declarations, `P01/` 50 and 564, `P02/` 11
    and 112, `P03/` 14 and 111, `P04/` 8 and 229, each `P0n/` with its start file `P0n.lean`; the root file
    declares nothing. The statements are in six files of paper 1 (12, 32, 15, 10, 33 and 2), two of paper 2 (34
    and 1), one of paper 3 (35) and two of paper 4 (15 and 1). The Challenge files take them file by file and
    keep each file's order. R8: `FOLDERS`, `FILES`, `COUNTS`, and a check that raises.
40. **The library the lakefile calls "Trusted: further statements of the papers" holds 17 theorems.** 16 are
    in seven files of `PaperDetails/Common/` (`Saturated` 5, `Places` 3, `Exterior`, `Metrics` and
    `ResidueSpaces` 2 each, `NumberFieldLattices` and `Ring` 1 each) and 1 in `PaperDetails/P01/Conjugation`.
    None has `sorry` in its text; whether Lean accepts them was not checked. The other 1,438 declarations are
    1,188 `def`, 120 `abbrev`, 81 `structure`, 28 `instance`, 12 `inductive` and 9 `class`. `CryptoDefs/` and
    `ConsistencyDefs/`, which the lakefile also calls trusted, hold no theorem (33). R8: `KINDS`.
41. **`docs/INDEX.md` lists 175 of the 190 under a printed number**: 96 of 104, 33 of 35, 31 of 35 and 15 of
    16. The 15 it does not: of paper 1 `Abstract_moduleSIS_detailed`, `Abstract_conjecturesImplyBounds`,
    `Statement_searchBoundFails`, `Statement_distinguishingBoundFails`, `Statement_randomCodes`,
    `Statement_invariantsAreGenus`, `UnitVectorsTheorem` and `SummandsTheorem`; of paper 2 `Remark_B_converse`
    and `Abstract_random_lattices_detailed`; of paper 3 `Elliptical_noise`, `Abstract_converse_detailed`,
    `Reduction_in_the_same_rank` and `Abstract_exponents_linearInGates`; of paper 4 `Statement_toldNumber`.
    The theorems of the same names are in `proof/QL/Papers/P01/` (92) and `proof/QL/Named/` (12) for paper 1,
    and in files directly in `proof/QL/Papers/` for papers 2 to 4. R8: `INDEXED`, `WHERE`; the names are
    computed and drawn in band 3, an empty cell of the column "Index".
42. **54 further statements are named `X_detailed`, and 53 have a main statement `X` of the same paper.** 16,
    18, 16 and 4 by paper. `QL.P02.Proposition_23_1_detailed` has none: paper 2's start file declares
    `Proposition_23_1a`, and the index lists the two under "Theorem 18.1" and "Proposition 23.1". The head of
    `PaperDetails/P02.lean` states the rule ("A statement `X_detailed` refines the statement `X` of
    `PaperDefs/P02`"); the heads of `P01.lean` and `P03.lean` name detailed forms without it, and the pairing
    on R8 is by name. The index lists 46 of the 53 pairs under an item that has both. R8: `UNPAIRED`, `SAID`.
43. **No detailed form names its statement.** By the reader's names, the text of no `X_detailed` writes `X`:
    each is written out again, or through another definition. 6 are one line that names one declaration
    (`Theorem_C_detailed` of paper 1 is `∃ P V C radius, IsProgramOfTheoremC P V C radius`,
    `PaperDetails/P01/PartTwo.lean:291`; five of paper 2, as `∃ C, ReducesToLWE C`, `PaperDetails/P02.lean:375`).
    The detailed form has more lines than its statement in 29 pairs, fewer in 11, as many in 13. The texts of
    the 53 statements name 456 declarations, counted pair by pair, those of the detailed forms 438, and 291 are
    named by both texts of a pair. One further statement names another (`QL.P02.Theorem_19_6` names
    `QL.P02.QuantumStep`) and none names a main statement. These are the reader's names, not read against the
    files by eye, and a count can be short (38). That a detailed form implies its statement is not checked by
    these posters. R8: `NAMED`, and two checks that raise.

## The proofs, by folder

44. **`proof/QL/` has 3,187 files in 36 folders, with 72,499 declarations, 60,394 of them `theorem` or
    `lemma`.** `P01/` has 590 files and 18,282 declarations, `Quantum/` 340 and 9,725, `Lattice/` 172,
    `P02/` 164, `P03/` 140, `Cited/` 137; `Complexity/` has 1 file and `Witness/` 4. No file is outside a
    folder, and the root file `proof/QL.lean` has no `import` line. The theorems of the same names as the 322
    compared statements are in `Papers/` (301) and `Named/` (21). R9: `FOLDERS`, `WHERE`.
45. **The folders are in an order by their imports, but for two.** 388 pairs of folders have `import` lines,
    8,697 lines in all, beside 6,657 among files of one folder. Put by level, a folder above every folder its
    files import, there are 21 levels, from `Tactic/` (0), which imports no other folder, to `Named/` (20),
    which imports 33 of the other 35. `Consistency/` and `Named/` are imported by none; `Comb/` and `Num/`
    by 27 each. `Minimal/` and `P01/` import each other: 25 lines of `Minimal/` for files of `P01/`, and one
    of `P01/`, in `P01/Lemmas/Masses.lean`, for `Minimal/Compression`. The files themselves are in no cycle,
    as Lean requires. R9: `IMPORTS`, `PLACE`, `CYCLE`; the three counts of this line were also made with
    `grep` over the `import` lines.
46. **The README names 9 of the 36 folders, and its two ranges are not ranges of the import order.** It
    writes "mathematics (`Tactic/` to `Lattice/`), computation (`Tree/` to `Quantum/`)". By level `Tactic/` is
    at 0 and `Lattice/` at 9, `Tree/` at 3 and `Quantum/` at 15: the two ranges overlap in levels 3 to 9, and
    no document of the folder lists the folders of either. `Algo/` is at 14, `Crypto/` at 13, `Cited/` at 16,
    the papers' folders at 17 and 18, `Papers/` at 19. R9 sorts no folder into the README's groups. R9:
    `SAID`, `PLACE`.
47. **The proofs import the statements on explicit programs in 1,368 lines and Mathlib in 1,141.** `P01/` has
    382 of the lines for `proof/QLStatement/`, `Consistency/` 171, `Papers/` 154, `Quantum/` 105. `Machine/`
    (108), `Quantum/` (95) and `Host/` (66) have most of the lines for `proof/Crypto/`, the library on the
    machine. `Papers/` has 86 lines for `PaperDetails/` and 27 for `PaperDefs/`. R9: `OUTSIDE`.

## The statements on explicit programs

48. **The README's table of lines can be made again from the files: all 22 numbers.**
    `proof/QLStatement/README.md` counts 22,322 lines in the main line, 15,148 in lemmas and side claims and
    25,389 in texts, by six folders, and says the lines are "counted without the license headers" and the main
    line "by imports: the files below and all that they import, without the texts". Taking as texts the files
    under `Text/` at the top of `Cited/` and of each paper's folder and under `Base/Routines/` and
    `Base/Tasks/`, as the main line every other file the 44 listed files reach by `import` lines, and as
    lemmas and side claims the rest, the 564 files give each of the 18 numbers by folder, the 4,388 of
    `Base/Tie/` and the three totals. The rule is F3's; the README does not state it, and another could give
    the same numbers. F3: `LINES`, `TIERS`.
49. **A tier is where the imports put a file, not the folder it stands in.** 3 files under `Lemmas/` (399
    lines: `P01/Lemmas/AppendixC/Bits.lean`, `P01/Lemmas/Descent/Oracles.lean`, `P03/Lemmas/Notions.lean`) are
    counted in the main line, because a main file reaches them. 28 files outside `Lemmas/` and `Side/` (1,258
    lines: 24 of `Base/`, 3 of `P01/`, `P04/Model.lean`) are counted with the lemmas and side claims, because
    none does. 12 of the 156 texts (1,125 lines) are reached by no main file. The 12 files of `Base/Tie/Text/`
    (519 lines) are not counted as texts, nor is `P01/Side/RankTwo/Text.lean` (103 lines). The README's first
    item names eight folders of `Base/` and `Base/RealModel` for the main line and not `Base/Tie/`, which has
    4,388 of the 8,263 lines of that folder's main line, as the table says. F3: `COUNTS`.
50. **The README's other counts hold, and one is of lines.** "The 2,502 theorems of `QL/` that are marked
    `PAPER`": 2,502 lines of the files of `proof/QL/` have `-- PAPER`, the pattern of the README's own `grep`;
    F3 counts lines and did not count theorems. `PaperDefs/` has 6,632 lines after the licence headers, 2,224
    of them in `Common/`, and `PaperDetails/` 13,047, each without the root file beside the folder. The 564
    files have 1,618 `import` lines, for `QLStatement` (1,232), `PaperDetails` (151), `PaperDefs` (56),
    `CryptoDefs` (4), Mathlib (173) and Batteries (2), and for nothing else, as the README says. F3: `COUNTS`,
    `IMPORTS`, `OUTSIDE`.
51. **One name of the table of forms is not declared where the table says.** The table "The forms of the
    clause" has 39 rows and 122 names; 121 are the name, or the end of the name, of a declaration in the files
    its column "File" gives. `stopped`, given with `Guest/Clocked`, is not: `Base/Tie/Guest/Clocked.lean` has
    the word on 4 lines, all comments (read by eye), and declarations of that name stand at
    `P01/Text/Two/Stop.lean:113` (`QL.Sampler.stopped`) and `P02/Text/Five.lean:83` (`QL.P02.Five.stopped`). The
    next row of the table gives `P01/Text/Two/Total` for `Sampler.total`, a file beside the first of the two.
    Which the table means F3 does not say. F3: `FORMS`, `NOT_FOUND`.
52. **The statements of this folder are not tied to their proofs by name.** The 44 files the README lists as
    the files of the main theorems declare 895 names, 505 of them `def … : Prop`, and no theorem; no theorem
    of `proof/QL/` has the name of one of the 895. The 385 compared theorems are found by name (1); these are
    not, and F3 does not say which theorem proves which. The folder has 203 theorems of its own, none with
    `sorry`, in a library the lakefile calls "The full statements"; the head of every one of its 564 files
    begins with the word `TRUSTED`. F3: `FILES`, `KINDS`.
53. **The table names 41 of the 86 files of named programs and gives the rest to paper 1 by a phrase.** Five
    rows of the column "Named programs" name 7, 9, 14, 10 and 1 files of `proof/QL/Named/`, each of which
    exists; the row `P01` says "the files not named after another paper", and 45 files directly in the folder
    are named in no other row. 22 more files stand in its folders `Library/` and `Shared/`. F3: `PROGRAMS`.

## The cited works

54. **The folder proves what it uses of 20 cited works in 137 files with 4,018 theorems.** `proof/QL/Cited/`
    has a folder for each of `ALNS20` to `Reg09`: the largest are `LS19` (27 files, 905 theorems), `HBD17`
    (16, 558) and `Reg09` (24, 490), the smallest `GPV08` (1 file, 3 theorems). No file outside `proof/QL/`
    imports one. `proof/QLStatement/Cited/` states them in 35 files: 12 directly in it (1,070 lines), 2 in
    `Lemmas/` (106) and 21 in `Text/` (4,208), the three numbers of the row `Cited` of the README's table of
    lines (48). F4: `FOLDERS`, `FILES`.
55. **Six of the 20 folders are imported by no paper's proofs directly.** `proof/QL/P01/` alone of the four
    imports 5 of the folders (`FIPS204`, `GPV08`, `HBD17`, `LS19`, `PT18`), `P02/` alone 3, `P03/` alone 1,
    `P04/` alone none, and 5 are imported by more than one. `AR05`, `GN08`, `LM09`, `MP12`, `MP13` and `PRS17`
    are imported only by other folders of the 20, by `Named/` or by `Consistency/`. `Reg09` is imported by all
    four and by three of the 20. An import is a line, not a use. F4: `IMPORTS`.
56. **The comments cite 68 works by a key in square brackets, 839 times.** `LM09` (57 times), `LLL82` (56),
    `Reg09` (55) and `HBD17` (52) are written most; 16 keys are written once. 19 of the 20 folders of
    `proof/QL/Cited/` are named with a key the comments write; `FIPS204` is a standard, cited by name. `LLL82`,
    `SSTX09` (29) and `LRR26` (28) are the most written keys with no folder there; `SSTX09` has one at
    `proof/QL/P02/Cited/SSTX09/`. F4: `KEYS`.
57. **Fourteen keys also stand in comments outside brackets, five of them more often than in them.** 383
    times in all: `LS19` 204 times against 3 in brackets, `Reg09` 74 against 55, `BLPRS13` 35 against 31,
    `AKS04` 17 against 3, `AR05` 12 against 3 (the 12 read by eye); `PRS17` 25 against 34. `BHMT02` (9 times)
    and `LS17` (8) are in no bracket at all, so the 68 are not every work the comments cite. F4 counts such a
    word apart and does not call it a citation: it does not tell a work from a namespace of that name. F4:
    `UNBRACKETED`.
58. **One document of the folder writes a key the README gives as the papers', where the Lean files write the
    folder's.** `proof/QLStatement/README.md` lists 13 keys that differ from the papers' bibliographies, among
    them "RS24 = RSD24". The comments write `[RS24` 12 times in 5 files, and no Lean file writes any of the 13
    papers' keys. `docs/departures.md` writes "[RSD24]", in the bullet "Cited subroutines". The other 6
    documents write none of the 13. F4: `ELSEWHERE`, `SAID`.
59. **The README names 4 works "cited in proofs only"; 26 other keys are also written in `proof/QL/` alone.**
    `Ben18`, `DORS08`, `FHL80` and `Neu17` are each written only in files of `proof/QL/` (read by eye: 2, 1, 1
    and 2 times). 26 further keys, `LRR26` (28 times) and `BvH16` (18) the most written, are too. By the
    README's first sentence those are keys of the papers' bibliographies that the statements do not write;
    F4 cannot tell, since the bibliographies are in the PDFs. F4: `COUNTS`, `KEYS`.

## How the proofs are written

Counted from the text of the 4,328 Lean files by rule 2 of `count-tactics.py` (the `proof-posters` plugin,
version 0.5.0): a step is the word that opens it. Nothing was elaborated, and the rule misreads in the ways its
docstring lists.

60. **351,458 tactic steps, in 48,569 of the rule's 90,551 declarations.** 53.6% of the declarations have a
    tactic block, with 7 steps each on average, rounded down. 349,321 steps (99.3%) are under a word some
    family holds; 2,137 are under 1,041 words none does, fields and names among them. The family of the
    proof's skeleton holds 52.8% (`have` 62,256 steps, `exact` 35,299, `obtain` 25,262), simp 12.9%, rewriting
    11.7%, order 9.1% (`omega` 13,113). The rule counts 1,261 more declarations than the reader of the other
    posters (89,290): it also counts `example`, `opaque` and `axiom`, and was not set beside the reader name
    by name. F5: `TOTALS`, `COUNTS`, `TOP`.
61. **The folder declares 73 tactics of its own, and they open 12,090 steps.** 77 declarations with `syntax`,
    `macro` or `elab` whose category is `tactic`, the first of each word in 5 libraries: 56 in `QL`, 12 in
    `Crypto`, 3 in `CryptoConsistency`, 1 each in `CryptoMeta` and `QLMeta`. 57 of the 73 open a step
    somewhere; they are 3.4% of the steps and stand in 14.4% of the declarations with a tactic block. `poly`
    (5,801 steps, the eleventh most used word of the folder) and `logs` (3,068) hold 73.3% of them. 16 open
    no step where the rule looks, which does not say they are unused. F5: `OWN`, `TOP`.
62. **Every `sorry` is the proof of a Challenge theorem, and no search was left in.** The rule finds 385 steps
    of the family trust, all `sorry`: 63, 185 and 137 in the three Challenge files, one in each theorem, as
    many as the configurations name; the token occurs 385 times in the folder and in the code of no other
    file, as R1 found by lines (3). `admit` and `native_decide` are never written, nor are `exact?`, `apply?`,
    `rw?`, `simp?`, `simp_all?`, `aesop?`, `hint` or `show_term`. This is a count of words; what axioms a
    proof rests on is known only from a build. F5: `FINDINGS`, `TOTALS`.
63. **Where the rule and the eye were set beside each other, they differ by one step in 189, and by 13 in 80
    for words that are also names.** The declaration with the most steps, `QL.Pointer.steps_markC`, has 189 by
    the rule and 188 by eye: the rule takes the name `steps_flag`, which opens a continued line of a term, for
    a step. Six others agree (41, 14, 8, 7, 5 and none). A word that is a tactic and also a name is counted
    wherever a step is due: of the 17 steps of `fits`, 10 are the tactic; of the 5 of `entry`, 2; of the 43 of
    `powers`, 42; of the 15 of `push`, 13 are `push Not`. The other words were not read so. F5: `EYE`.
64. **94.1% of the steps are in the library of the proofs, and a quarter in one folder.** `QL` has 331,045
    steps in 3,188 files; `proof/QL/P01`, 590 files, has 90,661 (25.7%), `proof/QL/Quantum` 47,085 (13.3%).
    `Crypto` has 14,259 (4.0%), `CryptoConsistency` 4,417, `QLStatement` 1,058 in 565 files. Four of
    the five libraries the lakefile marks Trusted, `CryptoDefs`, `ConsistencyDefs`, `PaperDefs` and
    `PaperDetails`, hold 178 steps in 49 of their 2,483 declarations: they are definitions with few proofs in
    them. F6: `COUNTS`.
65. **Half of the declarations with a tactic block have fewer than 8 steps; 50 have 64 or more.** 8,816 have
    one step. The three with the most, 189, 165 and 125 steps, are in one file,
    `proof/QL/Host/Heap/Collect.lean`. A long tactic block is a long text; the count says nothing of how hard
    a proof is. F6: `HISTOGRAM`, `LONGEST`.
66. **Half of the 385 compared theorems have a proof with no step.** 192 are written as terms, 48 of the
    machine's 63 among them; the 385 proofs hold 2,096 steps, 0.5% of the folder's. The one with the most is
    `QL.P01.corollary_36_5`, 68 steps. Each of the 385 is, by the rule's naming, a declaration at the file and
    line where the reader finds the theorem that proves it. What a proof names was not followed. F6: `NAMED`.

## What a build showed

The folder was built once at the pin, by hand, and Comparator was run once on that build with the folder's own
script (`PLAN.md`, Phase 6). `tools/lean-refs.py` read both into `diagrams/src/lean-refs.json`; the build of the
posters checks that file against the source and cannot repeat either. One machine, one run each.

67. **A build showed 36 declarations the reader had misread, and none of the folder's.** Set beside the
    compiled constants, 10 instances without a name had been read as named by a binder, 5 names with universe
    parameters with a dot at the end, 1 `class inductive` as a class named `inductive`, and 20 declarations
    after `end B` without the first part of `namespace A.B`. All are faults of this repository's reader, since
    corrected: it finds 89,290 declarations, and each of the 88,905 outside `Challenge/` has the compiled
    constant of its file with its name. R9 and F4: `FOLDERS`; `PLAN.md`, Phase 6a.
68. **Each of the 385 compared theorems reaches three axioms and no other.** `Classical.choice`, `Quot.sound`
    and `propext`, for every one, by a walk of this repository's tool through the type and value of all 282,987
    constants the theorems reach, Mathlib's and Lean's included, and by Lean's `#print axioms` run in the same
    build with the folder's `scripts/PrintAxioms.lean`. They are the three each configuration permits and the
    three the README names. `sorryAx` is not among them. F7: `AXIOMS`, `N_REACHED`.
69. **Each theorem of `Challenge/` has the type of the proved theorem of its name.** The three Challenge files
    compile to 385 constants, all theorems, all with `sorry` for their value; the proofs declare the same 385
    names as theorems, each with the same universe parameters and the same type, up to the names of bound
    variables. The constants a type names were compared by name; that a name means the same in both is
    Comparator's to check. F7: `COMPARED`.
70. **Comparator accepted each of the 3 configurations.** Run with `.github/scripts/comparator-check.sh` of the
    checkout, one configuration a run, with comparator `d03acab154`, lean4export `076e8e5770`, nanoda
    `0da9f98fea` and landrun `811cfff51c`. Each log has the lines "nanoda kernel accepts the solution" and
    "Lean default kernel accepts the solution", once each, and ends "Your solution is okay!". The runs took
    1 minute 53 seconds (63 theorems on the machine), 23 minutes 54 seconds (137 theorems of papers 2 to 4)
    and 26 minutes 48 seconds (185 theorems of paper 1), on 4 cores; the machine's memory in use peaked at
    11.6 GB and 12.5 GB in the last two. The sandbox was not whole: landrun asks the kernel for Landlock
    ABI 9, the machine had 7, and Comparator calls landrun with `--best-effort`, which applies what the kernel
    has. A write outside the allowed paths was refused in a test there. F7: `VERDICTS`, `KERNELS`, `TOOLS`.
71. **The 385 theorems use 74,410 of the 88,905 declarations outside `Challenge/`, and not 14,495.** Used: reached
    from a compared theorem through what each compiled declaration refers to. Of the 14,495, 12,462 are in
    the library `QL` (17.2% of its 72,499), 1,484 in `QLStatement` (18.4% of 8,077), 373 in `Crypto`, 76 of
    the 94 of `QLMeta`, 52 of the 101 of `CryptoMeta`, 26 in `PaperDetails` and 22 in `CryptoConsistency`.
    Every declaration of `PaperDefs`, `CryptoDefs` and `ConsistencyDefs` is used. Not used is not unproved:
    all of it compiled. Why a declaration is not used was not read. F7: `COUNTS`, `BY_LIBRARY`.
72. **No compared theorem uses a declaration of `proof/QL/Consistency`.** 920 declarations in 73 files, none
    reached. More than half are not used in four other folders: `Named` (872 of 1,018), `Extract` (166 of
    189), `Tactic` (65 of 127) and `Witness` (7 of 10). `P01` has the most not used, 3,910 of 18,282. In 2,513
    of the 4,324 files outside `Challenge/` every declaration is used; in 622 files with declarations none
    is. The README gives `proof/QL/` to `lake build`, not to Comparator. F7: `BY_FOLDER`, `TOP`, `FILES`.
73. **The statements of the 385 theorems reach declarations of four libraries and no other.** A walk from the
    types alone reaches 2,230 declarations: all 765 of `PaperDefs`, all 52 of `ConsistencyDefs`, 128 of the
    134 of `CryptoDefs` and 1,285 of the 1,455 of `PaperDetails`; none in `proof/`. They are the four the
    README's sentence "What a reader has to trust" names beside Mathlib. F7: `TRUSTED`, `BY_LIBRARY`.
74. **The type of each of the 322 theorems of the papers is one proposition and nothing else.** As Lean
    compiled it, the type of each is the one name the reader pairs the theorem with from the text
    (finding 2); the 63 theorems on the machine write their statement out. R1; F7: `TIERS`.
75. **The reading of names is nearly a part of what Lean records, where the two were compared.** For the 2,406
    declarations of the four trusted libraries the reader finds 7,959 pairs (the text of B names A) and Lean
    records 13,824 references; 7,896 are both. Of the 63 read and not recorded, 49 are misreadings (a field,
    a bound name, a name after a dot, a constructor, taken for a declaration of the same last name), 12 are
    pairs of definitions in one `mutual` block, which Lean compiles without a reference from one to the
    other, and 2 are names Lean unfolds (`Fam.At` in an ascribed type, `Node` in `inferInstanceAs`). The
    5,928 Lean records besides are references the text does not write by name. The arrows drawn hold: all 52
    of R3, 76 of R4 and 80 of R5 are recorded, with 8, 2 and 0 references that are not arrows; of the 1,174
    pairs behind R6's table 8 are not recorded, all misreadings, and Lean records 792 besides. Outside the
    four libraries the two were not compared. F7: `READ`, `NOT_RECORDED`; R3 to R5: `RECORDED`; R6:
    `NOT_RECORDED`, `N_PAIRS`.
76. **The longest chain of declarations has 117.** From `Crypto.Farkas.Ctx`, which refers to no declaration of
    the folder, to `QL.P03.abstract_exponents`, a theorem of paper 3, each referring to the one before, through
    40 files; `QL.P03.abstract_exponents_detailed` heads a chain as long. 30 of the 40 files are on the
    longest chain of imports (T1, 105 files). At 100 of the 116 steps the source text of the later declaration
    also names the earlier one. A compared theorem reaches between 5 and 29,296 declarations. T2: `PATH`; F7:
    `TIERS`.
77. **19 declarations refer to each other in 8 circles, all of them types.** Each is an inductive type or a
    structure declared with the others of its circle; the largest is `Crypto.Binding`, `Crypto.Callee`,
    `Crypto.Instr` and `Crypto.Prog`, of `CryptoDefs/Foundations.lean`. No definition or theorem is in a
    circle. F7: a check that raises; `lean-refs.json`, `circles`.
78. **The files compile to about three constants for every declaration of the source.** The files outside `Challenge/` compile to
    276,336 constants for their 88,905 declarations: 174,666 theorems, 90,893 definitions, 4,176
    constructors, 3,119 inductive types with as many recursors, and 363 opaque constants. The theorems use
    159,369 of them. F7: `COUNTS`, `KINDS`.

## Not found, because not looked for

Whether any proposition departs from its paper; whether `docs/departures.md` lists every difference; whether an
item of the index is the paper's item of that number; whether a second build or a second run of Comparator, on
another machine or with the sandbox whole, shows the same; whether the reading of names outside the four trusted
libraries is what Lean records; why any of the 14,495 declarations is not used, and whether the reader misses
declarations the build has; what the 350
declarations of paper 1's eight files name one by one, beyond the counts of R6 by file; what the 186 declarations of the machine's 13 files name; whether a theorem of
`Challenge/Machine.lean` says what a textbook says; what a detailed form adds to its statement, text beside
text; what the 1,248 declarations of `PaperDetails/` that are neither a statement nor a theorem define; what a
folder of `proof/QL/` is for, beyond the titles of its files, and any folder from the inside; anything about the
papers beyond R3 to R6, the counts of R1, the index and the list of differences; which theorem of
`proof/QL/` proves which statement of `proof/QLStatement/`; the 520 files of that folder outside the README's
list of 44, one by one; what a form of the clause says in Lean; the README's section on time and memory;
what work a key of F4 stands for, whether it is a key of a paper's bibliography, and where the work is to be
found; what a folder of `proof/QL/Cited/` proves of its work, file by file; what any of the folder's 73 tactics
does, and which of them run others; what a tactic step did; which of the 1,041 words no family holds are
tactics; which attributes are the folder's own; the tactic steps a compared theorem's proof reaches through the
names it writes.
