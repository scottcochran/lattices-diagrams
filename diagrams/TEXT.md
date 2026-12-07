# Whose words are on a poster

Every sentence on a poster is one of four kinds: quoted from the folder, computed at build time, framing written
here, or an interpretation written here that the build guards. This document says which is which, so that a
reader can tell the folder's words from this repository's. The folder is `lattices/` of
[anthropics/formal-math](https://github.com/anthropics/formal-math) at the pinned commit; `../NOTICE` gives its
licence. Nothing on a poster is quoted from a paper: the papers are not read.

## 1. Quoted from the Lean files

| What | Where it is drawn | How it is marked |
|---|---|---|
| A declaration's text, whole, comments and blank lines left out | R3, R4 and R5, the Lean panel of every card; R1, band 2, the proposition and the Challenge theorem | a white panel in the code face, wrapped; a wrapped line continues four columns in |
| A theorem's statement, and the count of the lines of its proof | R1, band 2, the card "The proof" | the same panel; the line in grey italics is the diagram's |
| The `import` line of a Solution file for the example | R1, band 2 | the same panel, the other lines counted in grey italics |
| A docstring, whole | R3, R4 and R5, every card, in italics | italics; its paragraphs joined |
| A docstring's first paragraph | R1, band 2; R3, R4 and R5, the table of band 3 | italics, or a table cell; abridged at 420 or 230 characters with " …" |
| The paragraphs "What the paper proves" and "What is assumed" of a start file's head | R1, band 1, as bullets; R3, R4 and R5, band 1, whole | bullets under the bold label, abridged with " …" on R1; a card with the pill "quoted" on R3, R4 and R5 |
| The paragraphs "Conventions" and "Where things are" of the head of `PaperDefs/P04.lean`, `P03.lean` and `P02.lean` | R3, R4 and R5, band 1 | cards with the pill "quoted" |
| The headings of `PaperDefs/P04.lean`, `P03.lean` and `P02.lean` | R3, R4 and R5: the table of band 1, the legend, a statement's pill | as written |
| Four paragraphs of the head of `PaperDefs/P01.lean`, whole: "What the paper proves" with its six items, "What is assumed", "How to read", "Where things are" | R6, band 1 | cards with the pill "quoted": the paragraph in italics, the items as bullets; "What is assumed" in the first card's foot after its bold label |
| The title and the opening paragraph of the head of each of the nine files `PaperDefs/P01.lean` and `PaperDefs/P01/*.lean` | R6, band 2, a card's line in italics | italics, the title first; whole |
| A docstring's first paragraph, for each of the 81 statements of paper 1 | R6, band 3, the fifth column | a table cell; abridged at 420 characters with " …" |
| The headings of the six files of `PaperDefs/P01/` that have statements | R6, band 3, the third column | as written, a heading of level 3 after " · " |
| The comment at the head of a Solution file | R1, band 2, in italics; T1, card 104 | italics |
| A file's title, the `# ` line of its head comment, whole | T1, the title of a card | the card's title; a file with no title has its path there, in the code face |
| The first paragraph of a file's head | T1, a card's line in italics | italics; abridged at 200 characters with " …" |

Markdown emphasis is dropped and line breaks become spaces. Nothing else is changed.
| The comment at the head of each of the two root files `CryptoDefs.lean` and `ConsistencyDefs.lean`, whole | R7, band 1, the card "The lakefile's comments" | a card with the pill "quoted", after the file's name and "the library's root file:" |
| The title of `Challenge/Machine.lean` and the first paragraph of its head; the head of `Solution/Machine.lean`, whole | R7, band 1, the fourth card | a card with the pill "quoted"; the title in quotation marks; the bullet "The diagram's own" is the diagram's |
| The title, where a file has one, and the opening paragraph of the comment at the head of each of the 14 files | R7, band 2, a card's line in italics | italics; whole |
| Every heading of the 13 files of `CryptoDefs/` and `ConsistencyDefs/` | R7, band 3, the first column | as written, a heading under another after " · "; a cell in parentheses is the diagram's |
| The 5 headings of level 2 of `Challenge/Machine.lean`, its headings of level 3, and the sentence the file writes after a heading | R7, band 4, a group's line and the third column | the heading as written; the sentence in quotation marks |
| A docstring's first paragraphs, for each of the 63 theorems of `Challenge/Machine.lean` | R7, band 4, the fourth column | a table cell; abridged at 420 characters with " …" |
| The comment at the head of each of the four start files `PaperDetails/P01.lean` to `P04.lean`: the title where it has one, and every paragraph | R8, band 1, four cards | cards with the pill "quoted": the title and first paragraph in italics, the other paragraphs and items as bullets |
| Every heading of level 2 that a further statement stands under, in the 11 files that hold them | R8, band 2, the fifth column of the right table; band 3, the third column | as written; "(no heading)" is the diagram's |
| A docstring's first paragraph, for each of the 190 further statements | R8, band 3, the fifth column | a table cell; abridged at 400 characters with " …" |
| The title of a file of `proof/QL/`: for each folder, of the three files that the most files of other folders import | R9, band 2, a card's last bullet | in quotation marks, after the file's name and the number of files |
| The comment of the root file `proof/QL.lean`, whole but for the licence | R9, band 1, the second card | a card with the pill "quoted" |
| The titles of the first three files, by path, of each of the 20 folders of `proof/QL/Cited/` | F4, band 2, a card's second bullet | in quotation marks, each before its file's name |
| The first paragraph of the comment at the head of each of the 35 files of `proof/QLStatement/Cited/` | F4, band 3, the last column | a table cell; abridged at 430 characters with " …" |
| The first paragraph of the comment at the head of each of the 44 files `proof/QLStatement/README.md` lists as the files of the main theorems | F3, band 3, the last column | a table cell; abridged at 520 characters with " …" |
| The signature of each of the 117 declarations of the chain, as the source writes it | T2, the Lean panel of every card | a white panel in the code face, wrapped; a long one is cut, and the line in grey italics that counts the lines left out is the diagram's |
| A docstring's first paragraph, for each declaration of the chain that has one | T2, a card's line in italics | italics; abridged at 420 characters with " …"; "The source gives this declaration no docstring." is the diagram's |

## 2. Quoted from the documents

| What | From | Where |
|---|---|---|
| A paper's title, start file and file name | `README.md`, the table "The papers" | R1, band 1; R3, R4, R5 and R6, the subtitle, in quotation marks |
| The numbers of main and further statements | the same table, and "What is formalized" | R1, band 3, the columns headed "README" |
| Three paragraphs of "How to check it" | `README.md` | R1, band 4, cards with the pill "quoted" |
| The first paragraph of "Not formalized, or formalized weaker than printed" | `README.md` | R3, R4 and R5, band 1, the card "Conventions", after the words "The README"; R6, band 1, the card "How to read", after the same words |
| The line on a folder | `README.md`, the table "How the files are laid out" | R2, a card's first bullet and the header of band 3, in quotation marks |
| The comment above a library's table, whole | `lakefile.toml` | R2, a card's line in italics; the pill takes its first word where that is "Trusted" or "Untrusted" |
| A configuration, as its JSON reads, the list of names cut | `comparator-papers2to4.json` | R1, band 2, a code panel |
| The heading a Challenge theorem stands under | `Challenge/*.lean` | R1, the tables' headers; R3, R4 and R5, a statement's bullet, in quotation marks |
| The printed numbers a declaration is listed under | `docs/INDEX.md` | R3, R4 and R5, a card's footer, after "Index"; R6, band 3, the column "Index" |
| The three bullets on paper 4, the four on paper 3, the two on paper 2, the five on paper 1 | `docs/departures.md` | R3, R4 and R5, band 3, and R6, band 4, a card titled "… quoted" |
| The row of "What is formalized" on the machine, and the rows of "How the files are laid out" on `CryptoDefs/`, `ConsistencyDefs/`, `proof/Crypto/` and `proof/CryptoConsistency/` | `README.md` | R7, band 1, the card "The README" |
| The comment above the table of each of the libraries `CryptoDefs`, `ConsistencyDefs`, `Crypto` and `CryptoConsistency` | `lakefile.toml` | R7, band 1, the card "The lakefile's comments" |
| The paragraph of "The machine", whole, and the bullet "Time." of "In all papers" | `docs/departures.md` | R7, band 1, the third card, the paragraph in italics |
| The row of "What is formalized" on `PaperDetails/`, and its row of "How the files are laid out" | `README.md` | R8, band 1, the first card |
| The comment above the table of the library `PaperDetails` | `lakefile.toml` | R8, band 1, the first card, after "The lakefile"; its first word, in quotation marks, in the header of band 2 |
| The printed numbers a further statement is listed under | `docs/INDEX.md` | R8, band 3, the column "Index"; band 4, the last column |
| The row of "How the files are laid out" on `proof/QL/`, and the row of "What is formalized" that names it | `README.md` | R9, band 1, the first card |
| The comment above the table of the library `QL` | `lakefile.toml` | R9, band 1, the second card; the subtitle, in quotation marks |
| The first paragraph; the three items of "Three tiers", each whole; the paragraph "A statement on an algorithm has two parts"; the paragraph above the table of "Lines" | `proof/QLStatement/README.md` | F3, band 1, five cards with the pill "quoted", the text in italics, the paragraph of "Lines" as a bullet after its section's name |
| The row of "What is formalized" that names `proof/QLStatement/`, and the row of "How the files are laid out" on it | `README.md` | F3, band 1, the first card |
| The comment above the table of the library `QLStatement` | `lakefile.toml` | F3, band 1, the first card; the subtitle, in quotation marks |
| Every cell of the table of "Lines": the folders, the numbers and the named programs | `proof/QLStatement/README.md` | F3, band 2, the columns headed "the README" and "the README's column, whole"; the first column of each table |
| Two sentences of "Lines" on how it counts, and five clauses of the README with a number or a list of libraries | `proof/QLStatement/README.md` | F3, the header of band 2 and the first column of the table "The README says", in quotation marks |
| Every row of the table of "The forms of the clause": the names, the column "File", and the column "What it says", whole | `proof/QLStatement/README.md` | F3, band 4, the first, second and last columns; a name is linked to the declaration found for it |
| "The proofs are in `QL/`" | `proof/QLStatement/README.md` | F3, the header of band 3, in quotation marks |
| The section "Keys of cited works", whole; its differences and its works cited in proofs only, key by key | `proof/QLStatement/README.md` | F4, band 1, a card with the pill "quoted"; band 4, the last column, in quotation marks |
| The bullet "Cited subroutines", whole | `docs/departures.md` | F4, band 1, a card with the pill "quoted" |
| One sentence of the third item of "Three tiers", on `Base/Routines` and `Base/Tasks` | `proof/QLStatement/README.md` | F4, band 1, the second card's bullet |
| "are those of the papers' bibliographies" | `proof/QLStatement/README.md` | F4, the subtitle, in quotation marks |
| Every bullet, whole, and the paragraphs of "The machine" and "Not formalized" | `docs/departures.md` | F1, a card each with the pill "quoted", the text in italics; a bullet of "In all papers" has its bold first word as the card's title |
| The paragraph of "Not formalized, or formalized weaker than printed" | `README.md` | F1, band 3, a card with the pill "quoted" |
| A paper's title | `README.md`, the table "The papers" | F1, band 2, the line above a paper's row |
| The document's opening paragraph | `docs/INDEX.md` | F2, band 1, in quotation marks after "quoted:" |
| An item's label ("Lemma 3.2"), and the words after "not stated" | `docs/INDEX.md` | F2, band 2, the first cell of a row; F1, the bold word that opens a line under a bullet |
| A declaration's name as the document lists it | `docs/INDEX.md` | F2, band 2, the second cell, in the code face, linked to the declaration's line |
| The line on `scripts/PrintAxioms.lean` | `README.md`, the table "How the files are laid out" | T1, the subtitle and band 2, in quotation marks |
| The words "How to check it" and "the fuller check"; the sentence "What a reader has to trust", whole; the words of the fourth row of "What is formalized" | `README.md` | F7, the headers of bands 1, 2 and 3, in quotation marks |
| The last line of each of Comparator's three logs, and the two lines on the kernels | the logs of the run of Comparator, by way of `src/lean-refs.json`; they are not in the folder | F7, band 1, the last column of the first table and the card "Reading the counts", in quotation marks |

## 3. Computed

Numbers and lists filled into a sentence at build time. The wording is this repository's; the data is the
files'.

- Counts of files, lines, lines of code, declarations by keyword, `import` lines, compared theorems.
- Every cell of R1's two tables that is not headed "README", and every number of "What the reader of this
  diagram checks".
- On R2: every number of a card's bullets and footer, the whole table of imports, both tables of folders, and
  the card "The lakefile's comments, beside the import lines".
- On R3, R4 and R5: the table of headings, the table of names of other files, the footer of every card (file and line,
  "Names of"), the chain under a statement (the Challenge theorem, its number among the configuration's, the
  proof's file, line and length), every arrow, and the table of further statements but for its docstring column.
- On R6: every bullet of a file's card (declarations by keyword, lines, headings, imports, names, further
  statements), every arrow, the table of band 3 but for its docstring column, the table of names of band 4, and
  in the header of band 3 the order of the files, the counts by heading, the statements with no printed number
  and the folders of the proofs.
- On R7: every bullet of a file's card (declarations by keyword, lines, headings, imports, names), every arrow,
  the columns of band 3 but for its headings, the columns of band 4 but for its headings and docstrings (the
  line and number of a theorem, the counts of names by file, the line of the proof), and the table of band 5.
- On R8: both tables of band 2, the table of band 3 but for its headings and docstrings, the table of band 4,
  and the first two bullets of "Read: this diagram".
- On R9: every bullet of a card but the titles in quotation marks, the pill "level n", and the whole table of
  band 3.
- On F5 and F6: every count of steps, declarations and files, every share, every bar, and the lists of words,
  libraries, folders, declarations and theorems. They are read from `src/lean-tactics.json`, which is counted
  from the source; the proposition a theorem of F6's last table states is the reader's.
- On F4: every bullet of a folder's card but the titles; the table of band 3 but for its last column; the
  tables of band 4 but for the README's note; the counts of the header of each band.
- On F3: every column headed "counted" and the whole table of where the rule and the README part, in band 2;
  the table of band 3 but for its last column; in band 4 the files the reader takes and the column "Found".
  A line is a line of a file after its licence header.
- The colour of a card: on R1 the paper or the library, on R2 the library (`PAPER_ACCENT`, `LIB_ACCENT` in
  `src/lat.py`), on R3, R4 and R5 the heading of the file (`SECTIONS`), on R6 the file (`ACCENT` in its
  module), on R7 the library of the file (`LIB_ACCENT`) and, in band 4, the heading of level 2. The hues carry no meaning.
- The file and line at the foot of a card, and the link to it.
- On F1: every line under a bullet's text (the items, the compared propositions and other declarations, the
  counts of names; for a folder or file, its files, declarations and lines of code), and the foot of a card
  (the section and the bullet's number in it).
- On F2: every cell of the three tables of band 1 and of the table of band 3, the four marks of a row of band 2
  and its colour (the first place that has a file for the item), and every number of the two cards headed
  "Read".
- On T1: the chain itself, a card's pill (its place on the chain) and foot (path, declarations by keyword, lines
  of code, imports and importers), the colour (the folder, in the chain's order; `CYCLE`), the table of band 2
  and every number of "Reading the chain".
- On T2: a card's pill (its place on the chain and the keyword) and foot (file and line), the colour (the
  folder of the file, in the chain's order; `CYCLE`), the table of band 2 and every number of "Reading the
  chain". The chain itself is not computed by the build: it is read from `src/lean-refs.json` and compared
  with `PATH`.
- On F7: every cell of every table. The numbers are read from `src/lean-refs.json`, which a tool of this
  repository computed from a build; the build of the posters compares them with the diagram's records and
  computes the sums, the shares, the medians and the comparison of band 4 from the file and the source.
- On R3, R4, R5 and R6: the numbers of the sentence "Against a build" in a band's header, from the graph of
  `src/lean-refs.json` and the reading of the text.

## 4. Written for this repository

Framing: titles, subtitles, band headings and the paragraph under each, legends, the "Sources" and "State drawn"
lines, and the caveats that no Lean was built, that Comparator was not run, and that the papers are not read.

On F5, the first sentence of a family's card, after "The grouping says", is the sentence of
`tools/tactic-families.toml` for the family: the `proof-posters` plugin's for 12 of the 13 families, this
repository's for `own`. It is neither the folder's words nor a fact about Lean.

Interpretations, each computed or behind a check that fails the build when the data stops supporting it:

| Poster | Sentence | What guards it |
|---|---|---|
| R1 | the subtitle and band 2: every name runs through a chain of five files | `EXPECTED` for the example; the reader's checks for all 385 |
| R1 | "What the reader of this diagram checks": one proposition, one theorem, the proof names the proposition | raised by `lat._read_compared`; `WHERE`; a computed count that must equal the papers' theorems |
| R1 | "The words": `sorry` only in `Challenge/`, no `axiom` | `N_SORRY`, `N_AXIOM` |
| R1 | "Read: this diagram": the README's counts are the files' | `COUNTS`, `CONFIGS`, `SAID` |
| R2 | the subtitle: 5 libraries hold definitions and statements | computed from the lakefile's comments |
| R2 | "The lakefile's comments, beside the import lines": the same, or what is beyond the comment | `BEYOND`, `IMPORTS`, `OUTSIDE` |
| R2 | "Trusted and not": no Trusted library imports one that is not | computed; the sentence names the pairs if there are any |
| R2 | "Files no file imports", "The longest chain of imports" | `N_UNIMPORTED`, `N_CHAIN`, `UNOWNED` |
| R3 | band 1: the file's eight statements are the README's 8 main statements, 6 and 2 by the file's headings | `STATED`, and a check against the Challenge file |
| R3 | band 2: no statement names another; how many arrows of each kind | `EXPECTED`; a check that no arrow leaves a statement |
| R3 | band 2: six declarations take `x : Parameters` from a `variable` line, so no arrow runs to them | computed from the `variable` lines in force |
| R3 | "Read: the last three rows": the statements fall into three groups by the notions they name | `EXPECTED`; the wording is a reading of it, and says so |
| R3 | "Read: this diagram" | every clause is one of the checks above; `N_UNNAMED` |
| R4 | band 1: the file's 19 statements are the README's 19 main statements, 8 and 11 by the file's headings | `STATED`, `AMONG`, and a check against the Challenge file |
| R4 | band 2: no statement names another; how many arrows of each kind | `EXPECTED`; a check that no arrow leaves a statement |
| R4 | band 2: `A.FindsInLinearTime` is read as `TwoForms.FindsInLinearTime` where the text binds `A : TwoForms`; the text of `AttacksLWE` names `Common.AttacksLWE` of another file, not itself | a check that the arrow from `TwoForms.FindsInLinearTime` to `Theorem_A`, and the name `QL.Common.AttacksLWE` of `PaperDefs/Common/Circuits` in the card's text, are what the reader gives |
| R4 | "Read: the arrows into the statements": four statements name `AttacksLWE` and `SolvesByCalls` alone; `Theorem_20_1` names them and four more; `Theorem_A` names seven, the most; two statements name no declaration of the file; the notions named by most statements | computed from `EXPECTED`; the build fails if `Theorem_20_1` comes to name the most or loses the two, or a statement names nothing at all. That the placing follows "distinguishers, attacks by coherent calls, Section 21" is a reading, and says so |
| R4 | "Read: this diagram" | every clause is one of the checks above |
| R5 | the subtitle, band 1 and band 2: the file's 23 statements are 23 of the README's 24 main statements, 8 and 15 by the file's headings; the 24th is `QL.StandardGatesExist` of `PaperDefs/Common/Circuits.lean`, whose text names nothing of the file | `STATED`, `AMONG`, `ELSEWHERE`, and a check against the Challenge file |
| R5 | band 2: no statement names another; how many arrows of each kind | `EXPECTED`; a check that no arrow leaves a statement |
| R5 | band 2: `QL.Euclid.IsSmooth` has its whole name because the file declares it under `_root_`, and `smoothTerm` writes it `Euclid.IsSmooth`; `AttacksLWE` in three cards is a declaration of another file | `PLACE` has the whole name; a check that the arrow to `smoothTerm` and the three names of `PaperDefs/Common/Circuits` are what the reader gives |
| R5 | "Read: the arrows into the statements": 13 statements reach `SolvesWith` and 6 `SolvesWithCircuit` by a chain of arrows, 1 both and 5 neither; three name `TheoremCWith`, and `Theorem_C` is `∃ C, TheoremCWith C`; one names no declaration of the file, and none of the folder that the reader finds | computed from `EXPECTED`, the file's text and the names of other files; the build fails if the two notions leave their heading, if `Theorem_C` has other text, or if no statement reaches both or neither. The grouping in the last paragraph is a reading, and says so |
| R5 | "Read: this diagram" | every clause is one of the checks above |
| R6 | the subtitle: the start file declares nothing; the statements are in six of the eight files of `PaperDefs/P01/`, and two hold definitions alone; the eight declare 350 names | `COUNTS`, `STATED` |
| R6 | band 2: `P01.lean` imports five of the eight and reaches the other three through them; `Cases.lean` imports none of the other eight, and its head says that it reads the machine and Mathlib only | `EXPECTED`; the last clause is drawn only while the head has those words |
| R6 | band 3: the Challenge file takes the files in this order and, within each but `Cases.lean`, the file's own order; no statement names another | `STATED`; computed from the files' order; a check that raises on a name between statements |
| R6 | band 3: 57 of the 81 stand under a heading that begins "Main theorems" and 24 under "Further theorems", and the README counts both as main | `SECTIONS`, `COUNTS` against the README's number |
| R6 | band 3: the index lists 65 under a printed number; which 16 it does not; the folders of the proving theorems | `INDEXED`; the names and the folders are computed |
| R6 | band 4: a file can name a declaration of a file it does not import itself | `NAMED` beside `EXPECTED` |
| R6 | "Read: this diagram" | every clause is one of the checks above |
| R7 | the subtitle: 7 files with 134 declarations and 6 with 52, none a theorem; 63 theorems, each with `sorry`, the theorems of the same names in 5 files | `PLACE`, `COUNTS`, `KINDS`, `WHERE`; a check that every declaration of `Challenge/Machine.lean` is a compared theorem |
| R7 | band 2: `Machine.lean` imports six of the 13 and reaches the other seven through them; no file of `CryptoDefs/` imports one of `ConsistencyDefs/`; the root files import their folders, declare nothing and are imported by no file | `EXPECTED`; computed from it; a check that raises |
| R7 | a card: "none of its declarations is written in the text of a theorem; it is used through the files that import it", on `Blocks.lean` and `Probability.lean` | `NAMED`, which has neither file; "used" is the `import` lines, not a reading of what a definition names |
| R7 | band 3: the headings of `CryptoDefs/` are sentences that say what the machine has and what it leaves out | the diagram's reading of the headings it quotes beside the sentence; not checked |
| R7 | band 4: the theorems under one heading of level 2 are proved in one file, a different file for each; every theorem names a declaration of the 13 files and none of another file of the folder | `WHERE`; a check that raises |
| R7 | band 4: each name counted is a declaration the theorem writes; a count can be short; 29 of the 63 write a name after a dot that follows no name | read by eye on 2026.12.06, not checked by the build; `N_DOTTED` |
| R7 | band 5: 55 of the 186 declarations are written in the text of a theorem; the others are reached, if at all, through the definitions that are | computed from the names under `NAMED`; the second clause is not followed or checked |
| R7 | "Read: this diagram" | every clause is one of the checks above, or says what was read by eye |
| R8 | the subtitle: 190 further statements beside 132 main ones; 170 files with 1,455 declarations, 11 of them with the statements; 54 named `_detailed`, 53 with a main statement of the name before the ending | `COUNTS`, `FOLDERS`, `FILES`, `UNPAIRED`; the README's two counts |
| R8 | band 2: the lakefile calls the library "Trusted", and 17 of its declarations are theorems, each with its proof in place and none with `sorry` | `KINDS`; a check that raises on `sorry`; "with its proof in place" is that the text has no `sorry`, not that the proof is accepted |
| R8 | band 2: the Challenge files take the statements file by file in this order and, within a file, in the file's order | a check that raises |
| R8 | band 3: the index lists 175 of the 190; one further statement names another, and none names a main statement of its paper | `INDEXED`; a check that raises, on the reader's names, not read by eye |
| R8 | band 4: 53 of the 54 have a statement `X`; the other is listed in the index with `Proposition_23_1a`; no detailed form names its statement | `UNPAIRED`; computed from the index; a check that raises, on the reader's names |
| R8 | "Read: this diagram": how many detailed forms have more lines than their statement, fewer, as many; which are one line that names one declaration; how many pairs the index lists under one item; the names summed | computed from the pairs; `NAMED` |
| R8 | band 4: "each is written out again, or in one line through another definition" | the diagram's reading of the two columns of lines and the six one-line forms; not checked beyond them |
| R9 | the subtitle: 3,187 files in 36 folders with 72,499 declarations, 60,394 of them theorems; the compared theorems in two folders; 388 pairs of folders and 8,697 lines | `FOLDERS`, `WHERE`, `IMPORTS`; a theorem is the keyword `theorem` or `lemma` in the text |
| R9 | band 1: the README names 9 of the 36 folders and writes "one folder for each paper", taken for `P01/` to `P04/`; no document describes the other 23 | computed from the code runs of `SAID`; a check that the four folders exist; the last clause is of the documents the reader reads, the README, the lakefile and `docs/` |
| R9 | band 2: a folder's level, and that `Minimal/` and `P01/` share one | `PLACE`, `CYCLE` |
| R9 | band 3: every number off the diagonal is to its left but for the two folders of the cycle, with 25 lines one way and 1 the other | a check that raises; `IMPORTS` |
| R9 | "Read: this diagram": the lowest and the highest folders, the folders most imported and importing most, the largest; the levels of the folders the README names; the lines for `proof/QLStatement/` and Mathlib | computed from `PLACE`, `IMPORTS`, `FOLDERS`, `OUTSIDE` |
| F3 | the subtitle: 564 files with 8,077 declarations, a root file that imports and declares nothing, the three totals | `KINDS`, `LINES`; a check that raises |
| F3 | band 2: "With this rule every number of the table is the README's"; the rule itself (a text, the main line, lemmas and side claims) | `LINES`, compared with the README's cells and with the files; the rule is the diagram's reading of two sentences of the README, with three choices of its own, and the poster says so |
| F3 | band 2: "a line is counted, not a theorem"; "the root file is not one of them"; "and of nothing else" | computed; `COUNTS`, `IMPORTS`, `OUTSIDE`, and a check that raises |
| F3 | band 3: the 44 reach 375 of the 564 files; each of the 564 heads begins `TRUSTED`; 895 declarations, 505 of them definitions `: Prop`; 203 theorems, none in these files and none with `sorry`; no theorem of `proof/QL/` has the name of one of these definitions | computed; `FILES`, `KINDS`; four checks that raise. "which is how this folder writes a statement" is the diagram's reading and is not checked |
| F3 | band 4: how a path is read; 121 of 122 names found; `stopped` stands in comments of the file given and is declared in two other files | `FORMS`, `NOT_FOUND`; a check that raises; read against `Base/Tie/Guest/Clocked.lean` by eye |
| F3 | the two cards headed "Read" | `LINES`, `COUNTS`, `FORMS`; the lists of what is checked and not are the diagram's |
| F4 | the subtitle: 20 folders with 137 files, 4,770 declarations and 4,018 theorems; 35 files; 68 keys, 839 times; 13 differences and 4 works | `FOLDERS`, `FILES`, `KEYS`, `COUNTS` |
| F4 | "How a citation is read": 19 of the 20 names are keys the comments write, and `FIPS204` is not of the shape of a key | computed from `FOLDERS` and `KEYS` |
| F4 | band 2: how many folders one paper's folder imports, more than one, none | computed from `IMPORTS` |
| F4 | band 3: 107 `import` lines name one of the 35 files; how many files each paper's statements import; the three groups have the lines of the README's row `Cited` | computed; a check that raises |
| F4 | band 4: 14 keys are also written outside brackets, 383 times, `LS19` 204 times against 3; `BHMT02` and `LS17` stand in no bracket; `P01` to `P04` are not counted | `UNBRACKETED`; a check that raises |
| F4 | band 4: 19 keys have a folder; the three most written without one; 16 keys written once; each of the 13 is written, and no Lean file writes a papers' key; `docs/departures.md` writes `RSD24` where the Lean files write `RS24`; the 4 are written in `proof/QL/` alone, and so are 26 other keys | computed; `ELSEWHERE`; three checks that raise |
| F4 | band 4: "by its first sentence they would be keys of the papers' bibliographies, which the diagram cannot check" | the diagram's reading of the README's first sentence; not checked |
| F5 | "The source in numbers": the declaration with the most steps has 189 by the rule and 188 by eye; five theorems where the two agree | `EYE`; the 188 and the agreement are the eye's, recorded when the diagram was written |
| F5 | band 5, "Read with care": 73 words in 77 declarations, 57 of which open a step; of the steps of `fits`, `entry`, `powers` and `push`, 10, 2, 42 and 13 are the tactic | `OWN`; `EYE` for the four totals, the eye for the four parts |
| F5 | "What was found": every `sorry` is the proof of a theorem of a Challenge file; no search was left in | `FINDINGS`, `TOTALS`; checks that the three files have as many theorems and that the code of no other file holds the word |
| F6 | the subtitle and "The folder in numbers": where the steps are | `COUNTS`; every number is computed |
| F6 | "Read with care": a compared theorem is short as text; 192 of the 385 have no step | `NAMED`; computed from it |
| F1 | the subtitle: 20 bullets in 5 sections and 2 sections of one paragraph | `SECTIONS` |
| F1 | a line under a bullet: "…`_detailed`: N compared propositions of paper n have a name that ends so, all in `PaperDetails`" | `N_DETAILED`, and a check that raises on one elsewhere |
| F1 | "Not formalized": the two remarks are marked "not stated" by the index, and the index marks others so | `NOT_FORMALIZED`; the others are computed and named |
| F1 | "Read: this diagram" | `SECTIONS`, `CODE`, `REFERS`, `NOT_FORMALIZED` |
| F2 | "Read: the counts": every file exists, every name is declared where the document says | raised by `Proof.index`; `N_NAMES`, `FILES` |
| F2 | band 3: how many compared propositions the document lists, and what the unlisted are named | `LISTED`; the counts by name and namespace are computed |
| T1 | the subtitle and "Reading the chain": no chain is longer, where it ties, where it ends, that it enters no folder twice | `PATH`; the rest computed, three clauses behind a check that raises |
| T2 | the subtitle and "Reading the chain": no chain from a compared theorem is longer; at 100 of the 116 steps the text also names the earlier declaration; 30 of its 40 files are on T1's chain | `PATH`, against the chain of `src/lean-refs.json`; that it is the longest is the tool's reading of the build, and `read_refs` checks only that no theorem's recorded chain is longer; the other two computed from the source and from T1's `PATH` |
| F7 | the subtitle and "Reading the counts": every compared theorem reaches the three axioms and no other, by the tool's walk and by `#print axioms`; no theorem rests on a `sorry`; each theorem of `Challenge/` has the type of its namesake | `AXIOMS`, `N_REACHED`, `COMPARED`; a check that raises if `sorryAx` is among the axioms or a configuration permits others |
| F7 | "Reading the counts", on Comparator: each log has the two lines on the kernels and ends "Your solution is okay!"; what that says is given "by the README" | `VERDICTS`, `KERNELS`, `TOOLS`; the sentence on what an accepted run says is the README's claim, quoted in R1, not this repository's |
| F7 | "Not used is not unproved"; "Reading the table": most of `proof/QL` is used, none of `Consistency`, more than half not in four folders | `COUNTS`, `BY_FOLDER`; the folders named are computed from it |
| F7 | "Reading the tables": the statements reach declarations of the four trusted libraries alone; the type of 322 theorems is one proposition; circles are inductive types and structures | `TRUSTED`, `BY_LIBRARY`, `TIERS`; checks that raise |
| F7 | band 4, "Reading the comparison": 49 misreadings, 12 in `mutual` blocks, 2 unfolded | `NOT_RECORDED`; the 12 computed from the files, the other reasons the eye's, recorded when the diagram was written (2026.12.07) |
| R3, R4, R5 | "Against a build": every arrow is a reference Lean records; so many references are not arrows | `EXPECTED`, `RECORDED`, compared with the graph of `src/lean-refs.json` both ways |
| R6 | "Against a build": of the pairs the text gives, 8 are not recorded and are misreadings; Lean records 792 besides | `NOT_RECORDED`, `N_PAIRS`; that the 8 are misreadings is the eye's (2026.12.07) |
| R1 | the type of every paper theorem is its proposition and nothing else, as Lean compiled it | computed from `src/lean-refs.json` against the reader's pairing; raised |

## 5. Relations the source does not state

- **An arrow on R3, R4 or R5**, and the arrow from the proposition to the proof on R1, is inferred: the text of one
  declaration, after its own name, holds an identifier that `Proof.resolve` (`src/lat.py`) reads as the other.
  It looks under the namespaces around the declaration and under the declaration's own name, then under the
  namespaces it opens; a name `v.f` it reads as `T.f` where the text or a `variable` line binds `v : T`, in
  brackets or after a binder such as `∃ A : TwoForms,`; where nothing binds a lower-case `v`, as `N.f` if exactly one visible
  namespace `N` that ends in a capitalised name has an `f`. Lean's own resolution is not run. The pairs are
  recorded in `EXPECTED`, and R3's 52, R4's 76 and R5's 80 were read against the files by eye on 2026.12.06. A
  notation is not read: `uniformLaw` stands for a name of Mathlib and is no declaration.
- **An arrow on T2, and a reference on F7**, is what Lean compiled, as `tools/lean-refs.lean` read it from a
  build: B refers to A when the type or the value of B's constant holds A's constant, or holds a constant no
  declaration of the source is joined to (a proof Lean took out of a definition, an equation lemma, a
  constructor, a projection) from which such references lead to A. A declaration of the source is joined to
  the constant of its file with its name. "Used" is reached from the 385 compared theorems by those references,
  from an inductive type to its constructors, and from a constructor or recursor to its type; "stated with" is
  reached from the types of the 385 alone. These words are this repository's, and so is the walk: Lean has no
  such list. A reference says that the compiled term names a constant, not where the source writes it.
- **The reasons of F7's last table** ("Why, by eye") are the diagram's reading of the source line: a field, a
  bound name, a name after a dot, a constructor, a name Lean unfolds. "One `mutual` block" alone is computed.
- **A name is not read** where the text alone does not say what it means: a name that stands alone where the
  text of the declaration, or a `variable` line in force, binds it as a variable (`(P : Prog Ω Ξ)`, `∀ x,`,
  `fun r =>`, `{x | …}`); the name of a field or argument before `:=` (`{ time := T }`, `(k := 2)`); a name
  after a dot that follows no name (`.empty`, `(C n).size`), which Lean resolves from a type; and `v.f` where
  the text binds `v` without a type (`let L := …`, `fun r =>`). The reader therefore gives fewer names than
  Lean would: `semistable.InNP` in `QL.P01.Corollary_24_9`, where `semistable` is bound by `let`, is not read
  as `QL.Promise.InNP` (`../FINDINGS.md`, 37 and 38).
- **An arrow on R6 or R7** is an `import` line and is stated in the file. **The counts of names in R7's bands
  3 to 5** are inferred by the same reading, for the 63 theorems of `Challenge/Machine.lean`; they are recorded
  in `NAMED` and were read against the file by eye on 2026.12.06, theorem by theorem. A name is not followed
  into the definition it names.
- **A pair on R8** is inferred from the names: `X_detailed` beside the main statement `X` of the same paper.
  The head of `PaperDetails/P02.lean` states the rule for paper 2 ("A statement `X_detailed` refines the
  statement `X` of `PaperDefs/P02`"); for papers 1, 3 and 4 the pairing is by name alone. **The counts of names
  in R8's band 4** are inferred by the same reading of identifiers as R6's, recorded in `NAMED`, and were not
  read against the files by eye. That a detailed form implies or refines its statement is not checked.
- **The counts of names in R6's band 4** are
  inferred, by the same reading of identifiers, for every declaration of the eight files; they are recorded in
  `NAMED` and were not read against the files by eye. A name is counted once for a file however many of its
  declarations write it, and only where the declaration it is read as is in a file the namer imports, directly
  or through other files.
- **The other arrows of R1's chain** are of four kinds, each stated in the files: the Challenge theorem writes
  the proposition as `_root_.P`; the configuration lists the theorem's name and names the Challenge and Solution
  modules; the Solution file has an `import` line for the proof's file.
- **A statement's tier** (main, further, on the machine) is the heading its Challenge theorem stands under, and
  for the machine the Challenge file. The README gives counts by tier, not the names.
- **The proof of a compared name** is the one declaration of that full name outside `Challenge/`. Comparator's
  own pairing, by the configuration's modules, is not run.
- **What a lakefile comment "says a library imports"** is read by a pattern: "It imports A and B." or "that
  import A alone". A comment in other words is read as saying nothing, and its library has no row in `BEYOND`.
- **Which item a bullet of `docs/departures.md` is about** (F1) is inferred from its text: a number with a dot
  in it, or a capital letter after "Theorem" or "Theorems", not after "Section", is looked up among the labels
  of the paper's items in `docs/INDEX.md`, and must be the number of exactly one. The pairs are recorded in
  `REFERS`. The document itself links no bullet to a declaration.
- **What a code run of `docs/departures.md` names** (F1) is recorded by hand in `CODE`: a folder, a file, or for
  `…_detailed` a pattern of names. The build checks that the folder has each.
- **An item's place** (F2) is the first of `PaperDefs/`, `PaperDetails/`, `S/` and `Q/` under which the document
  lists a file for it. The document gives the files; "first" and the colour are the diagram's.
- **Where a name of the index is declared** (F2, F1, R3, R4, R5): the document writes names short. The reader looks in
  the file the document gives, for a declaration whose full name is the written one under `QL.` or `QL.P0n.`
  or as written, and failing that for a field of that name in a structure or class the file declares. 5,119 of
  the 5,207 are found the first way and 88 the second (`N_NAMES`).
- **The chain of T1** is one of several of its length: at 10 of its 104 steps two or more imports have equally
  long chains below them, and the first by path is taken. The folder a file is counted under is the diagram's
  (`group` in `src/d_t1_trace_imports.py`): the first folder under `proof/QL`, else the library's.
- **The placing of R3's, R4's and R5's cards** is the diagram's (`PLACE`): a card below all it names, the
  statements grouped by what they name and not in the file's order. On R5 the notions stand in six columns by
  subject, chosen so that the arrows into the statements are spread over the gutters; the subjects are the
  diagram's, not the file's headings.
- **The order of R9's cards and of its table** is the diagram's: by level (`PLACE`), then by name. A level is
  computed from the `import` lines and says only that a file of one folder has such a line for a file of
  another, directly or through other folders; the README's ranges "`Tactic/` to `Lattice/`" and "`Tree/` to
  `Quantum/`" are not this order, and the diagram sorts no folder into the README's groups. The colours are
  the diagram's: a paper's folder in the paper's colour, the two with compared theorems, the others the README
  names, the rest.
- **A tactic step** on F5 and F6 is a word where the counting rule says a step starts. The source marks no
  steps; the rule is `count-tactics.py`'s, by indentation and a few tokens, and it is wrong in the ways its
  docstring lists.
- **A family** is a grouping of tactic words that neither Lean nor the folder makes. Each family's sentence is
  the `proof-posters` plugin's, shown as the grouping's own words; the words added here are in
  `tools/tactic-families.toml`, and F5 names them. The family `own` is this repository's and of another kind:
  its words are those a file of the folder declares as a tactic, as `tools/tactics.py` reads the declarations,
  and its sentence is this repository's.
- **A folder on F6** is the first folder under a library's own, and a library is the reader's: the library of
  the lakefile whose folder a file is in. A file's steps are where its text is.
- **A citation on F4** is the diagram's reading: a key in square brackets in a comment of a Lean file
  (`File.citations` in `src/lat.py`). A word of the shape of a key outside brackets (`File.mentions`) is
  counted in a column of its own and is not called a citation: `Reg09` is a namespace of the folder as well as
  a key. The source does not mark citations otherwise, and the diagram does not
  say what work a key stands for. That a folder of `proof/QL/Cited/` holds what is used of the work of its key
  is the folder's naming. "Imported by" is an `import` line from a file of the place named, directly. The
  colour of a card or of a row, a paper where exactly one paper's folders import it, is the diagram's.
- **The three tiers of F3** are the README's words and the diagram's rule. The README says the main line "is
  counted by imports: the files below and all that they import, without the texts"; the diagram takes as texts
  the files under `Text/` at the top of `Cited/` and of each paper's folder and under `Base/Routines/` and
  `Base/Tasks/`, as the main line every other file the 44 files reach by `import` lines, and as lemmas and side
  claims what is left. The rule gives the README's 22 numbers; the README does not state it, and where a file
  of `Lemmas/` is imported by a main file, or a file outside `Lemmas/` and `Side/` by none, the tier is the
  rule's and not the folder's name. The reading of a path of the table of forms is the diagram's as well:
  under `proof/QLStatement/Base/Tie/`, then under `proof/QLStatement/`, or from the root for `PaperDefs/` and
  `PaperDetails/`.
- **The placing of R7's cards** is the diagram's (`PLACE`): a file below every file it imports, the files of
  `CryptoDefs/` to the left where a row has both.
- **The placing of R6's cards** is the diagram's (`PLACE`): a file below every file it imports, the five parts
  in the paper's order. Which file a statement is "of" is the file that declares its proposition.
- **A heading of a start file** (R3, R4, R5) is a line `## …` of a module comment, at its opening or further
  down: `### Part 1: SIS` of `PaperDefs/P02.lean` stands in the comment that opens with `## Further theorems`.
  A declaration stands under the last heading above it.

## 6. What is not used

The four papers. The bodies of proofs beyond the names in them and, for F5 and F6, the words that open their
tactic steps; the comments inside proofs. Of
`docs/INDEX.md`, the files and names are read; the dots it writes for the further declarations of a file are
not followed, so which declarations they stand for is on no poster. Of `proof/QLStatement/README.md`, F3 and F4 read the sections named in section 2; its section "What time and
memory mean", three paragraphs before its first section and three of "Three tiers" are on no poster. `PaperDefs/README.md` and the other READMEs inside the folder are read by no poster yet. `.github/` of the repository is read by no poster: the run of Comparator behind `src/lean-refs.json` used its
script `comparator-check.sh` and its pins `pins/lattices.env`, and the commits of the tools on F7 are those
`tools/meta-lean-refs.json` records of that run. No file of another project of anthropics/formal-math is read.
