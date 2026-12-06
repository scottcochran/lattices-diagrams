# Diagrams of the Lean formalization of four papers on lattices

Three generated SVG posters of the folder `lattices/` of
[anthropics/formal-math](https://github.com/anthropics/formal-math). They have clickable links, adapt to light
and dark, and are meant to be opened on their own and zoomed.

No Lean is built to draw a poster and Comparator is not run. The posters are read from the folder at one pinned
commit: its 4,328 Lean files, as text, and the documents beside them. The four papers, PDF files, are linked and
not read.

## The posters

**Start here.**
- [R1](R1-compared-2026.12.06.svg) for what the folder says is checked, and what that rests on in the files
- [R2](R2-tree-2026.12.06.svg) for orientation in the tree
- [R3](R3-paper4-2026.12.06.svg) for what one paper states

| Id | Poster | What it shows |
|---|---|---|
| R1 | [What is compared](R1-compared-2026.12.06.svg) | The four papers as the README lists them, each with the opening of its start file's head. The chain of five files on one statement, `QL.P04.theorem_1_2`: the proposition in `PaperDefs/`, the theorem that states it with `sorry` in `Challenge/`, the comparator configuration that names it, the `Solution/` file, and the theorem of the same name in `proof/`; an arrow from A to B says the text of B names A. Two tables count the same chain for all 385 compared theorems, by paper and by configuration, beside the README's numbers. Four cards quote the README's section "How to check it" and say what this diagram did not check. |
| R2 | [The tree](R2-tree-2026.12.06.svg) | The 12 libraries of `lakefile.toml`, a card each: the comment above its table, whole; the README's line on its folder; files, lines, lines of code and declarations; the `import` lines that leave and enter it. A table of the `import` lines between libraries and to the packages outside the folder, and a card setting the lakefile's comments beside them. Two tables of the 36 folders of `proof/QL`. |
| R3 | [Paper 4, statement by statement](R3-paper4-2026.12.06.svg) | The 30 declarations of `PaperDefs/P04.lean`, a card each with its text and docstring whole, coloured by the heading of the file it stands under: 22 notions in four rows and the 8 propositions below them, each with the Challenge theorem, the configuration and the proof it leads to. 52 arrows: the text of B names A. Above, the file's headings and three paragraphs of its head, quoted; below, a table of the paper's 16 further statements and the three differences `docs/departures.md` lists for the paper, quoted. |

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
| The declarations of `PaperDefs/P04.lean` are the cards, each drawn once, and a card stands below all it names | `PLACE` | R3 |
| The file's headings | `SECTIONS` | R3 |
| The propositions under its last two headings; they are, in order, the propositions of the paper's main theorems in the Challenge file | `STATED` | R3 |
| The names one declaration's text has of another of the file | `EXPECTED` | R3 |
| The files of other folders whose declarations the text names | `OUTSIDE` | R3 |
| The printed numbers under which `docs/INDEX.md` lists the file's declarations; it lists none the file does not declare | `INDEXED` | R3 |
| Unnamed instances of the file, which are not drawn; the bullets of `docs/departures.md` on the paper | `N_UNNAMED`, `N_DEPARTURES` | R3 |
| No two texts overlap, none leaves the canvas, every character is in the embedded fonts, every link lands on a card or on the source at the pin | WARNING | `src/lib.py`, `Canvas.check` |

Beside the build, three scripts of the `proof-posters` plugin are run by hand from the root of the repository:
`check-expectations.py` (every recorded name is a literal), `determinism.py` (two runs under different hash
seeds give the same bytes) and `check-links.py` (every link is to a card or to the source at the pin).

## What is not checked

- Nothing is built. Whether a file compiles, whether a theorem is proved, which axioms it uses: the posters
  quote what the folder's README says and repeat none of it.
- The papers. No PDF is read.
- The reading of names. `Proof.resolve` in `src/lat.py` reads an identifier under the namespaces around a
  declaration and those it opens, and `x.f` by the type the text binds `x` to. It does not know a local
  variable from a declaration of the same name. The 52 arrows of R3 were each read against the file by eye
  once, on 2026.12.06; no build has confirmed them.
- The declaration reader. It finds a declaration by its keyword at the start of a line. How many of the 89,297
  it finds are misread, and how many it misses, is not known; grh-lean-diagrams' reader, from which it is
  taken, misread 15 of 23,243 there.
- CI. There is none yet; the posters in the tree are the generator's output as of the last run by hand.

## Files

| Path | What |
|---|---|
| `gen-diagrams.py` | the generator: finds `src/d_*.py`, writes the posters and `manifest.json` |
| `manifest.json` | each poster's file, title, counts and anchors: the registry of the links between posters |
| `src/lat.py` | the reader of the folder: libraries, files, declarations, the README's tables, the compared theorems and their chains, names, imports |
| `src/d_r1_compared.py`, `src/d_r2_tree.py`, `src/d_r3_paper4.py` | the posters, each with its recorded expectations |
| `src/lib.py`, `src/cards.py`, `src/metrics.py`, `src/fonts/` | the drawing library, from riemann-diagrams by way of grh-lean-diagrams |
| `TEXT.md` | whose words are on a poster |
| `PAGE.md` | the grey of the light page |
