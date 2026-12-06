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
   not declare. The document calls its lists a selection. R3: `INDEXED`.

## Not found, because not looked for

Whether any proposition departs from its paper; whether any of this survives a build; anything about papers 1
to 3 beyond the counts of R1; anything about `proof/QLStatement/`, the statements on explicit programs.
