# Whose words are on a poster

Every sentence on a poster is one of four kinds: quoted from the folder, computed at build time, framing written
here, or an interpretation written here that the build guards. This document says which is which, so that a
reader can tell the folder's words from this repository's. The folder is `lattices/` of
[anthropics/formal-math](https://github.com/anthropics/formal-math) at the pinned commit; `../NOTICE` gives its
licence. Nothing on a poster is quoted from a paper: the papers are not read.

## 1. Quoted from the Lean files

| What | Where it is drawn | How it is marked |
|---|---|---|
| A declaration's text, whole, comments and blank lines left out | R3, the Lean panel of every card; R1, band 2, the proposition and the Challenge theorem | a white panel in the code face, wrapped; a wrapped line continues four columns in |
| A theorem's statement, and the count of the lines of its proof | R1, band 2, the card "The proof" | the same panel; the line in grey italics is the diagram's |
| The `import` line of a Solution file for the example | R1, band 2 | the same panel, the other lines counted in grey italics |
| A docstring, whole | R3, every card, in italics | italics; its paragraphs joined |
| A docstring's first paragraph | R1, band 2; R3, the table of band 3 | italics, or a table cell; abridged at 420 or 230 characters with " …" |
| The paragraphs "What the paper proves" and "What is assumed" of a start file's head | R1, band 1, as bullets; R3, band 1, whole | bullets under the bold label, abridged with " …" on R1; a card with the pill "quoted" on R3 |
| The paragraphs "Conventions" and "Where things are" of the head of `PaperDefs/P04.lean` | R3, band 1 | cards with the pill "quoted" |
| The headings of `PaperDefs/P04.lean` | R3: the table of band 1, the legend, a statement's pill | as written |
| The comment at the head of a Solution file | R1, band 2, in italics | italics |

Markdown emphasis is dropped and line breaks become spaces. Nothing else is changed.

## 2. Quoted from the documents

| What | From | Where |
|---|---|---|
| A paper's title, start file and file name | `README.md`, the table "The papers" | R1, band 1; R3, the subtitle, in quotation marks |
| The numbers of main and further statements | the same table, and "What is formalized" | R1, band 3, the columns headed "README" |
| Three paragraphs of "How to check it" | `README.md` | R1, band 4, cards with the pill "quoted" |
| The first paragraph of "Not formalized, or formalized weaker than printed" | `README.md` | R3, band 1, the card "Conventions", after the words "The README" |
| The line on a folder | `README.md`, the table "How the files are laid out" | R2, a card's first bullet and the header of band 3, in quotation marks |
| The comment above a library's table, whole | `lakefile.toml` | R2, a card's line in italics; the pill takes its first word where that is "Trusted" or "Untrusted" |
| A configuration, as its JSON reads, the list of names cut | `comparator-papers2to4.json` | R1, band 2, a code panel |
| The heading a Challenge theorem stands under | `Challenge/*.lean` | R1, the tables' headers; R3, a statement's bullet, in quotation marks |
| The printed numbers a declaration is listed under | `docs/INDEX.md` | R3, a card's footer, after "Index" |
| The three bullets on paper 4 | `docs/departures.md` | R3, band 3, a card titled "… quoted" |

## 3. Computed

Numbers and lists filled into a sentence at build time. The wording is this repository's; the data is the
files'.

- Counts of files, lines, lines of code, declarations by keyword, `import` lines, compared theorems.
- Every cell of R1's two tables that is not headed "README", and every number of "What the reader of this
  diagram checks".
- On R2: every number of a card's bullets and footer, the whole table of imports, both tables of folders, and
  the card "The lakefile's comments, beside the import lines".
- On R3: the table of headings, the table of names of other files, the footer of every card (file and line,
  "Names of"), the chain under a statement (the Challenge theorem, its number among the configuration's, the
  proof's file, line and length), every arrow, and the table of further statements but for its docstring column.
- The colour of a card: on R1 the paper or the library, on R2 the library (`PAPER_ACCENT`, `LIB_ACCENT` in
  `src/lat.py`), on R3 the heading of the file (`SECTIONS`). The hues carry no meaning.
- The file and line at the foot of a card, and the link to it.

## 4. Written for this repository

Framing: titles, subtitles, band headings and the paragraph under each, legends, the "Sources" and "State drawn"
lines, and the caveats that no Lean was built, that Comparator was not run, and that the papers are not read.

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

## 5. Relations the source does not state

- **An arrow on R3**, and the arrow from the proposition to the proof on R1, is inferred: the text of one
  declaration, after its own name, holds an identifier that `Proof.resolve` (`src/lat.py`) reads as the other.
  It looks under the namespaces around the declaration and under the declaration's own name, then under the
  namespaces it opens; a name `v.f` it reads as `T.f` where the text or a `variable` line binds `v : T`. Lean's
  own resolution is not run. The pairs are recorded in `EXPECTED`, and R3's 52 were read against the file by eye
  on 2026.12.06.
- **The other arrows of R1's chain** are of four kinds, each stated in the files: the Challenge theorem writes
  the proposition as `_root_.P`; the configuration lists the theorem's name and names the Challenge and Solution
  modules; the Solution file has an `import` line for the proof's file.
- **A statement's tier** (main, further, on the machine) is the heading its Challenge theorem stands under, and
  for the machine the Challenge file. The README gives counts by tier, not the names.
- **The proof of a compared name** is the one declaration of that full name outside `Challenge/`. Comparator's
  own pairing, by the configuration's modules, is not run.
- **What a lakefile comment "says a library imports"** is read by a pattern: "It imports A and B." or "that
  import A alone". A comment in other words is read as saying nothing, and its library has no row in `BEYOND`.
- **The placing of R3's cards** is the diagram's (`PLACE`): a card below all it names, the statements grouped by
  what they name and not in the file's order.

## 6. What is not used

The four papers. The bodies of proofs beyond the names in them, and the comments inside proofs. Of `docs/`,
only the sections on paper 4, on R3. `proof/QLStatement/README.md`, `PaperDefs/README.md` and the other READMEs
inside the folder are read by no poster yet. `.github/` of the repository, with the Comparator and nanoda
commits its CI uses, is not read. No file of another project of anthropics/formal-math is read.
