# Diagrams of the Lean formalization of four papers on lattices

Eighteen generated SVG posters of the folder `lattices/` of
[anthropics/formal-math](https://github.com/anthropics/formal-math). They have clickable links, adapt to light
and dark, and are meant to be opened on their own and zoomed.

No Lean is built to draw a poster, and the build of the posters does not run Comparator. The posters are read
from the folder at one pinned commit: its 4,328 Lean files, as text, and the documents beside them. F5 and F6
read one derived file, `src/lean-tactics.json`, counted from the text of those files and pinned by its hash. F7,
T2, R1 and R3 to R6 read another, `src/lean-refs.json`, read once from a build of the folder at the pin and from
a run of Comparator on that build, both made by hand (`../PLAN.md`, Phase 6), and pinned by its hash. The four
papers, PDF files, are linked and not read.

## The posters

**Start here.**
- [R1](R1-compared-2026.12.06.svg) for what the folder says is checked, and what that rests on in the files
- [R2](R2-tree-2026.12.06.svg) for orientation in the tree
- [R3](R3-paper4-2026.12.06.svg) for what one paper states, the smallest; [R4](R4-paper3-2026.12.06.svg) and
  [R5](R5-paper2-2026.12.06.svg) for the next two; [R6](R6-paper1-2026.12.06.svg) for the largest, file by
  file
- [R7](R7-machine-2026.12.06.svg) for the machine the statements count steps of, and the theorems that hold
  it against Turing machines and circuits
- [R8](R8-details-2026.12.06.svg) for the 190 further statements, and the detailed forms beside the
  statements they detail
- [R9](R9-folders-2026.12.06.svg) for the proofs, folder by folder, and which folder imports which
- [F3](F3-programs-2026.12.06.svg) for the statements on explicit programs, and the README's count of their
  lines made again
- [F4](F4-cited-2026.12.06.svg) for the works the papers cite: what the folder states and proves of them,
  and the keys its comments cite them by
- [F5](F5-tactics-2026.12.06.svg) for how the proofs are written: the tactic steps by family and by word,
  and the tactics the folder declares itself; [F6](F6-tactic-areas-2026.12.06.svg) for where the steps are
- [F1](F1-departures-2026.12.06.svg) for where the folder says its statements differ from the papers
- [F2](F2-index-2026.12.06.svg) to find a printed number in the Lean files
- [F7](F7-build-2026.12.06.svg) for what a build of the folder and a run of Comparator showed: the axioms,
  the verdicts, and which declarations the compared theorems use
- [T1](T1-trace-imports-2026.12.06.svg) for one path through the files, bottom to top;
  [T2](T2-trace-declarations-2026.12.06.svg) for one path through the declarations

| Id | Poster | What it shows |
|---|---|---|
| R1 | [What is compared](R1-compared-2026.12.06.svg) | The four papers as the README lists them, each with the opening of its start file's head. The chain of five files on one statement, `QL.P04.theorem_1_2`: the proposition in `PaperDefs/`, the theorem that states it with `sorry` in `Challenge/`, the comparator configuration that names it, the `Solution/` file, and the theorem of the same name in `proof/`; an arrow from A to B says the text of B names A. Two tables count the same chain for all 385 compared theorems, by paper and by configuration, beside the README's numbers. Four cards quote the README's section "How to check it" and say what this diagram did not check. |
| R2 | [The tree](R2-tree-2026.12.06.svg) | The 12 libraries of `lakefile.toml`, a card each: the comment above its table, whole; the README's line on its folder; files, lines, lines of code and declarations; the `import` lines that leave and enter it. A table of the `import` lines between libraries and to the packages outside the folder, and a card setting the lakefile's comments beside them. Two tables of the 36 folders of `proof/QL`. |
| R3 | [Paper 4, statement by statement](R3-paper4-2026.12.06.svg) | The 30 declarations of `PaperDefs/P04.lean`, a card each with its text and docstring whole, coloured by the heading of the file it stands under: 22 notions in four rows and the 8 propositions below them, each with the Challenge theorem, the configuration and the proof it leads to. 52 arrows: the text of B names A. Above, the file's headings and three paragraphs of its head, quoted; below, a table of the paper's 16 further statements and the three differences `docs/departures.md` lists for the paper, quoted. The header of the band of arrows sets them beside the references Lean records in `src/lean-refs.json`: all 52 are among them, and 8 references are not arrows. |
| R4 | [Paper 3, statement by statement](R4-paper3-2026.12.06.svg) | The 51 declarations of `PaperDefs/P03.lean`, drawn as R3 draws paper 4's by the same code (`src/paper.py`): 32 notions in six rows and the 19 propositions below them, three to a row, each with the Challenge theorem, the configuration and the proof it leads to. 76 arrows: the text of B names A; 25 run between notions and 51 into the statements. Above, the file's 11 headings and three paragraphs of its head, quoted; below, a table of the paper's 35 further statements and the four differences `docs/departures.md` lists for the paper, quoted. Against the build: all 76 arrows are references Lean records, and 2 references are not arrows. |
| R5 | [Paper 2, statement by statement](R5-paper2-2026.12.06.svg) | The 56 declarations of `PaperDefs/P02.lean`, drawn by the same code: 33 notions in six rows, a column for each of six groups, and below them the 23 propositions that state main results, with `QL.StandardGatesExist`, the paper's 24th main statement, which `PaperDefs/Common/Circuits.lean` declares. 80 arrows: 19 between notions and 61 into the statements. Above, the file's 12 headings and three paragraphs of its head, quoted; below, a table of the paper's 35 further statements and the two differences `docs/departures.md` lists for the paper, quoted. Against the build: the 80 arrows are the references Lean records, with none besides. |
| R6 | [Paper 1, by part](R6-paper1-2026.12.06.svg) | The nine files of `PaperDefs/` that state paper 1, a card each: the start file `PaperDefs/P01.lean`, which declares nothing, and the eight files of `PaperDefs/P01/`, with the title and opening paragraph of each file's head, quoted, its declarations by keyword, what it imports and how many statements it holds. 11 arrows: B has the line `import A`. Above, four paragraphs of the start file's head, quoted. Below, a table of the 81 propositions of the paper's main theorems, file by file: the heading each stands under, its printed numbers in `docs/INDEX.md`, the first paragraph of its docstring, the Challenge theorem and the proof. Then a table of how many declarations of which files the text of each file names, with the 1,174 pairs behind it set beside the references Lean records (8 are not recorded, all misreadings; Lean records 792 the text does not name), and the five differences `docs/departures.md` lists for the paper, quoted. |
| R7 | [The machine](R7-machine-2026.12.06.svg) | The 13 files of `CryptoDefs/` (7) and `ConsistencyDefs/` (6), a card each with the opening paragraph of the comment at its head, quoted, its declarations by keyword and what it imports, and `Challenge/Machine.lean` below them. 20 arrows: B has the line `import A`. Above, four cards of quotations: the README's rows on these folders, the lakefile's comments with those of the two libraries' root files, the paragraph "The machine" of `docs/departures.md`, and the heads of the two files Comparator is given. Below, a table of the 13 files' headings, each with the declarations under it in two columns, those the text of a theorem names and the others; a table of the 63 theorems of `Challenge/Machine.lean` under its 5 headings of level 2, each with its heading of level 3, its docstring, how many declarations of which of the 13 files its text names, and the line of the theorem of the same name in `proof/CryptoConsistency/Theorems/`; and a table of the names, heading by file. The names of the 63 theorems were read against the file by eye; the poster says which names the reader does not read. |
| R8 | [The further statements](R8-details-2026.12.06.svg) | The 190 propositions of `PaperDetails/` that the Challenge files state beside the 132 main statements. Above, five cards of quotations: the README's and the lakefile's lines on the folder, and the comment at the head of each paper's start file in `PaperDetails/`, whole. A table of the folder's 170 files by the folder under it (files, declarations, theorems, lines of code, statements) and a table of the 11 files that hold the statements, with the headings each has them under. A table of the 190, file by file in the order of the Challenge files: the heading, the printed numbers of `docs/INDEX.md`, the first paragraph of the docstring, the theorem with `sorry` and its number in the configuration, and the theorem of the same name in `proof/QL/`. A table of the 54 named `X_detailed`: 53 beside the main statement `X` of the same paper, with the lines of both, the declarations the text of each names and those both name, and the index items that list both. No arrows. |
| R9 | [The proofs by folder](R9-folders-2026.12.06.svg) | The 36 folders of `proof/QL/`, a card each, lowest first: a folder's level is one more than the highest among the folders its files import. A card has the folder's files, lines of code, declarations and theorems; the folders it imports, each with its number of `import` lines; how many folders import it; what its files import from outside `proof/QL/`; and, in quotation marks, the titles of the three files that the most files of other folders import. Above, the README's two rows on `proof/QL/`, the lakefile's comment and the root file's. Below, a table with a row and a column for each folder: the `import` lines of the row's files for the column's, 388 pairs and 8,697 lines, with the lines among a folder's own files on the diagonal. No arrows. |
| F1 | [Where the statements differ](F1-departures-2026.12.06.svg) | `docs/departures.md`, whole: its 20 bullets, a card each with the bullet's text, in three bands (the 6 on all papers; the 14 on one paper, a row for each paper; the paragraphs on the machine and on what is not formalized, with the README's paragraph on the same). Under a bullet, for each printed number it writes, the item of `docs/INDEX.md` with that number, the compared propositions and other declarations the index gives for it in `PaperDefs/` and `PaperDetails/`, and how many names it gives in `proof/QLStatement` and `proof/QL`. Under a bullet of the first band, what each folder or file its code runs name holds. |
| F2 | [The index by printed number](F2-index-2026.12.06.svg) | `docs/INDEX.md`: three tables that count its 744 items by kind and paper, by the first of `PaperDefs/`, `PaperDetails/`, `S/` and `Q/` that has a file for the item, and the files and names it writes under each; then all 744 items in six columns, each row with the item, the first declaration the document gives for it, linked to its line, and four marks for the places it has a file in; then the document beside the 322 compared propositions of the papers, with a table of the 33 it does not list. |
| F3 | [The statements on explicit programs](F3-programs-2026.12.06.svg) | `proof/QLStatement/`: 564 files with 8,077 declarations. Above, five cards of quotations from the folder's README: its opening paragraph, with the lines of the folder's README and of the lakefile on it; the three items of "Three tiers"; the paragraph on the two parts of a statement and the paragraph above the table of "Lines". The README's table of lines, a row for each of its rows: each number it gives beside the count made again from the files (lines after the licence header, in how many files), by a rule the header states; a table of where that rule and the README's words part (files of `Lemmas/` or `Side/` in the main line, files outside them with the lemmas, texts no main file reaches, files under a folder `Text/` that are not counted texts); the README's column of named programs beside the files of `proof/QL/Named/`; and four other counts of its paragraph, with the libraries the folder imports. A table of the 44 files the README lists as the files of the main theorems: lines, declarations by keyword, definitions `: Prop`, `import` lines by library, the files each reaches, and the first paragraph of its head. A table of the 39 rows of "The forms of the clause", whole: the names, the files the README gives, the files the reader takes for them, how many of the names are declared there (121 of 122), and what the README says of the form. No arrows. |
| F4 | [The cited works](F4-cited-2026.12.06.svg) | Above, two cards of quotations, the section "Keys of cited works" of `proof/QLStatement/README.md` and the bullet "Cited subroutines" of `docs/departures.md`, and a card on how the diagram reads a citation. The 20 folders of `proof/QL/Cited/`, a card each, five to a row, by name: files, lines of code, declarations and theorems; in quotation marks, the titles of its first three files; the `import` lines that name its files from outside it, by the folder of the importing file; the files of `proof/QLStatement/Cited/` it imports; how often the comments write its key and where. A card has a paper's colour where exactly one of `proof/QL/P01/` to `P04/` imports the folder directly. A table of the 35 files of `proof/QLStatement/Cited/`: lines, declarations, the `import` lines that name each by place, and the first paragraph of its head. Two tables of the 68 keys the comments of the Lean files write in square brackets, the most written first: times in brackets, files, times outside brackets, where by folder or library, the files and folders named with the key, and the README's note (a different key of the papers, or cited in proofs only). No arrows. |
| F5 | [How the proof is written](F5-tactics-2026.12.06.svg) | The tactic steps of the 4,328 Lean files, counted from their text: 351,458 steps in 48,569 of 90,551 declarations, by the word that opens each. Two cards on how a step is counted, what is not counted, and what was counted by eye. A bar for each of 13 families, 12 of them the grouping of the `proof-posters` plugin with 37 words added here and one, `own`, the tactics the folder's own files declare. A card for each of the 12 with every word of it the files use and its steps. The 30 words used most, as bars. The 73 words of `own` in three tables, each with the keyword that declares it, the file and line of its first declaration, its steps and how often it is declared, and a card on what was read by eye of four words that are also names. The 385 `sorry` by Challenge file, with what the comparator configurations permit. The 45 words with the most steps that no family holds, and the 24 attributes written most. No cards as the manifest counts them, no arrows. |
| F6 | [Where the tactics are](F6-tactic-areas-2026.12.06.svg) | The same count by place. A table of the 12 libraries of the lakefile, and of the one file in none: files, declarations, declarations with a tactic block, steps, and the share of the steps in each of nine families; a bar cut by family for each of the 5 libraries with a thousandth of the steps or more. The 28 of 87 folders one level down with the most steps, as bars and as mixes. The declarations with a tactic block by their steps, in nine ranges. The 24 declarations with the most steps, each linked to its line. The 385 theorems Comparator is given, by paper and tier: how many have a proof with no step, the steps of all, and the one with the most; and the 20 with the most steps, each with the proposition it states. No cards as the manifest counts them, no arrows. |
| F7 | [What a build showed](F7-build-2026.12.06.svg) | What `src/lean-refs.json` holds of a build of the folder at the pin and of a run of Comparator on it. Band 1: a table of the three configurations (theorems, the Challenge file, the axioms each theorem reaches, Comparator's last line), the 276,336 compiled constants outside `Challenge/` by kind (used, not used, stated with), the tools of the run at their commits with what was noted of the sandbox and the machine, and a card on how to read the counts and what was not checked. Band 2: the 11 libraries outside `Challenge/` (files, constants, declarations, stated with, used, not used), under the README's sentence on what a reader has to trust, quoted; and the 385 theorems by configuration, paper and tier: how many have one proposition for their type, and the fewest, median and most declarations stated with, declarations reached, and longest chain. Band 3: the 36 folders of `proof/QL` (files, declarations, used, not used) and the 12 files with the most declarations not used. Band 4: for the 2,406 declarations of the four trusted libraries, the pairs the reading of text finds (7,959) beside the references Lean records (13,824), by library, and the 63 pairs read and not recorded, each with a reason read by eye. No arrows. |
| T1 | [The longest chain of imports](T1-trace-imports-2026.12.06.svg) | 105 files in rows of six, each card a file: its place on the chain, its title, the opening of the first paragraph of its head where it has one, its declarations by keyword, its lines of code, and how many other files of the folder it imports and is imported by. 104 arrows: B has the line `import A`. A table of the 14 folders the chain passes through, and a card on how the chain was chosen and what it does not show. |
| T2 | [The longest chain of declarations](T2-trace-declarations-2026.12.06.svg) | 117 declarations in rows of four, each card a declaration: its place on the chain and keyword, its signature as the source writes it, its docstring where it has one, its file and line; coloured by the folder of its file. 116 arrows: the compiled B refers to A, as `src/lean-refs.json` records it. The chain runs from `Crypto.Farkas.Ctx` to `QL.P03.abstract_exponents`. A table of the 8 folders it passes through, and a card on how it was chosen, at how many steps the text also names the earlier declaration (100 of 116), which of its 40 files are on T1's chain (30), and what it does not show. |

## What the build checks

The generator stops with ERROR, and writes no poster, when a check fails. Each recorded value is a module-level
literal of the poster's module; `proof-posters.toml` lists their names.

| Check | Recorded as | Where |
|---|---|---|
| The checkout is at the pin | `LATTICES_COMMIT` | `src/lat.py` |
| The README's tables of the papers and of what is formalized have the headers the reader expects; a paper's title is the title of its start file | raised by the reader | `src/lat.py`, `_read_readme` |
| The names of each comparator configuration are the theorems of its Challenge file, in order, and the file declares nothing else; the Solution file of the same name declares nothing | raised by the reader | `src/lat.py`, `_read_compared` |
| A theorem under a paper's heading is `theorem N : _root_.P := by sorry`, and `P` is defined exactly once in `PaperDefs/` and `PaperDetails/`, as a `def … : Prop`, in the folder the heading names | raised by the reader | the same |
| Each compared name is declared exactly once outside `Challenge/`, as a theorem, in a file its Solution file imports, directly or through other files | raised by the reader | the same |
| The theorems under each heading of the Challenge files, by paper, and on the machine; the README's two tables give the same numbers | `COUNTS` | R1 |
| The names in each configuration; the axioms each permits | `CONFIGS`, `AXIOMS` | R1 |
| The folders that hold the theorems of the compared names | `WHERE` | R1 |
| For every theorem of a paper, the text of the proving theorem names the proposition | computed, compared with the count of `COUNTS` | R1 |
| Lines of code that hold the word `sorry`, in `Challenge/` and elsewhere; lines that begin with `axiom` | `N_SORRY`, `N_AXIOM` | R1 |
| Two sentences of the README are still in it | `SAID` | R1 |
| The arrows of the chain on the example | `EXAMPLE`, `EXPECTED` | R1 |
| The `import` lines between libraries, and to packages outside the folder | `IMPORTS`, `OUTSIDE` | R2 |
| What a library's import lines name beyond what the lakefile's comment says it imports | `BEYOND` | R2 |
| No library the lakefile marks Trusted imports one it does not mark so | computed; the card would say which | R2 |
| The folders of `proof/QL`, with files and lines of code | `FOLDERS` | R2 |
| The files in no library; the files no file imports; the longest chain of imports | `UNOWNED`, `N_UNIMPORTED`, `N_CHAIN` | R2 |
| The declarations of the paper's start file (`PaperDefs/P04.lean`, `P03.lean`, `P02.lean`) are the cards, each drawn once, and a card stands below all it names. A declaration the file makes outside its namespace is recorded by its whole name | `PLACE` | R3, R4, R5 |
| The file's headings | `SECTIONS` | R3, R4, R5 |
| The propositions under its headings of statements; they are, in order, the propositions of the paper's main theorems in the Challenge file | `STATED` | R3, R4, R5 |
| The declarations under those headings that are not propositions | `AMONG` | R4, R5; R3 records none, and one there fails its build |
| The main theorems of the paper whose proposition another file declares, with that file; they follow the file's own in the Challenge file, and their text names nothing of the file | `ELSEWHERE` | R5; R3 and R4 record none, and one there fails their build |
| The names one declaration's text has of another of the file; none is from a statement | `EXPECTED` | R3, R4, R5 |
| The files of other folders whose declarations the text names | `OUTSIDE` | R3, R4, R5 |
| The printed numbers under which `docs/INDEX.md` lists the file's declarations; it lists none the file does not declare | `INDEXED` | R3, R4, R5 |
| Unnamed instances of the file, which are not drawn; the bullets of `docs/departures.md` on the paper | `N_UNNAMED`, `N_DEPARTURES` | R3, R4, R5 |
| Three sentences of R4's card "Read: the arrows into the statements": which statements name `AttacksLWE` and `SolvesByCalls` alone, that `Theorem_20_1` names both and is not the statement that names the most, that a statement with no arrow names declarations of other files | computed from `EXPECTED`; the build fails if the second or third no longer holds | R4 |
| R5's card "Read: the arrows into the statements": how many statements reach `SolvesWith` and `SolvesWithCircuit` by a chain of arrows, both and neither; which name `TheoremCWith`; that the text of `Theorem_C` is `∃ C, TheoremCWith C`; which name no declaration of the file | computed from `EXPECTED` and the file; the build fails if the two notions leave their heading, if `Theorem_C` has other text, or if no statement reaches both or neither | R5 |
| The files `PaperDefs/P01.lean` and `PaperDefs/P01/*.lean` are the nine cards, and a card stands below every file it imports | `PLACE` | R6 |
| The `import` lines among the nine files; the other files of the folder each imports | `EXPECTED`, `OUTSIDE` | R6 |
| For each of the nine files, its declarations, those a main theorem of the paper states, and the modules of other packages it imports; the statements are as many as the README counts | `COUNTS` | R6 |
| The propositions of the paper's main theorems, file by file, in the order of the Challenge file; each is a `def … : Prop` | `STATED` | R6 |
| The heading of level 2 each file's statements stand under, with how many; each is "Further theorems" or begins "Main theorems" | `SECTIONS` | R6 |
| How many of each file's statements `docs/INDEX.md` lists under a printed number | `INDEXED` | R6 |
| How many declarations of each file the text of each of the eight files names, as the reader reads a name; no statement names another | `NAMED`; the second raised | R6 |
| The bullets of `docs/departures.md` on paper 1; the four labelled paragraphs of the head of `PaperDefs/P01.lean`, and that the items of "What the paper proves" open with the six files that have statements | `N_DEPARTURES`; raised | R6 |
| Which statements the index gives no printed number, and the folders of the proving theorems, in the header of R6's band 3 | computed from the index and the chains | R6 |
| `CryptoDefs/` and `ConsistencyDefs/` are the 13 cards, with `Challenge/Machine.lean` the 14th, and a card stands below every file it imports; each library's root file imports its folder's files alone, declares nothing and is imported by no file | `PLACE`; the second raised | R7 |
| The `import` lines among the 14 files, and that none of the 14 imports another file of the folder | `EXPECTED`; the second raised | R7 |
| For each of the 14 files, its declarations and the modules of other packages it imports; the keywords of the 186 declarations of the 13, none of them `theorem`, `lemma` or `axiom` | `COUNTS`, `KINDS` | R7 |
| The 63 theorems of `Challenge/Machine.lean` are its declarations, the names of `comparator-machine.json` in order, and as many as the README counts; the headings of level 2 and 3 they stand under, with how many | `SECTIONS`; the first raised | R7 |
| The theorems of the same names under one heading of level 2 are in one file of `proof/CryptoConsistency/Theorems/` | `WHERE` | R7 |
| How many declarations of each of the 13 files the text of the theorems under each heading names, as the reader reads a name; every theorem names one of the 13 and none of another file of the folder | `NAMED`; the second raised | R7 |
| How many of the 63 theorems write a name after a dot that follows no name, which the reader does not read | `N_DOTTED` | R7 |
| Three sentences of the README and of the heads of `Challenge/Machine.lean` and `Solution/Machine.lean` that R7's own sentences rest on | `SAID` | R7 |
| The files of `PaperDetails/` by the folder under it, with their declarations; the keywords of the 1,455 declarations; no theorem among them has `sorry`; the root file imports the four start files and declares nothing | `FOLDERS`, `KINDS`; the last two raised | R8 |
| For each paper, the further statements the Challenge file states and those named `_detailed`; as many as the README counts; each a `def … : Prop` in a file of its paper's folder in `PaperDetails/` | `COUNTS`; the rest raised | R8 |
| The files that declare a further statement, in the order of the Challenge files, with their declarations and statements; the Challenge files keep each file's order | `FILES`; the second raised | R8 |
| The heading of level 2 each statement stands under in its file, with how many | `SECTIONS` | R8 |
| How many of each paper's further statements, and of its `_detailed`, `docs/INDEX.md` lists under a printed number | `INDEXED` | R8 |
| The folders of the theorems of the same names | `WHERE` | R8 |
| The `X_detailed` with no main statement `X` of its paper, and that the index lists it with a main statement whose name begins as its does; no `X_detailed` names its `X` | `UNPAIRED`; the rest raised | R8 |
| For the pairs of each paper, the declarations the texts of the `X` name, those of the `X_detailed`, and those both name, as the reader reads a name; one further statement names another and none a main statement | `NAMED`; the second raised | R8 |
| Three sentences of the README and of the heads of `PaperDetails/P02.lean` and `PaperDetails/P03.lean` that R8's own sentences rest on | `SAID` | R8 |
| The folders of `proof/QL/`, with the files, declarations and theorems of each; no file of `proof/QL/` is outside a folder, and the root file imports and declares nothing | `FOLDERS`; the rest raised | R9 |
| The `import` lines from each folder to each folder, and among each folder's own files | `IMPORTS` | R9 |
| The `import` lines from each folder to the other libraries of `lattices/` and to the packages | `OUTSIDE` | R9 |
| The level of each folder, computed from `IMPORTS`; the folders that import each other, and that no other folder imports one that is not below it | `PLACE`, `CYCLE`; the last raised | R9 |
| The folders that hold the theorems of the same names as the 322 compared statements | `WHERE` | R9 |
| The README's row on `proof/QL/`, word for word, and that each folder it names is one | `SAID`; the second raised | R9 |
| The sections of `proof/QLStatement/README.md`; its tables have the columns the reader expects, each row their length; each item of "Three tiers" opens with a title in bold; each line of the list of main files is a folder and names | `SECTIONS`; the rest raised by the reader | F3; `src/lat.py`, `Proof.programs_readme` |
| Every number of the README's table of lines: the table gives it, and the files give it by the diagram's rule; the row `all` is the sum of the rows | `LINES`; the last raised | F3 |
| The files the rule puts in each tier, by folder | `TIERS` | F3 |
| The lines of the main line in `Base/Tie/`; the lines of `proof/QL/` with `-- PAPER`; the lines of `PaperDefs/`, of `PaperDefs/Common/` and of `PaperDetails/`, each equal to the number of the README's paragraph; and five counts of where the rule and the README's words part | `COUNTS`; the equalities raised | F3 |
| Each file of the README's list of main files is a file; their lines, declarations and definitions `: Prop`, by folder; none declares a theorem, and no theorem of `proof/QL/` has the name of one of their declarations | `FILES`; the rest raised | F3 |
| The `import` lines of the 564 files, by library and by package, and that they name no other | `IMPORTS`, `OUTSIDE`; the last raised | F3 |
| The declarations of the 564 files by keyword; no theorem of the folder has `sorry`; every head begins `TRUSTED`; every file has a licence header | `KINDS`; the rest raised | F3 |
| Each program the README's table names is a file of `proof/QL/Named/`, none in two rows; the files no row names | `PROGRAMS`; the first two raised | F3 |
| The rows of the table of forms, its names, and the names a declaration of the files given has; each path of its column "File" is a file or a folder | `FORMS`; the last raised | F3 |
| The name that is not found, with the cell it is given with; it stands in comments of that file alone and is declared elsewhere in the folder | `NOT_FOUND`; the rest raised | F3 |
| Seven sentences of the README that the diagram's own rest on | `SAID` | F3 |
| The folders of `proof/QL/Cited/`, with the files, declarations and theorems of each; no file stands outside a folder, and none is imported from outside `proof/QL/` | `FOLDERS`; the rest raised | F4 |
| The `import` lines that name a file of each of the 20 folders from outside it, by the place of the importing file | `IMPORTS` | F4 |
| The files of `proof/QLStatement/Cited/` by the folder under it, with lines and declarations; the three numbers of lines are those of the row `Cited` of the README's table of lines | `FILES`; the last raised | F4 |
| The keys the comments of the Lean files write in square brackets, each with how often and in how many files | `KEYS` | F4 |
| The words of the shape of a key that comments write outside brackets, each with how often: 14 of the keys, and 2 words in no bracket; the words `P0n` of the comments are `P01` to `P04` | `UNBRACKETED`; the last raised | F4 |
| The section "Keys of cited works" is two sentences of the form the reader expects; its differences and its works cited in proofs only, counted; the comments write each of those keys; the works cited in proofs only are written in `proof/QL/` alone | `COUNTS`; the rest raised, the first by the reader | F4; `src/lat.py`, `Proof.programs_readme` |
| No Lean file writes a key the README gives as the papers'; the other documents of the folder that write one | raised; `ELSEWHERE` | F4 |
| A sentence of the README's section and one of the bullet "Cited subroutines" | `SAID` | F4 |
| `src/lean-tactics.json` hashes to `LEAN_TACTICS_SHA256`; its commit is the pin's; the hash it records of the files it was counted from is the hash of the 4,328 files read now; its libraries have the reader's files; each tactic word it says the folder declares stands in quotation marks in a `syntax`, `macro` or `elab` at the file and line it gives; the theorems it names are the 385 of the configurations, each at the file and line of the reader's declaration that proves it | raised by the reader | `src/lat.py`, `read_tactics` |
| `src/lean-refs.json` hashes to `LEAN_REFS_SHA256`; its commit is the pin's; the hash it records of the files it was read from is the hash of the 4,328 files read now; its toolchain and Mathlib are the folder's; its counts by file are of the reader's files and declarations, and add up to its totals; its theorems are the 385 of the configurations; its chain starts at a compared theorem, repeats no name and is as long as the longest it gives for a theorem; its circles and its graph name declarations the reader finds; its Comparator section has the three configurations with the reader's numbers of theorems | raised by the reader | `src/lat.py`, `read_refs` |
| The type of each compared theorem of a paper, as Lean compiled it, is one name, the proposition the reader pairs it with; the type of a theorem on the machine is not one name | computed from `src/lean-refs.json`, raised | R1, F7 |
| Every arrow of the file is a reference Lean records between the file's declarations; the references that are not arrows | `EXPECTED`, `RECORDED` | R3, R4, R5 |
| The pairs of names the text of the nine files gives and Lean does not record; how many pairs the text gives and how many Lean records besides | `NOT_RECORDED`, `N_PAIRS` | R6 |
| The constants outside `Challenge/`: all, used, stated with; the declarations read, joined, used, not used, stated with; none not joined | `COUNTS` | F7 |
| The constants by kind: all, used, stated with | `KINDS` | F7 |
| The axioms each of the 385 theorems reaches, by the tool's walk and by `#print axioms`; the constants the walk reaches; `sorryAx` is not among the axioms; each configuration permits the three | `AXIOMS`, `N_REACHED`; the last two raised | F7 |
| `Challenge/`: its constants, those with `sorry`, those the proofs have by name, those of the same type, those that are theorems | `COMPARED` | F7 |
| Comparator's last line for each configuration, with its number of theorems; the two lines on the kernels, each once in each log; the tools at their commits | `VERDICTS`, `KERNELS`, `TOOLS` | F7 |
| For each library: files, constants, used constants, declarations, used, stated with | `BY_LIBRARY` | F7 |
| The libraries that hold a declaration the theorems are stated with; the README's sentence on what a reader has to trust names them; the fourth row of its table gives `proof/QL/` to `lake build` | `TRUSTED`; the rest raised | F7 |
| By configuration, paper and tier: theorems, those whose type is one proposition, and the fewest, median and most of declarations stated with, declarations reached and longest chain | `TIERS` | F7 |
| The 36 folders of `proof/QL`: files, declarations, used | `BY_FOLDER` | F7 |
| The 12 files with the most declarations not used; the files in all, those with every declaration used, those with declarations and none used, those the walk reaches no constant of | `TOP`, `FILES` | F7 |
| For the four libraries of the graph: declarations, pairs read from the text, pairs Lean records, pairs that are both; the pairs read and not recorded, each with its reason; which of them have both declarations in one `mutual` block | `READ`, `NOT_RECORDED`; the last computed from the files and compared | F7 |
| Every declaration in a circle is an inductive type or a structure | computed, raised | F7 |
| The longest chain of declarations is the chain of `src/lean-refs.json`, name by name; it repeats none and ends at a compared theorem; each step is a reference of the file's graph where the graph has both; every name is a declaration the reader finds outside `Challenge/` | `PATH`; the rest raised | T2 |
| The totals of the count: files, declarations, declarations with a tactic block, steps, steps in a family and in none, the token `sorry` | `TOTALS` | F5 |
| The steps of each of the 13 families, the largest first | `COUNTS` | F5 |
| The twelve words with the most steps, in order | `TOP` | F5 |
| The tactic words the folder's files declare: words, declarations, by keyword, the words that open a step and their steps; they are the words of the family `own` | `OWN`; the rest raised | F5 |
| Every step of the families trust and left-in, by file and word; each is the `sorry` of a theorem of a Challenge file, as many as the configuration names, and the code of no other file holds the word | `FINDINGS`; the rest raised | F5 |
| The count's figure for the declaration and the five theorems counted by eye, and for the four words read by eye | `EYE` | F5 |
| The steps in each library; the libraries are the lakefile's; libraries and folders add up to the totals | `COUNTS`; the rest raised | F6 |
| The declarations with a tactic block by their steps, in nine ranges; they add up | `HISTOGRAM` | F6 |
| The three declarations with the most steps | `LONGEST` | F6 |
| The compared theorems by paper and tier: theorems, proofs with no step, steps, and the one with the most | `NAMED` | F6 |
| The sections of `docs/departures.md`, with the bullets and paragraphs of each | `SECTIONS` | F1 |
| The code runs of the document, and the folder or file each names; the folder has it | `CODE` | F1 |
| Each printed number a bullet writes is the number of exactly one item of the paper's index, and these are the items | `REFERS` | F1 |
| The compared propositions of each paper whose name ends `_detailed`; all are in `PaperDetails/` | `N_DETAILED`, and a computed check | F1 |
| The remarks the last paragraph calls not formalized; `docs/INDEX.md` marks each "not stated" | `NOT_FORMALIZED` | F1 |
| Every file `docs/INDEX.md` names exists, and every name it lists under a file is declared in that file, by a keyword or as a field of a structure or class declared there | raised by the reader | `src/lat.py`, `Proof.index` |
| The items of each paper; no item listed twice | `ITEMS` | F2 |
| The items by kind | `KINDS` | F2 |
| The four places the document writes files under, and the library each is; the items by paper and first place | `PLACES`, `TIERS` | F2 |
| The items the document marks "not stated" | `NOT_STATED` | F2 |
| The names the document lists, and how many of them are fields | `N_NAMES` | F2 |
| The files the document names in each library, beside the library's files; each is of that library | `FILES` | F2 |
| The compared propositions of each paper the document lists, main and further, of how many | `LISTED` | F2 |
| The columns of band 2 hold every item of each paper | `COLUMNS` | F2 |
| The longest chain of imports, file by file: chosen from the top by the longest chain below, between equals the first by path | `PATH` | T1 |
| The chain enters no folder twice; its last file is in no library and imports files of `Solution` alone; the file before it is the one file of `Solution` on it | computed, raised | T1 |
| No two texts overlap, none leaves the canvas, every character is in the embedded fonts, every link lands on a card or on the source at the pin, no two arrows are drawn one on the other | WARNING | `src/lib.py`, `Canvas.check` |

CI runs the generator at the pin on every push to `main` and every pull request and fails unless the committed
posters and manifest are, byte for byte, what it writes. Daily, `tools/check-pin.py` compares git's hash of the
tree `lattices/` at `LATTICES_COMMIT` with the same at the head of anthropics/formal-math's default branch, and
fails when they differ, when the branch no longer holds the pin, or when it could not ask.

Beside the build, three scripts of the `proof-posters` plugin are run by hand from the root of the repository:
`check-expectations.py` (every recorded name is a literal), `determinism.py` (two runs under different hash
seeds give the same bytes) and `check-links.py` (every link is to a card or to the source at the pin).

## What is not checked

- The build and the run of Comparator behind `src/lean-refs.json`. Both were made once, by hand, on one
  machine (`../PLAN.md`, Phase 6), and no build of the posters, here or in CI, can repeat them: the generator
  checks the file's hash, its commit, the hash of the files it was read from, and what it says of the reader's
  files, declarations and configurations. Which constant refers to which, the axioms, and Comparator's lines
  are the file's. The landrun sandbox Comparator runs in could not be applied in full on the machine's kernel
  (Landlock ABI 7, where landrun asks for 9); Comparator calls it with `--best-effort`, and the run was made so.
  On every poster but F7 a card says what is stated, not that it is proved.
- The papers. No PDF is read.
- The reading of names. `Proof.resolve` in `src/lat.py` reads an identifier under the namespaces around a
  declaration and those it opens, and `x.f` by the type the text binds `x` to. A name that stands alone where the text binds
  it as a variable, the name of a field or argument before `:=`, and a name after a dot that follows no name
  (`.empty`, `(C n).size`) are not read, nor is `v.f` where the text binds `v` without a type: the reader gives
  fewer names than Lean would, and a count of names can be short (`../FINDINGS.md`, 37 and 38). The 52 arrows of R3, the 76 of R4 and the 80 of R5 were each
  read against the file by eye once, on 2026.12.06, and each is a reference Lean records between the two
  declarations (`RECORDED` has the 8, 2 and 0 references that are not arrows). In the four trusted libraries
  the reader finds 7,959 pairs and Lean records 13,824; 7,896 are both, and of the 63 read and not recorded
  49 are misreadings, 12 stand in `mutual` blocks and 2 are names Lean unfolds (F7, band 4; the reasons were
  read by eye on 2026.12.07, the 12 computed). Outside those libraries the reading was not set against Lean's. R4's reading found 2 names
  the reader had missed, and the reader was changed (`../FINDINGS.md`, 19); R5's found none. The counts of
  names on R6 (`NAMED`, 8 files, 350 declarations) were not read against the files by eye; its 11 arrows are
  `import` lines and are exact. The names of R7's 63 theorems were read against `Challenge/Machine.lean` by
  eye on 2026.12.06, which found five kinds of misreading and changed the reader; 29 of the 63 write a name
  after a dot that follows no name (`N_DOTTED`), and those names were not counted. R7's 20 arrows are `import`
  lines. The counts of names on R8 (`NAMED`, 53 pairs of statements) were not read against the files by eye,
  nor was its sentence that no detailed form names its statement and no further statement a main one. A notation is
  not a declaration and is not read: `uniformLaw`, which `PaperDefs/Common/Probability.lean` declares with
  `notation` for a name of Mathlib, is on 10, 11 and 2 lines of the start files of papers 2, 3 and 4 and is
  counted nowhere.
- The declaration reader. It finds a declaration by its keyword at the start of a line, or on the line after
  its modifiers. It finds 89,290. A build of the folder showed 36 it had misread, of four kinds, since
  corrected (`FINDINGS.md`, 67): each of its 88,905 declarations outside `Challenge/` has the compiled constant
  of its file with its name. How many declarations it misses is not known;
  grh-lean-diagrams' reader, from which it is taken, misread 15 of 23,243 there. One test it has passed: all
  5,207 names of `docs/INDEX.md` are found in the files the document gives for them, after the reader was
  changed to find 3 declarations it had missed (`FINDINGS.md`, 12).
- The count of lines on F3. Its rule gives every number of the README's table, and is the README's two
  sentences with three choices of the poster's: which folders hold texts, that a file of `Lemmas/` or `Side/`
  a main file imports is of the main line (3 files), and that a file no main file imports is with the lemmas
  and side claims wherever it stands (28 files outside `Lemmas/` and `Side/`). How the README's numbers were
  made is not in the folder, and another rule could give the same numbers. A name of the table of forms is
  found when a declaration of the files given has it; a field of a structure or a name a command makes is not
  looked for. Which theorem of `proof/QL/` proves a statement of `proof/QLStatement/` was not read.
- The cited works on F4. The papers' bibliographies are in the PDFs and are not read: no key is set beside a
  work's authors, title or year but in the folder's own words, whether a key is a key of a paper is not
  known, and the works are not linked. A citation is read as a key in square brackets in a comment. A word of that shape outside brackets is
  counted apart, and can be a citation or the name of a namespace; a work cited by a name is not counted, so a
  work can be cited more often than F4 says. The counts in brackets of 5 of the 68 keys, and the 12 of `AR05`
  outside brackets, were read against the files by eye (`../PLAN.md`, Phase 4h); the others are the
  reader's.
- The count of tactic steps on F5 and F6. `src/lean-tactics.json` is written by `tools/tactics.py` with
  `count-tactics.py` of the `proof-posters` plugin (version 0.5.0, rule 2), which is not in this repository
  and not in CI: the build checks the file against the source in the ways the table above lists, and does not
  count again. The rule reads text and is wrong in the ways its docstring lists. Read by eye on 2026.12.06:
  the declaration with the most steps, `QL.Pointer.steps_markC`, where the rule counts 189 and the eye 188;
  six others where they agree (`../PLAN.md`, Phase 5); and every step of four words that are also names
  (`fits`, `entry`, `powers`, `push`), of which 67 of 80 are the tactic. The other 48,562 declarations with a
  tactic block were not. The 2,137 steps under words no family holds were read as a list of words, from the
  most used down, and not one by one in the files. Whether a word the plugin's families hold is Lean's or
  Mathlib's was not read. The tactics the folder declares are found by three keywords and a quoted word; one
  declared another way is not found, and what a tactic expands to or runs is not read. A count of `sorry` in
  the text is not a statement about axioms.
- The index against the papers. F2 checks that a name the index lists is declared in the file it gives, not
  that the declaration is the paper's item, and not that the item is in the paper.
- What a bullet of `docs/departures.md` is about. F1 finds the items whose printed numbers a bullet writes; 9
  of the 20 write none: the 6 on all papers, which have a line for each folder or file their code runs name,
  and 3 on one paper, which have nothing under them. The declarations under the other 11 are the index's for
  the number, not a reading of which of them the difference touches.
- The plugin's three scripts are not run in CI, which regenerates the posters and compares bytes
  (`.github/workflows/posters.yml`). That every recorded name is a literal, that two hash seeds give the same
  bytes, and that every link lands were last checked by hand; `../PLAN.md` says when.

## Files

| Path | What |
|---|---|
| `gen-diagrams.py` | the generator: finds `src/d_*.py`, writes the posters and `manifest.json` |
| `manifest.json` | each poster's file, title, counts and anchors: the registry of the links between posters |
| `src/lat.py` | the reader of the folder: libraries, files, declarations, the README's tables, the compared theorems and their chains, `docs/INDEX.md`, `docs/departures.md` and `proof/QLStatement/README.md`, names, imports, the comments of a file and the keys of cited works in them; and `read_tactics` and `read_refs`, the checked readings of `src/lean-tactics.json` and `src/lean-refs.json` |
| `src/d_r1_compared.py`, `src/d_r2_tree.py`, `src/d_r3_paper4.py`, `src/d_r4_paper3.py`, `src/d_r5_paper2.py`, `src/d_r6_paper1.py`, `src/d_r7_machine.py`, `src/d_r8_details.py`, `src/d_r9_folders.py`, `src/d_f1_departures.py`, `src/d_f2_index.py`, `src/d_f3_programs.py`, `src/d_f4_cited.py`, `src/d_f5_tactics.py`, `src/d_f6_tactic_areas.py`, `src/d_f7_build.py`, `src/d_t1_trace_imports.py`, `src/d_t2_trace_declarations.py` | the posters, each with its recorded expectations |
| `src/lean-tactics.json` | the tactic steps of the folder's Lean files, counted from their text: a derived file, written by `../tools/tactics.py` and never by hand, pinned by `LEAN_TACTICS_SHA256` in `src/lat.py` |
| `src/lean-refs.json` | what a build of the folder and a run of Comparator showed: the constants and declarations by file, the axioms and reach of each compared theorem, `Challenge/` beside the proofs, Comparator's verdicts, the longest chain, and the references among the declarations of the four trusted libraries. A derived file, written by `../tools/lean-refs.py` and never by hand, pinned by `LEAN_REFS_SHA256` in `src/lat.py` |
| `../tools/lean-refs.py`, `../tools/lean-refs.lean`, `../tools/meta-lean-refs.json` | the tool that writes `src/lean-refs.json`; the Lean script it runs in the built checkout; and the commit, toolchain, Mathlib revision and script hash it must find, with the tools and the notes of the run of Comparator |
| `src/tactics.py` | what F5 and F6 share: the families' colours and the bars. Not a poster |
| `../tools/tactics.py`, `../tools/tactic-families.toml`, `../tools/meta-tactics.json` | the tool that writes `src/lean-tactics.json` with the plugin's `count-tactics.py`; the families it sorts by, the plugin's with 37 words and the family `own` added; and the commit, rule, script hash and families hash it must find before it counts |
| `src/paper.py` | the drawing and the checks R3, R4 and R5 share: a paper's start file, statement by statement. Not a poster; a poster's module hands it its records |
| `src/lib.py`, `src/cards.py`, `src/metrics.py`, `src/fonts/` | the drawing library, from riemann-diagrams by way of grh-lean-diagrams |
| `TEXT.md` | whose words are on a poster |
| `../tools/check-pin.py` | whether the folder the posters read has changed past the pin; run daily by `sources.yml` |
| `../.github/workflows/posters.yml`, `sources.yml` | the two checks CI runs |
| `../.github/workflows/release.yml`, `pages.yml`, `../tools/release-pins.py`, `release-notes.py`, `pages-index.py`, `../github-settings` | for a release and a site (`../PLAN.md`, Phase 3); written, not run: there is no release and no site |
| `PAGE.md` | the grey of the light page |
