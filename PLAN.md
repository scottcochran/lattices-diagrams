# Development plan

Written 2026.12.06. Phase 1 is built: the reader and the posters R1, R2, R3, F1, F2 and T1, at
`LATTICES_COMMIT` = `6bb031d7ec`. Phase 2, the build in CI, runs, but for one test on GitHub. Of Phase 3 the
workflows and tools are written and have not run: no release has been made and Pages is off. Of Phase 4, R4 to R9,
F3 and F4 are built; the links from F4 to the cited works are not, and wait for the custodian (Phase 4h). Phase 5
is built: F5 and F6, from a count of tactic steps made with the plugin's `reading-tactics`. Phase 6 is built: the
folder was built and Comparator run on it, once, by hand, and F7 and T2 draw what they showed. The table "The
source, as counted" was made before the
reader existed, with `wc`, `grep` and a few lines of Python; where the reader has since made a count again, the
table says so, and the rest is to be made again by the reader and recorded in a poster before it is relied on.

This repository is patterned on [grh-lean-diagrams](https://github.com/scottcochran/grh-lean-diagrams), which
draws a Lean proof from the proof's own repository. The method is the same; the source is not. The differences
are under "Decisions" below.

## Goal

Diagrams that let a reader see the Lean formalization of four papers on lattice problems and lattice-based
cryptography, in the folder `lattices/` of [anthropics/formal-math](https://github.com/anthropics/formal-math),
as a structure: what each paper is said to prove, which Lean statement says it, how that statement is checked, and
what the 4,328 Lean files behind it are. Every diagram is generated from that folder at a pinned commit, and its
build fails when the files no longer say what the diagram draws.

## The source, as counted

| What | Count | Counted how |
|---|---|---|
| Lean files under `lattices/` | 4,328, of which 4,118 under `proof/` | `find`; the reader finds 4,328, with 894,634 lines, 650,600 of them lines of code, and 89,290 declarations by keyword (R2; 89,297 before Phase 1b, 89,300 before Phase 6a, `FINDINGS.md`, 12 and 67) |
| Lines of the files under `proof/` | 870,854, comments and blank lines included | `wc` |
| Lines under `PaperDefs/`, `PaperDetails/`, `CryptoDefs/`, `ConsistencyDefs/`, `Challenge/`, `Solution/` | 6,717, 13,892, 1,035, 367, 1,217, 84 | `wc` |
| Files with a `/-! … -/` comment, and with a `# ` title in one | 4,326 and 3,618 of 4,328 | regular expression |
| Files that open with `module` | 4,202 of 4,328 | regular expression |
| Libraries in `lakefile.toml` | 12 | its `[[lean_lib]]` tables; the reader, R2 |
| Theorem names Comparator compares | 385: 185 (`comparator-paper1.json`), 137 (`comparator-papers2to4.json`), 63 (`comparator-machine.json`) | the three JSON files; the reader, R1 `CONFIGS` |
| The same in `README.md` | 385: 132 main statements, 190 further statements, 63 theorems on the machine | its two tables; the reader, R1 `COUNTS` |
| Theorems in `Challenge/` | 185, 137 and 63 lines that begin with `theorem` | `grep`; the reader, name for name against the configurations |
| Files that hold the word `sorry` | 3, all in `Challenge/` | `grep`; the reader counts 385 lines of code there and 0 elsewhere, R1 `N_SORRY` |
| Items of `docs/INDEX.md` | 744 of 14 kinds: 408, 139, 126 and 71 for papers 1 to 4 | regular expression; the reader, F2 `ITEMS`, `KINDS` |
| Differences listed in `docs/departures.md` | 20 bullets in 5 sections, and 2 paragraphs | `grep`; the reader, F1 `SECTIONS` |
| Folders of `proof/QL/` | 36, with 3,187 files; the largest are `P01` (590 files), `Quantum` (340), `Lattice` (172) | `find`; the reader, R2 `FOLDERS`, with `proof/QL.lean` beside them: 3,188 files in the library |
| Folders of `proof/QL/Cited/`, one for each cited work | 20, with 137 files | `ls` |
| Lines of `proof/QL` that hold `-- PAPER` | 2,502; `proof/QLStatement/README.md` says 2,502 theorems | `grep` |
| Commits of formal-math's `main`, and those that change `lattices/` | 41 and 1 (`44431b0`) | `git log` |

The per-paper counts agree: paper 1 has 81 main and 104 further statements in the README, 185 names in its
configuration; papers 2 to 4 have 24 + 35, 19 + 35 and 8 + 16, 137 names in theirs. Since Phase 1a the reader
compares them name for name (R1), and since Phase 1b every file and name of `docs/INDEX.md` against the Lean
files (F2). Not compared: any Lean against a paper.

## Rules the design keeps

As grh-lean-diagrams, word for word but for the names:

1. **Every node is read from the files at build time**, or from a derived file the build checks against them
   (`lean-tactics.json` and `lean-refs.json`: its hash, its commit, and the hash of the files it was read
   from). A diagram's own words are marked as its own.
2. **The arrows are checked.** Each diagram records what it expects, so a change in the source is a failing check,
   never a silent redraw.
3. **The source is pinned.** `diagrams/src/lat.py` records one commit of anthropics/formal-math,
   `LATTICES_COMMIT`. Moving it is deliberate: bump, regenerate, fix what the checks report, never loosen them.
4. **The output is deterministic**, and CI fails on the first byte that differs (Phase 2). The plugin's
   `determinism.py`, which varies the hash seed, is run by hand.
5. **No Lean is built to draw a poster.** Declarations and the names between them are read from the source text,
   never claimed proved or resolved as Lean resolves them. `import` lines are exact. The tactic steps of F5 and
   F6 are counted from the text as well, by a tool outside the generator and CI. `lean-refs.json` alone comes
   from a build and a run of Comparator (Phase 6), made by hand, outside the generator and CI, and a poster that
   reads it says so.
6. **Standard library only** for the posters, on Python 3.12+.
7. **The light page is a grey matched to the content's mean luminance** (`diagrams/PAGE.md`).

And: never loosen a check; never touch a published release or tag; the custodian signs and pushes tags; Pages
and the repository's visibility are the custodian's to decide; stage files by name.

## Decisions

Where this repository departs from grh-lean-diagrams. Decisions 2, 3, 4, 5, 7, 8 and 9 were taken when Phase 1a
was built, as far as three posters take them; 1, 6 and 10 are as noted under each.

1. **The source is one folder of a repository that holds six projects.** The pin is a commit of
   anthropics/formal-math; the posters read `lattices/` and one file outside it,
   `.github/pins/lattices.env` (the Comparator and nanoda commits CI uses for this project). So "the repository
   moved" is the wrong question for the daily check: `main` has 41 commits and one of them changes `lattices/`.
   `tools/check-pin.py` asks whether a commit past the pin changes a path the posters read. The first pin would
   be the head of `main` when the repository is made; `lattices/` and the pins file are the same at
   `6bb031d7ec` as at `44431b0`, the commit that added them. *As built:* the pin is `6bb031d7ec`, the head of
   `main` on 2026.12.06; no poster reads the pins file yet. `tools/check-pin.py` (Phase 2) asks with git, not with the GitHub API: it
   compares the hash of the tree `lattices/` at the pin and at the head of the default branch, which is the
   question exactly, where a list of changed files from the API stops at 300.
2. **The unit is a printed statement, not a file.** grh-lean's documents list files (`CONTENTS.md`) and the
   posters draw files and folders. Here the documents list statements by their printed number: the README's
   table of papers, `docs/INDEX.md`, the comparator lists, and the heads of `PaperDefs/P0n.lean`, which say in
   prose what each paper proves. There is no `GUIDE.md`, `CONTENTS.md`, glossary or `REFERENCES.md`. The R
   posters draw a paper statement by statement; files and folders are counted, and drawn by folder (Phase 4).
3. **The papers are not read.** They are four PDFs in `lattices/papers/`, and the standard library reads no PDF.
   What a paper prints is taken from the Lean files' comments and from `docs/`, which quote it. So a poster
   checks the Lean files against the folder's own documents and never against a paper, and says so; a card
   links to the PDF at the pin. Whether a statement says what the paper says stays the reader's to judge, as
   the folder's README has it.
4. **One chain is drawn on every statement card**: the proposition (`def Theorem_A : Prop` in `PaperDefs/` or
   `PaperDetails/`), the theorem in `Challenge/` that states it with `sorry`, its name in a comparator
   configuration, and the file under `proof/QL/Papers/` or `proof/QL/Named/` that `Solution/` imports for it.
   The build fails where a link of the chain is missing or doubled. This is the check grh-lean-diagrams has no
   counterpart for, and the one the first posters are for.
5. **One set, quoting with attribution.** The folder is under the Apache License 2.0 and its `NOTICE` says the
   papers are included under it. `NOTICE` here names Anthropic, PBC and the folder.
6. **No second edition.** There is one text of the proof, so grh-lean-diagrams' F4 has no counterpart.
7. **The plugin is used, not copied**, pinned to the tag `proof-posters-v0.5.0` of riemann-diagrams (plugin
   version 0.5.0), as grh-lean-diagrams pins it. The drawing library (`lib.py`, `cards.py`, `metrics.py`, the
   fonts, `tools/`) is copied from grh-lean-diagrams with its licence headers; `grh.py` is not, and `topic.py`
   only where a folder is drawn file by file. *As built:* so; `topic.py` is not copied.
8. **The reader is new.** `lat.py` keeps `grh.py`'s rules for a declaration and its signature, and learns what
   these files have that grh-lean's do not: the `module` line, the import forms (`public import` 11,220 lines,
   `import` 11,041, `public meta import` 126, `meta import` 7, `import all` 7), `@[expose] public section`,
   names written from `_root_`, and theorems declared under their full name (`theorem QL.P02.theorem_A`). Not
   yet known: how many declarations it misreads. grh-lean-diagrams' reader misread 15 of 23,243. *As built:*
   it finds 89,297 declarations by keyword, and for the 385 compared names exactly one proposition and one
   theorem each, which is the one test it has had. It resolves a name under the namespaces around a declaration
   and those it opens, and field notation by the bound variable's type (`Proof.resolve`).
9. **An anchor is a name of the source**: a statement's full Lean name (`QL.P02.Theorem_A`), a module name, a
   folder's, or a cited work's key (`Reg09`).
10. **The fonts are checked before the first poster.** The comments use characters (`«»`, `𝒪`, `𝒟`, `η`, `Õ`,
    subscripts) that may be outside the embedded subset; a missing one is a WARNING, fixed in
    `tools/build-fonts.py`. *As built:* R1, R2 and R3 drew no character outside the subset copied from
    grh-lean-diagrams, so the fonts are that repository's, unchanged. R4 drew 4 that were (`𝐀`, `𝐛`, `𝐫`, `𝐬`);
    the fonts were rebuilt with 19 more characters (Phase 4a, below).

## Phases

### Phase 1: the first posters

The reader, the card and arrow code, the generator, the manifest and the links, with six posters read from files
alone. R1, R2 and R3 are Phase 1a; F1, F2 and T1 are Phase 1b. Both are built.

- **R1, what is compared.** The four papers, each with its title, its main and further statement counts, and its
  start file; the three comparator configurations with their counts and the three permitted axioms; and the
  chain of decision 4 as a figure. Records the counts by paper and by configuration, and fails unless the
  README's tables, the three JSON files, the theorems of `Challenge/` and the propositions of `PaperDefs/` and
  `PaperDetails/` give the same 132, 190 and 63, name for name.
- **R2, the tree.** The 12 libraries of `lakefile.toml` with what its comments call trusted and untrusted, the
  files and lines of each, and a table of the `import` lines between them; below it the 36 folders of
  `proof/QL/` with files and lines. Fails unless each library imports only what its README says it imports
  (`CryptoDefs` Mathlib and Batteries alone, `PaperDefs` Mathlib and `CryptoDefs`, `Solution` the proofs and
  nothing of its own).
- **R3, paper 4 statement by statement.** Its 8 main statements as full cards: printed number, the doc comment,
  the signature, the chain. The smallest paper, so the card is settled here. Arrows where one statement's text
  names another proposition or a notion defined in the same file; `EXPECTED` records them.
- **F1, where the Lean statements differ from the papers.** `docs/departures.md` bullet by bullet, 20 in 5
  sections, each with the statements and files its code runs name, found in the source; the two items it says
  are not formalized. Fails on a code run that names nothing.
- **F2, the index by printed number.** The 744 items of `docs/INDEX.md` by paper and kind, and for each where it
  is stated: `PaperDefs/`, `PaperDetails/`, `proof/QLStatement/`, or `proof/QL/` alone. Fails unless every file
  the index names exists and every declaration it names is declared in that file. This is the largest check of
  the first phase, and the reader's hardest test: the index abbreviates names (`QL.` and `P0n.` left out).
- **T1, the longest chain of imports** up to `Solution`.

**Done when** all six build clean at the pin, their recorded expectations are what the files give, the output is
byte-identical over two runs with different hash seeds, every link lands, and each was looked at in both themes.

**Phase 1a, done 2026.12.06.** R1, R2 and R3 at `LATTICES_COMMIT` = `6bb031d7ec`, 3400 pixels wide: 57 cards
and 57 arrows in all (12 and 5, 12 and 0, 33 and 52). The generator exits 0 with no WARNING, ERROR or NOTE. The
plugin's scripts, run by hand at plugin version 0.5.0: `check-expectations.py`, 24 expectations under 22 of 22
names, all literals; `determinism.py`, 4 files byte-identical over 2 rounds (`PYTHONHASHSEED` 0 and 1);
`check-links.py`, 287 links, 214 to the source at the pin, 66 within a poster, 7 to another poster. Each poster
was rendered with Chromium and looked at in the light and the dark theme.

How the three differ from their entries above:

- **R1** follows one statement, `QL.P04.theorem_1_2`, through the chain as a figure of five cards, and counts
  the chain for all 385 in two tables. The reader raises on a missing or doubled link, so the poster's records
  are counts (`COUNTS`, `CONFIGS`, `WHERE`, `AXIOMS`, `N_SORRY`, `N_AXIOM`) and the example's five arrows.
- **R2** does not fail on a library that imports more than its comment says: it records the difference,
  `BEYOND`. `PaperDefs` and `PaperDetails` import modules of Batteries, which their comments do not name
  (`FINDINGS.md`, 4). The plan's "what its README says it imports" was wrong on the source: the sentences are
  comments of `lakefile.toml`.
- **R3** draws all 30 declarations of `PaperDefs/P04.lean`, not the 8 statements alone: 22 notions and the 8
  propositions, with 52 arrows, 29 between notions and 23 into statements. A statement card has the text and
  the docstring whole; the printed number is in the docstring and in the footer's "Index", from
  `docs/INDEX.md`. The full graph proved readable at this size, so the fallback of a table of notions was not
  needed. Each of the 52 arrows was read against the file by eye. The statements are placed by the notions
  they name, not in the file's order.

Not done in Phase 1a, and not checked: F1, F2 and T1; any CI; the reader on papers 1 to 3 beyond the counts and
chains of R1; `tools/measure-page.py`, which needs `rsvg-convert` (the page was measured with Chromium,
`diagrams/PAGE.md`); the repository on GitHub, which did not exist when this was written.

**Phase 1b, done 2026.12.06.** F1, F2 and T1 at the same pin, 3400 pixels wide, with R1, R2 and R3 built again:
185 cards and 161 arrows in the six (F1 23 and 0, F2 0 and 0, T1 105 and 104). The generator exits 0 with no
WARNING, ERROR or NOTE. The plugin's scripts, run by hand at plugin version 0.5.0: `check-expectations.py`, 39
expectations under 36 of 36 names, all literals; `determinism.py`, 7 files byte-identical over 2 rounds
(`PYTHONHASHSEED` 0 and 1); `check-links.py`, 1,392 links, 1,262 to the source at the pin, 66 within a poster,
64 to another poster. Each of the three was rendered with Chromium and looked at in the light and the dark
theme, in parts: no one of them was read whole at full size.

How the three differ from their entries above:

- **F1** does not find "the statements its code runs name": the document's 9 code runs name folders, one file
  and the pattern `…_detailed`, not statements. A bullet is tied to declarations through the printed numbers
  it writes instead: each must be the number of exactly one item of the paper's index (`REFERS`, 21 numbers in
  11 bullets), and the card lists what the index gives for the item. 9 bullets write no number. The index marks
  five items "not stated", not two; the card says which (`FINDINGS.md`, 14).
- **F2** lists all 744 items, each with the first declaration the document gives, not a count alone. The check
  the plan called the reader's hardest test holds for all 993 files and 5,207 names, after the reader was
  changed: it had missed 3 declarations whose keyword stands on the line after the modifiers (`FINDINGS.md`,
  12), and it now takes a name the file does not declare by keyword for a field of a structure or class of the
  file (88 names). Band 3, the index beside the compared propositions, was not in the plan.
- **T1** runs "up to `Solution`" and one file past it: the longest chain ends at `scripts/PrintAxioms.lean`,
  which is in no library and imports `Solution`. 105 cards in rows of six. 78 of the files have a title and
  no paragraph under it, so most cards are a title and counts.

The reader, `diagrams/src/lat.py`, has since Phase 1b: `Proof.index(paper)`, each item with its files, names
and the declarations found; `Proof.departures()`, the sections of `docs/departures.md`; `File.headings()` and
`File.under(decl)`; and the declaration on the line after its modifiers. R2's count of declarations moved from
89,297 to 89,300 with it, and R2 and the manifest were regenerated; R1 and R3 came out byte for byte as before.

Not done in Phase 1, and not checked: any CI; whether an item of the index is the paper's item of that number;
which declarations the dots of the index stand for; `proof/QLStatement/README.md`; `tools/measure-page.py`,
which needs `rsvg-convert` (F1, F2 and T1 were measured with Chromium as R1 to R3 were, `diagrams/PAGE.md`,
and come out four to six levels darker than the page); the repository on GitHub,
which still did not exist.

### Phase 2: the build in CI

`posters.yml` checks out anthropics/formal-math at the pin, sparse (`lattices/` without `papers/`, and
`.github/pins/lattices.env`), regenerates with Python 3.12 and fails on a WARNING, an ERROR or a byte that
differs. `sources.yml` runs `tools/check-pin.py` daily (decision 1). The folder is 65 MB on disk, 59 MB without `papers/`.

**Done when** a pull request with a stale poster and one with a failing expectation have each been seen to fail
on a throwaway branch, and the pin check has run once by hand.

**Phase 2, built 2026.12.06; one test open.** `posters.yml` and `sources.yml` are on `main`, with
`tools/check-pin.py`. On GitHub: `posters.yml` passed on the push of commit `88b4857` (run 47700589124, 19
seconds), and `sources.yml`, started by hand, passed (run 47700609188: the head of `main` of
anthropics/formal-math is the pin).

How it differs from the entry above:

- **The checkout holds `papers/`.** The reader checks that each paper the README's table names is a file, so
  the sparse checkout is `lattices/` whole. `.github/pins/lattices.env` is not checked out: no poster reads it.
- **`tools/check-pin.py` asks with git, not the GitHub API** (decision 1). It needs no token.

Seen by hand, in a scratch workspace with the workflow's own steps and a sparse checkout as the workflow makes
it: the build clean under Python 3.12.3 and 3.13.18; a poster with one character changed and committed fails
the byte comparison; `ITEMS` of F2 changed by one fails the generator with ERROR. `check-pin.py` against a
scratch copy of `lat.py`: at the pin, exit 0; 3 commits past a pin with the tree unchanged, exit 0; a folder
changed by 6 of 38 commits, exit 1; a pin that names no commit, exit 1.

Open: the two failures have not been seen on GitHub. That takes a throwaway branch and a pull request or a run
by hand on it, and the session that built this was not asked for either; asked later that day, the custodian
said not to run it. CI does not run the plugin's
`check-expectations.py`, `determinism.py` or `check-links.py`: the plugin is not in this repository.

### Phase 3: releases and a site

As grh-lean-diagrams' Phase 3: a release is an annotated, signed `vMAJOR.MINOR.PATCH` tag on `main`, pushed by
the custodian, never moved, and a workflow builds from the tag, writes `pins.json` and `SHA256SUMS`, and
publishes the SVGs as assets; a Pages workflow serves them. A published release is not edited: one found wrong
gets a successor tag. The numbers mean:

| Part | When it changes | What a reader of a cited poster has to do |
|---|---|---|
| MAJOR | The checks change: what a poster is verified against, or Phase 6 replaces arrows read from text with references Lean records | Re-read every poster: the arrows may mean something else |
| MINOR | `LATTICES_COMMIT` moves, a poster is added or removed, or an `EXPECTED` or `PATH` changes | Re-read the posters the tag message names |
| PATCH | Layout, wording or library changes; the pin and every `EXPECTED` and `PATH` unchanged | Nothing: the same cards and arrows, drawn again |

Before 1.0, releases stay at `0.x`. The first release, `v0.1.0`, would be the posters on `main` when it is cut;
on 2026.12.06, asked, the custodian said not yet.

- **`release.yml`** runs on a pushed `v*` tag. It refuses a tag that is not the custodian's, not annotated, not
  `vMAJOR.MINOR.PATCH` or not on `main`; runs `posters.yml` on the tag; writes `pins.json`
  (`tools/release-pins.py`: the tag, `LATTICES_COMMIT` and the commit it resolves to, the folder, this
  repository's commit, the Python, the run) and `SHA256SUMS`; creates the release with the SVGs, the two files
  and notes (`tools/release-notes.py`); then calls `pages.yml`.
- **`pages.yml`** publishes one release to GitHub Pages: the tag's SVGs at their paths in the tree, `pins.json`,
  and an index (`tools/pages-index.py`: `diagrams/README.md` at the tag, rendered, above the list of posters).
  It checks every file against the release's `SHA256SUMS` before it deploys, and reads `pins.json` back from
  the live site afterwards, failing unless it names the tag.
- **The site is public.** A Pages site is public even while the repository is private. Switching Pages on
  publishes nothing; the first release deployed publishes its posters, its `pins.json` and the rendered
  `diagrams/README.md`. Both steps are the custodian's to decide. `github-settings` has the calls, and makes
  the Pages calls only when run with the argument `pages`.
- **While Pages is off, a release's last job is expected to fail.** `release.yml` calls `pages.yml` after it
  has created the release; with Pages off the deploy job should fail and the release stand, with its assets.
  Running `pages.yml` by hand with the tag, once Pages is on, publishes it. Not seen: no release has been
  made.

**Written 2026.12.06, not run.** `release.yml`, `pages.yml`, `tools/release-pins.py`, `tools/release-notes.py`,
`tools/pages-index.py` and `github-settings` are grh-lean-diagrams' files, with this repository's pin and
names; `release-pins.py` and `release-notes.py` are rewritten for one pin and no derived file. Tried by hand, in
a scratch clone with a scratch tag that was pushed nowhere: `release-pins.py` writes the pins and refuses a pin
other than the one `lat.py` assigns; `SHA256SUMS` over the 6 SVGs and `pins.json` checks; `release-notes.py`
writes the notes from the tag's message. Not tried: `pages-index.py`, which asks GitHub's Markdown API;
`github-settings`, of which only the shell syntax was checked; either workflow. No tag exists.

### Phase 4: the other papers, and the proof from the inside

- **R4 to R6**, papers 3, 2 and 1 statement by statement: 19, 24 and 81 main statements. Paper 1 is one card
  for each of its five parts and for `Cases`, with the statements listed inside, unless 81 full cards prove
  readable. R3 is 3400 × 5500 pixels for 30 declarations; 81 statements with their notions would be several
  times that, so paper 1 is drawn by part. All three are built (Phases 4a, 4b and 4c, below). R6 came out as
  a card for each of the nine files and one table of the 81 statements, not as statements inside the cards.
- **The further statements**, 190 in `PaperDetails/`: counted on R1; a poster for each paper where the
  `…_detailed` forms are to be read beside the statements they detail. Built as one poster for the four
  papers, R8 (Phase 4e, below): every statement a row, every `X_detailed` a row beside its `X` with counts of
  both. The two texts of a pair side by side are not drawn.
- **The machine.** `CryptoDefs/` (7 files, 1,035 lines) file by file, with the 63 theorems of
  `Challenge/Machine.lean` that tie it to Turing machines and circuits. Built as R7 (Phase 4d, below), with
  the 6 files of `ConsistencyDefs/`, which hold the textbook notions the theorems are stated against.
- **The folders of `proof/QL/`**, as grh-lean-diagrams' R8 to R11 draw sections: one poster with 36 cards and a
  table of imports first; a folder from the inside where one turns out to matter. `P01` has 590 files. The first is built as R9
  (Phase 4f, below); no folder is drawn from the inside.
- **The cited works.** The 20 folders of `proof/QL/Cited/`, the keys and their differences listed in
  `proof/QLStatement/README.md`, and which papers' statements import each. Then links to the works with
  `proof-posters:linking-papers` and `diagrams/src/papers.toml`. The bibliographies are in the PDFs, so the
  list of works is typed from them once and said to be. The first half is built as F4 (Phase 4h, below). The
  links are not: no PDF is read by a poster or by whoever draws one here, so there is no `papers.toml` and F4
  links no work. It is for the custodian to type the list from the papers, or to say that it may be read.
- **The statements on explicit programs.** `proof/QLStatement/README.md` has a table of lines by tier and
  folder (22,322, 15,148 and 25,389 in all) and a list of the files of the main theorems; a poster draws it and
  fails unless the counts are the reader's. Built as F3 (Phase 4g, below), with the README's table of the forms
  of the clause.

**Phase 4a, done 2026.12.06.** R4, paper 3 statement by statement, at `LATTICES_COMMIT` = `6bb031d7ec`: 3400 ×
11,602 pixels, 54 cards and 76 arrows, with the six posters of Phase 1 built again. The generator exits 0 with no
WARNING, ERROR or NOTE. The plugin's scripts, run by hand at plugin version 0.5.0: `check-expectations.py`, 48
expectations under 37 of 37 names, all literals; `determinism.py`, 8 files byte-identical over 2 rounds;
`check-links.py`, 1,767 links, 1,609 to the source at the pin, 94 within a poster, 64 to another poster. R4 was
rendered with Chromium and looked at in the light and the dark theme. What was done, and what moved with it:

- **`diagrams/src/paper.py`** holds what R3 and R4 share: the three bands, the cards, the checks. A poster's
  module keeps its records and three pieces of wording about its paper (`reading`, `key`, `UNNAMED`) and hands
  them over in `build()`, so that every record is read in the module that makes it, which
  `check-expectations.py` requires. R3's SVG was byte for byte the same after the move, before the fonts
  changed.
- **`AMONG`**, a new record: the declarations under a heading of statements that are not propositions. Paper 3
  has two (`FINDINGS.md`, 17); R3 records none, and one appearing there fails its build.
- **The reader, `Proof.resolve`.** The 76 arrows were each read against `PaperDefs/P03.lean` by eye. The reader
  had given 74: it missed `A.FindsInLinearTime` and `Alg.FindsInLinearTime`, field notation on a variable
  with a capital letter bound without brackets (`FINDINGS.md`, 19). It now reads `v : T` bound with or without
  brackets for any `v`, and keeps the guess by the one visible namespace for a lower-case `v` that nothing
  binds. The records of R1 and R3 hold unchanged. What the by-eye reading did not do: look for a name of
  Mathlib or Lean that a declaration of the file shadows, beyond the names the reader returned.
- **The fonts were rebuilt.** R4 drew 4 characters that were in no embedded face. `WANT` in
  `tools/build-fonts.py` has 19 more, every character of `PaperDefs/`, `PaperDetails/`, `Challenge/`,
  `Solution/`, `CryptoDefs/`, `ConsistencyDefs/` and `docs/` at the pin that it lacked. One of them, `ᗮ`
  (U+15EE, 4 times in `PaperDefs/`), is in none of the four source fonts and would still be a WARNING; no
  poster draws it yet. Every poster embeds the fonts, so the bytes of all six earlier posters changed with no
  change to what they draw; a rebuild with `WANT` unchanged had given the same font files byte for byte.
- **A gutter's arrows spread over its width** (`cards.arrows`): they were set within 56 pixels whatever the
  gutter. R4's gutters are 96 pixels, since the one between its second and third statement carries up to 18
  arrows; R3's are 64 and its arrows are where they were.
- **A wrong sentence was caught by counting, not by the build.** R4's key card said `Theorem_20_1` names the
  most notions of any statement; `Theorem_A` names seven to its six. The sentence is now computed, and the
  build fails if `Theorem_20_1` comes to name the most.
- Paper 3's ids: R4 is paper 3 as the plan had it; open item 3, below, was not taken up.

**Phase 4b, done 2026.12.06.** R5, paper 2 statement by statement, at the same pin: 3400 × 11,874 pixels, 60
cards and 80 arrows, with the seven earlier posters built again. The generator exits 0 with no WARNING, ERROR or
NOTE. By hand at plugin version 0.5.0: `check-expectations.py`, 58 expectations under 38 of 38 names, all
literals; `determinism.py`, 9 files byte-identical over 2 rounds; `check-links.py`, 2,144 links, 1,949 to the
source at the pin, 129 within a poster, 66 to another poster. R5 was rendered with Chromium and looked at in the
light and the dark theme. Paper 2's file differs from those of papers 3 and 4 in three ways, and `paper.py` and
the reader took each; R3's and R4's SVGs were byte for byte the same after the changes:

- **A 24th main statement that the file does not declare** (`FINDINGS.md`, 21). `ELSEWHERE`, a new record,
  names it and its file; it is drawn as a grey card after the file's statements, with its chain, and the build
  checks that its text names nothing of the file.
- **A declaration outside the namespace** (`FINDINGS.md`, 22): a key of `PLACE` may be a whole name. The check
  that every declaration is in the namespace is gone from `paper.py`; `PLACE` holds what it held, since R3 and
  R4 record no whole name and a declaration outside their namespaces would match no key.
- **Headings below the opening of a module comment** (`FINDINGS.md`, 24): `File.headings` takes them, and
  `STATED` may have a heading of level 3 for a key. Band 1 counts the statements by the heading of level 2
  above.
- The 80 arrows were each read against `PaperDefs/P02.lean` by eye, and were what the reader gave. Not looked
  for: a name of Mathlib or Lean that a declaration of the file shadows.
- The notions stand in six columns by subject and the gutters are 128 pixels: with the first placing, by the
  file's order, one gutter carried 30 arrows; it now carries 23, the most of any.
- No character of R5 was outside the fonts.

**Phase 4c, done 2026.12.06.** R6, paper 1 by part, at the same pin: 3400 × 6,836 pixels, 12 cards and 11
arrows, with the eight earlier posters built again. The generator exits 0 with no WARNING, ERROR or NOTE. By hand
at plugin version 0.5.0: `check-expectations.py`, 67 expectations under 39 of 39 names, all literals;
`determinism.py`, 10 files byte-identical over 2 rounds; `check-links.py`, 2,418 links, 2,221 to the source at
the pin, 129 within a poster, 68 to another poster. R6 was rendered with Chromium and looked at in the light and
the dark theme.

- **R6 is its own module**, `d_r6_paper1.py`, not a fourth use of `paper.py`: paper 1's start file declares
  nothing and eight files declare 350 names (`FINDINGS.md`, 26). A card is a file, an arrow an `import` line, a
  row of a table a statement. The arrows are exact, so nothing was read by eye for them.
- **`NAMED`**, a new record: how many declarations of each file the text of each of the eight files names, as
  the reader reads a name. **Not read against the files by eye**; the poster, `diagrams/README.md` and
  `diagrams/TEXT.md` say so. What it would take: the 350 declarations, each as R3 to R5 were read.
- **Not drawn:** the 269 declarations of the eight files that state no main theorem, one by one; the arrows
  between declarations; the 104 further statements of `PaperDetails/P01/`, which each card counts for its file.
  A poster for one part, drawn as R3 draws paper 4, is possible for `PartOne` (7 declarations), `PartThree`
  (19) and `PartFour` (21) as they are, and is not planned until one is wanted.
- **Two arrows on one line** (`FINDINGS.md`, 32). R6's first drawing had one such place; a count over the
  committed SVGs found 4 on R4 and 5 on R5. `cards.arrows` has `lane_order`: in a lane, an arrow that comes
  down where another goes on down is drawn above it. `Canvas.check` warns of two arrows less than 3 pixels
  apart that run beside each other for more than 1; with the old order it gives the 10 warnings, with the new
  none. The bytes of R4 and R5 changed in 10 and 15 paths, those of R3 and T1 in none.
- **A table's column rules stop at a group row** (`Canvas.table`), whose label runs across the columns. R6 is
  the first poster with group rows; the tables of the others are byte for byte as they were.
- No character of R6 was outside the fonts.

**Phase 4d, done 2026.12.06.** R7, the machine, at the same pin: 3400 × 8,262 pixels, 18 cards and 20 arrows,
with the nine earlier posters built again. The generator exits 0 with no WARNING, ERROR or NOTE. By hand at
plugin version 0.5.0: `check-expectations.py`, 77 expectations under 40 of 40 names, all literals;
`determinism.py`, 11 files byte-identical over 2 rounds; `check-links.py`, 2,776 links, 2,568 to the source at
the pin, 129 within a poster, 79 to another poster. R7 was rendered with Chromium and looked at in the light and
the dark theme.

- **R7 is drawn as R6 is**: a card is a file, an arrow an `import` line, a row of a table a heading or a
  theorem. Its module is `d_r7_machine.py`, with the records `PLACE`, `EXPECTED`, `COUNTS`, `KINDS`,
  `SECTIONS`, `WHERE`, `NAMED`, `N_DOTTED` and `SAID`. `ConsistencyDefs/` was added to the plan's entry: the
  63 theorems are stated on its notions as much as on the machine's.
- **The names of the 63 theorems were read against `Challenge/Machine.lean` by eye**, theorem by theorem,
  each with the names the reader gave for it. The reading found five kinds of misreading (`FINDINGS.md`, 37),
  and the reader was changed: `named_in` passes over a name the text binds as a variable where it stands
  alone, a field or argument name before `:=`, and a name after a dot; `resolve` no longer guesses a
  namespace for `v.f` where `v` is bound without a type. The binders are found by `_binders` and `_locals` in
  `src/lat.py`: groups in brackets after a declaration's name or a quantifier, `fun`, `let`, and `{x | …}`. A
  first version took the ascription `(largestExponent c₀ n : ℝ)` for a binder and lost two arrows of R3 and
  R5 that had been read by eye; `_binders` stops at the first group that is not a binder.
- **What the change moved.** The names of 151 declarations of `PaperDefs/`, `PaperDetails/`, `Challenge/`,
  `CryptoDefs/` and `ConsistencyDefs/`, each by losing names. The `EXPECTED` of R1, R3, R4 and R5 hold
  unchanged. Two records were changed to what the reader now gives, each loss traced to its line: R5's
  `OUTSIDE`, `PaperDefs/Common/Lattices` 31 to 30 (a misreading, `PaperDefs/P02.lean:485`); R6's `NAMED`, 8
  names in five files, 5 of them misreadings and 3 right names the reader no longer gives
  (`PaperDefs/P01/PartTwo.lean:188` and `:408`; `FINDINGS.md`, 38). R5 is 19 pixels shorter, 3400 × 11,855.
- **What the reader does not read** is said on R7 and in `diagrams/TEXT.md`, section 5. 29 of the 63 theorems
  write a name after a dot that follows no name (`N_DOTTED`). What those names would add to the counts was
  not counted: `.empty` is `Crypto.Arity.empty` in 5 theorems, and `.size`, `.outProb`, `.prob`, `.compute`,
  `.start`, `.classical`, `.Uses` and `.result` are declarations of the 13 files in 7. Reading them needs the
  type of the expression before the dot, which the text does not give.
- **`File.headings()` joins the lines of a heading.** A heading of `CryptoDefs/` is a sentence that runs over
  two or three lines of the comment; the reader had cut 72 headings of the folder's files at the first line.
  No byte of an earlier poster changed.
- **Not drawn:** the 186 declarations one by one, and what a definition names; the files of `proof/Crypto/`
  (the library on the machine) and of `proof/CryptoConsistency/` beyond the 5 that hold the theorems;
  `proof/QL/Consistency/`. **Not checked:** that a notion of `ConsistencyDefs/` is the textbook's.
- No character of R7 was outside the fonts.

**Phase 4e, done 2026.12.06.** R8, the further statements, at the same pin: 3400 × 12,623 pixels, 5 cards and
no arrows, with the ten earlier posters built again; none of their bytes changed. The generator exits 0 with no
WARNING, ERROR or NOTE. By hand at plugin version 0.5.0: `check-expectations.py`, 87 expectations under 41 of 41
names, all literals; `determinism.py`, 12 files byte-identical over 2 rounds; `check-links.py`, 3,521 links,
3,273 to the source at the pin, 129 within a poster, 119 to another poster. R8 was rendered with Chromium and
looked at in the light and the dark theme.

- **One poster, not four.** The 190 statements are rows of one table, grouped by file; a poster for each
  paper would repeat the same four bands. The module is `d_r8_details.py`, with the records `FOLDERS`,
  `KINDS`, `COUNTS`, `FILES`, `SECTIONS`, `INDEXED`, `WHERE`, `UNPAIRED`, `NAMED` and `SAID`.
- **A pair is made by name**: `X_detailed` beside the main statement `X` of the same paper. 53 of 54 have one
  (`FINDINGS.md`, 42). A statement of paper 2 or 3 or 4 in the column `X` links to its card on R5, R4 or R3;
  paper 1's statements have no card and link to the source alone.
- **Read by eye:** the six one-line detailed forms and `Corollary_9_9_detailed` beside `Corollary_9_9`, to see
  that the lines and the names of band 4 are what the files have. **Not read by eye:** the counts of names of
  the 53 pairs (`NAMED`), and the two sentences that rest on the reader's names: that no detailed form names
  its statement, and that no further statement names a main one. The poster says so.
- **Not drawn:** the texts of a pair side by side; the 1,248 declarations of `PaperDetails/` that are neither
  a statement nor a theorem; the `import` lines among the 170 files; which further statement is a step toward
  which main theorem, which the heads of the start files say in words for paper 1 and no file says in names.
- No character of R8 was outside the fonts.

**Phase 4f, done 2026.12.06.** R9, the proofs by folder, at the same pin: 3400 × 4,818 pixels, 38 cards and no
arrows, with the eleven earlier posters built again. The generator exits 0 with no WARNING, ERROR or NOTE. By
hand at plugin version 0.5.0: `check-expectations.py`, 95 expectations under 42 of 42 names, all literals;
`determinism.py`, 13 files byte-identical over 2 rounds; `check-links.py`, 3,666 links, 3,336 to the source at
the pin, 129 within a poster, 201 to another poster. R9 was rendered with Chromium and looked at in the light and
the dark theme.

- **No arrows.** 388 pairs of folders have `import` lines. The relation is drawn as one table with a row and a
  column for each folder, in the order of the cards, so that every number but those of the one cycle is left of
  the diagonal. `IMPORTS` records all 423 numbers, the 35 of the diagonal included, and `OUTSIDE` the lines out of
  `proof/QL/`; both were written by a script from the reader and are compared whole.
- **A level is the diagram's**, computed from `IMPORTS` and compared with `PLACE`. `CYCLE` records the two
  folders that import each other (`FINDINGS.md`, 45).
- **A card quotes titles**: of the three files of the folder that the most files of other folders import. 3,167
  of the 3,187 files have a title; no document describes a folder.
- **`HOME_ORDER` has R9 before R1 and R2**, so a code run `proof/QL/Papers/` on another poster links to R9's
  card. The bytes of F1, R1, R2 and T1 changed in their links alone.
- **Read against the files otherwise than by the reader:** three numbers, with `grep` over the `import` lines
  (24 lines of `Comb/` for `Tactic/`, 25 of `Minimal/` for `P01/`, 1 the other way). The rest of `IMPORTS` is the
  reader's reading of `import` lines, which is exact.
- **Not drawn:** a folder from the inside; the 3,187 files; the folders inside a folder (`P01/` has 60).
- No character of R9 was outside the fonts.

**Phase 4g, done 2026.12.06.** F3, the statements on explicit programs, at the same pin: 3400 × 5,926 pixels, 5
cards as the manifest counts them (two more are headed "Read"; the commit's message says 7) and no arrows, with the twelve earlier posters built again; their bytes did not change. The generator
exits 0 with no WARNING, ERROR or NOTE. By hand at plugin version 0.5.0: `check-expectations.py`, 107
expectations under 46 of 46 names, all literals; `determinism.py`, 14 files byte-identical over 2 rounds;
`check-links.py`, 3,976 links, 3,612 to the source at the pin, 129 within a poster, 235 to another poster. F3
was rendered with Chromium and looked at in the light and the dark theme.

- **The reader parses `proof/QLStatement/README.md`** (`Proof.programs_readme`), strictly: its sections, the
  items of "Three tiers", the tables of "Lines" and of "The forms of the clause" with their headers, the list
  of main files. A file has `licence` and `own_lines`, its lines after the licence header; `lat.braces` reads
  `a/{b, c}`.
- **The count is made again by a rule the poster states** (`FINDINGS.md`, 48 and 49). The rule was found by
  trying: the first reading, a text is any file with `Text` in its path and a lemma any file under `Lemmas/` or
  `Side/`, did not give the README's numbers; the rule by imports gives all 22. `LINES` is compared with the
  README's cells and with the files, `TIERS` and `COUNTS` with the files.
- **The table of forms is drawn whole**, 39 rows, and each of its 122 names is looked for among the
  declarations of the files its row gives (`FORMS`, `NOT_FOUND`; `FINDINGS.md`, 51). How a path is read is the
  poster's and is said in the header of band 4.
- **Read by eye:** the 4 lines of `Base/Tie/Guest/Clocked.lean` that have the word `stopped`, all comments. The
  121 names found were not read against the files by eye; each is a declaration the reader found by its
  keyword.
- **Not drawn:** which theorem of `proof/QL/` proves a statement of this folder (`FINDINGS.md`, 52); the 520
  files outside the README's list; the sections "What time and memory mean" and "Keys of cited works", the
  second of which is for the poster of the cited works.
- **New record names** in `proof-posters.toml`: `LINES`, `FORMS`, `NOT_FOUND`, `PROGRAMS`.
- No character of F3 was outside the fonts.

**Phase 4h, done 2026.12.06, but for the links.** F4, the cited works, at the same pin: 3400 × 5,671 pixels, 22
cards and no arrows, with the thirteen earlier posters built again; their bytes did not change. The generator
exits 0 with no WARNING, ERROR or NOTE. By hand at plugin version 0.5.0: `check-expectations.py`, 115
expectations under 48 of 48 names, all literals; `determinism.py`, 15 files byte-identical over 2 rounds;
`check-links.py`, 4,193 links, 3,829 to the source at the pin, 129 within a poster, 235 to another poster. F4
was rendered with Chromium and looked at in the light and the dark theme.

- **The reader reads comments.** `File.comments` is a file's lines with all but the comments blanked, and
  `File.citations` the keys in square brackets in them. The first reading took every line, code included, and
  counted `P02` as a key 99 times: a bracket in code opens with a namespace (`simp [Reg09.point]`). Comments
  alone give 68 keys and none of `P01` to `P04`.
- **`Proof.programs_readme` parses "Keys of cited works"** into `differences` and `proofs_only`, and raises if
  the section is not its two sentences. `Proof.documents` lists the 8 Markdown documents of the folder.
- **`KEYS` was written by a script from the reader** and is compared whole; `FOLDERS` and `IMPORTS` were typed
  from the reader's output and compared.
- **Read by eye:** the citations of `Ben18`, `DORS08`, `FHL80`, `Neu17` and `AR05`, with `grep`: 2, 1, 1, 2 and
  3 in brackets, as the reader counts. The other 63 keys were not.
- **Outside brackets.** That reading found `AR05` in comments without brackets; a first count by `grep` gave 5
  and missed the file `AR05Verifier.lean`, whose path the filter matched. `File.mentions` counts every word of
  the shape of a key in comments; `UNBRACKETED` records the 14 keys written outside brackets (383 times) and
  the 2 words in no bracket. The 12 of `AR05` were read by eye, line by line; the others were not.
- **Not done: the links to the works** (`proof-posters:linking-papers`, `diagrams/src/papers.toml`). A link
  needs a work's authors, title and year; the folder gives them for the 4 works cited in proofs only and, in
  the heads of some statement files, for others, and the bibliographies give them for all. The PDFs are not
  read here. Typing 68 entries from the heads alone would leave most without one, so none was typed.
- **Not drawn:** the 137 files of `proof/QL/Cited/` one by one; `proof/QL/P02/Cited/`,
  `proof/QL/Consistency/Cited/` and the 7 files `proof/QL/Named/Cited*.lean`.
- **New record names** in `proof-posters.toml`: `KEYS`, `UNBRACKETED`.
- No character of F4 was outside the fonts.

### Phase 5: how the proof is written

`tools/tactics.py` and `diagrams/src/lean-tactics.json`, with the plugin's `reading-tactics`, as
grh-lean-diagrams' F5 and F6. No build. grh-lean's 805 files took 5 seconds to count; these are 4,328.

**Phase 5, done 2026.12.06.** F5, the tactic steps by family and by word, and F6, the same by library and
folder, at the same pin: 3400 × 4,768 and 3400 × 4,570 pixels, no cards as the manifest counts them and no
arrows, with the fourteen earlier posters built again; their bytes did not change. The generator exits 0 with no
WARNING, ERROR or NOTE. By hand at plugin version 0.5.0: `check-expectations.py`, 127 expectations under 55 of
55 names, all literals; `determinism.py`, 17 files byte-identical over 2 rounds; `check-links.py`, 16 outputs,
all links resolved. `FINDINGS.md`, 60 to 66.

- **The count.** `tools/tactics.py --skill <reading-tactics>` reads the 4,328 files in 23 seconds where it
  was first run and writes `diagrams/src/lean-tactics.json`, 168 kB of summaries: totals, families, the words
  no family holds, attributes, the folder's own tactics, libraries, folders, the spread, the findings, the 24
  longest declarations and the 385 compared theorems. Two runs under different hash seeds gave the same
  bytes. `tools/meta-tactics.json` records the commit, rule 2, the script's hash
  (`d7fa6786fa35…`, the same as grh-lean-diagrams records for plugin version 0.5.0) and the families file's
  hash; the tool stops unless all four hold and no `.lean` file of the checkout differs from the commit.
  `LEAN_TACTICS_SHA256` in `lat.py` pins the file, and `proof-posters.toml` has it as `[[pins.derived]]`.
- **What the build checks without the plugin** (`lat.read_tactics`): the file's hash and commit; the hash of
  the 4,328 files it was counted from, computed again from the checkout; the files of each library; that each
  of the 73 tactic words stands in quotation marks in a `syntax`, `macro` or `elab` at the file and line
  given; that the 385 named theorems are the configurations', each at the file and line of the reader's
  declaration that proves it. It does not count again: CI has no plugin.
- **The families** are the plugin's twelve, with 37 words added that these files write (`replace` 676 steps,
  `grw` 1,619, `field` 378, `by_contra!` 185 the most used), and one family added, `own`. With the plugin's
  file alone, 17,580 steps under 1,135 words were in no family; 12,082 of them were under 57 words the
  folder's files declare as tactics. So `own` is read, not typed: the tool finds every `syntax`, `macro` or
  `elab` of category `tactic`, takes its first quoted word, and stops unless the 73 words it finds are the
  family's. After both, 2,137 steps under 1,041 words are in no family.
- **`unclassified` was read** as a list, every word with 3 steps or more and the 881 with fewer by name:
  the tactics found went into a family; what was left are structure fields (`map_smul'`, `right_inv`),
  hypotheses (`h`, `e`), names with a capital that open a continued line (`Poly`, `Move`), and words not
  told apart from these (`set_option`, `open`, `mod_cast`, `reduce`). The remaining words were not looked up
  one by one in the files.
- **Counted by eye**, each whole, against the tool's list of step words: `QL.Pointer.steps_markC`
  (`proof/QL/Host/Heap/Collect.lean:189`), 188 by eye and 189 by the rule, the one more being the name
  `steps_flag` that opens line 259, a continued line of a term; `QL.P03.theorem_B_asymptotic` (41),
  `QL.LS.atoms.poly` (14), `QL.P04.abstract_polynomialModuli` (8), `QL.P04.corollary_1_4a` (7),
  `QL.P04.corollary_8_3` (5) and `QL.P04.theorem_1_2` (none: a term), where the two agree. `EYE` records the
  tool's figure for all but `atoms.poly`, which the file does not hold.
- **Read by eye, every step** of four words that are also names: `fits` (17 steps, 10 the tactic, 6 a
  structure field and 1 a hypothesis), `entry` (5, 2 the tactic), `powers` (43, 42 the tactic, 1 a field) and
  `push` (15, 13 `push Not`, 1 a field, 1 a function applied). Giving words to families made the rule
  count 13 more steps than with the plugin's file: 9 where a line opens with a word that now has a family and
  `:` or `:=` follows, which the rule had passed over as a field (8 under words of `own`, 1 under `letI`), and 4
  after `with_reducible` and `with_reducible_and_instances`, combinators now, whose next word is read as a
  step (`exact` twice, `rfl`, `assumption`).
- **Trust and left-in**, every step: 385 `sorry`, in the three Challenge files, one in each theorem; none
  elsewhere, and no other word of the two families is written. Not checked against axioms then: there was no
  build. Since Phase 6b F7 has the axioms a build reported.
- **Where a tactic comes from** is stated for the 73 words only, each found in the folder's files at the
  pin. Whether another word is Lean's or Mathlib's was not read from `lean-toolchain` or a Mathlib checkout.
- **Not done:** the join of steps to the 744 items of `docs/INDEX.md`; the steps by paper beyond the folders
  `P01` to `P04`; what the folder's tactics do (their files under `proof/QL/Tactic/`, `proof/QL/Poly/Tactic/`
  and elsewhere are not drawn); a count of the rule's errors beyond the eight declarations and four words
  above.
- **For a release:** `tools/release-pins.py` now records the derived file in `pins.json`, with what it was
  counted with, and stops unless the file hashes to its pin and was counted at the pin's commit;
  `tools/release-notes.py` writes a row for it. As grh-lean-diagrams' do. The first was run by hand with a
  made-up tag and wrote the entry; the second reads a tag's message and was not run. No tag was made.
- **New record names** in `proof-posters.toml`: `TOTALS`, `TOP`, `OWN`, `FINDINGS`, `EYE`, `HISTOGRAM`,
  `LONGEST`. `diagrams/src/tactics.py` is grh-lean-diagrams', with the colours given to the nine families
  that hold the most steps here.
- No character of F5 or F6 was outside the fonts. F6 measures `#dd` against the page's `#ee`
  (`diagrams/PAGE.md`).

### Phase 6: what Lean records, and Comparator

A build of `lattices/` at the pin, made by hand: by the folder's README a little over an hour on 12 cores, with
12 GB of memory and 21 GB of disk. From it `tools/lean-refs.py` writes `diagrams/src/lean-refs.json`: the axioms
each of the 385 theorems reaches, the declarations they use and do not, the references between declarations to
check R3 to R6's arrows against, and a longest chain of declarations (T2). Then Comparator, which the README
calls the fuller check: three configurations of about 60, 40 and 5 minutes and up to 14 GB, on Linux. Its
verdict would be recorded as grh-lean-diagrams records nanoda's. To find out first: whether the custodian's
machine can run it, since grh-lean-diagrams' plan says that machine could not give Comparator its sandbox.

**Phase 6a, done 2026.12.07: the build, and the reader corrected by it.** The folder was built at
`LATTICES_COMMIT` = `6bb031d7ec` in a cloud container with 4 cores and 15 GB of memory, in a checkout outside
this repository, with Lean 4.34.1 and Mathlib's cache (`lake exe cache get`, 8,908 files). `lake build` took 1
hour 38 minutes, ran 9,045 jobs, reported no error and left 22 GB under `.lake`. Its 385 warnings `declaration
uses sorry` are in the three files of `Challenge/`. No poster reads the build yet.

A first reading of the compiled modules set each declaration the reader finds beside the compiled constant of its
file with its name. Of the 88,915 the reader found outside `Challenge/`, 24 had none, and 18 had one only by the
name as written, without its namespace. Six of the 24 are names the source writes with `«»` (`Fn.«at»`), which
Lean prints without; the reader keeps them as written. The other 36 were faults of the reader, of four kinds,
each read against its source line:

- **10 instances without a name** whose first binder is in parentheses (`instance (D : PMF …) (α) : …`). The
  reader took the parenthesis for a priority and what followed for the name. Only `(priority …)` is skipped
  now, and such an instance is no declaration, as other instances without a name are not.
- **5 names with universe parameters** (`theorem implies_of_data.{u, v}`), read with the dot at the end.
- **1 `class inductive`** (`QL.P03.Form`), read as a class named `inductive`.
- **20 declarations after `end B`** where `namespace A.B` had opened both: the reader closed `A` as well and
  named what followed without it (`QL.DSA.oracular_key` as `oracular_key`). 2 had no constant; the 18 were
  those joined by the name as written.

The reader now reads all four. It finds 89,290 declarations where it found 89,300, and each of the 88,905
outside `Challenge/` has the compiled constant of its file with its name. R2, R9 and F4 were regenerated: the
count of declarations moved in six folders of `proof/QL` (`FOLDERS` of R9: `Cited` 4,773 to 4,770, `P01` 18,285
to 18,282, `Lattice`, `P02`, `P03` and `P04` by one each) and in two folders of `Cited` (`FOLDERS` of F4:
`BLPRS13` 433 to 431, `MM11` 113 to 112). The other thirteen posters came out byte for byte as before, and
`tools/tactics.py` wrote the same `lean-tactics.json`. Not checked: whether the reader misses declarations. A
compiled definition or theorem with no declaration of the reader beside it was not looked for.

**Phase 6b, done 2026.12.07: Comparator, the references file, F7 and T2.**

- **Comparator** was run in the same container on the build of Phase 6a, with the checkout's own
  `.github/scripts/comparator-check.sh` and `.github/pins/lattices.env`, one configuration a run: comparator
  `d03acab154`, lean4export `076e8e5770`, nanoda `0da9f98fea`, landrun `811cfff51c` (0.1.18), built by the
  script. `comparator-machine.json`: 1 minute 53 seconds. `comparator-papers2to4.json`: 23 minutes 54 seconds,
  11.6 GB of the machine's memory in use at the most. `comparator-paper1.json`: 26 minutes 48 seconds, 12.5 GB.
  Each log has the lines "nanoda kernel accepts the solution" and "Lean default kernel accepts the solution"
  and ends "Your solution is okay!". The README's 60, 40 and 5 minutes are for 12 cores.
- **The sandbox was not whole.** landrun 0.1.18 asks the kernel for Landlock ABI 9; the container's kernel,
  Linux 6.18, has 7, and without `--best-effort` landrun fails there. Comparator calls landrun with
  `--best-effort`, which applies what the kernel has. In a test in that container a write outside the allowed
  paths was refused. What ABI 8 and 9 add was not applied. `tools/meta-lean-refs.json` records this, and F7
  shows it.
- **`tools/lean-refs.lean`**, run with `lake env lean` in the built checkout, prints for every constant of
  the folder's modules outside `Challenge/` its kind, its module and the constants its type and its value
  name; for each of the 385 theorems the axioms a walk from it reaches; and, in a second environment, since
  one cannot hold both, the constants of `Challenge/` with whether each has `sorry` and whether the proofs
  have its name with its type. **`tools/lean-refs.py`** joins each declaration of the reader to the constant
  of its file with its name (88,905 of 88,905; 6 by the name without `«»`), carries references through
  constants no declaration is joined to, walks from the 385 theorems and from their types, finds the longest
  chain, reads Comparator's logs, and writes `diagrams/src/lean-refs.json` (pinned by `LEAN_REFS_SHA256`).
  It stops unless the checkout is at the commit, toolchain, Mathlib revision and script hash that
  `tools/meta-lean-refs.json` gives, and unless each log has both lines on the kernels once. It takes about
  three and a half minutes and several GB of memory; it was run when Comparator was not.
- **`lat.read_refs()`** checks the file: its hash, its commit, the hash of the 4,328 files, the toolchain and
  Mathlib revision, its counts by file against the reader's files and declarations, its sums, its theorems
  against the configurations, its chain and circles, the names of its graph, and Comparator's configurations
  against the reader's.
- **F7**, what a build showed: `diagrams/README.md` lists its records. **T2**, the longest chain of
  declarations, 117 from `Crypto.Farkas.Ctx` to `QL.P03.abstract_exponents`: `PATH`.
- **The arrows read from text, against Lean's references.** R3, R4 and R5 now fail unless every arrow is a
  reference Lean records between the two declarations, and record the references that are not arrows
  (`RECORDED`: 8, 2, 0). R6 records the pairs its reading finds and Lean does not (`NOT_RECORDED`, 8) and the
  two totals (`N_PAIRS`: 1,174 read, 792 recorded besides). R1 fails unless the compiled type of every paper
  theorem is the proposition the reader pairs it with. F7 sets the reading beside Lean's for the 2,406
  declarations of the four trusted libraries: 7,896 of 7,959 pairs are recorded; the 63 that are not were
  each read in the source by eye on 2026.12.07, 49 misreadings, 12 pairs in `mutual` blocks (computed by the
  build as well) and 2 names Lean unfolds. The reader was not changed for the 49: the posters count them and
  say so. R7 and R8 count names by file and were not compared pair by pair; outside the four libraries
  nothing was compared.
- **For the numbering of Phase 3:** no arrow read from text was replaced by a reference Lean records: the
  arrows of R3 to R6 are still the reading of text, and T2's are Lean's from the start. What R3 to R5 are
  verified against did change, by one check more. No release has been made, so no number moves; the first
  release has the posters as they stand.
- **Not checked:** the build and the run were made once, on one machine; no second build, no second run, no
  other kernel version. The walk for axioms is this repository's script, set beside `#print axioms` and not
  beside Comparator's own list. Why a declaration is not used was not read. Whether the reader misses a
  declaration the build has was not looked for. The papers were not read.
- **For a release:** `tools/release-pins.py` records the second derived file in `pins.json`, with what it was
  read with, and `tools/release-notes.py` writes a row for it and says in its last sentence that the file
  comes from a build and a run made by hand. Neither was run on a tag. No tag was made.
- **New record names** in `proof-posters.toml`: `RECORDED`, `NOT_RECORDED`, `N_PAIRS`, `N_REACHED`,
  `COMPARED`, `VERDICTS`, `KERNELS`, `TOOLS`, `BY_LIBRARY`, `TRUSTED`, `BY_FOLDER`, `READ`.
- **Checked by hand, 2026.12.07:** the generator twice with no WARNING or ERROR; `check-expectations.py` (18
  modules, 150 expectations under 67 of 67 names), `determinism.py` (19 files, the same bytes under two hash
  seeds) and `check-links.py` (18 outputs, 4,620 links). F7 and T2 were looked at in both themes. No
  character of either was outside the fonts. F7 measures `#eb` and T2 `#ef` against the page's `#ee`
  (`diagrams/PAGE.md`).

## Risks

- **The reading of names is not Lean's**, and these files hide Mathlib's names inside their own namespaces (the
  READMEs list which). Since Phase 6b the arrows of R3 to R5 are checked against the references Lean records,
  and the reading is set beside Lean's for the four trusted libraries (F7); elsewhere it is not.
- **A statement card says little.** A proposition here can run to dozens of lines of quantifiers. A card shows
  the doc comment and the head of the signature, and links to the file.
- **Size.** 744 index rows, 81 statements of paper 1, 36 folders of 3,187 files. grh-lean-diagrams' largest
  table has 803 rows.
- **The upstream is not maintained**, by its README, and is shared: `main` moves for other projects. The pin
  check must not cry at those.
- **The posters check the folder against itself.** A statement that departs from its paper in a way
  `docs/departures.md` does not list is invisible to every check here.
- **The build cannot be repeated in CI**: Phase 6's file is read and checked against the source, as
  grh-lean-diagrams does. A pin move needs the build and Comparator again: about two and a half hours on 4
  cores, 22 GB of disk and up to 14 GB of memory by the README.

## Open

1. **The repository.** Name `lattices-diagrams`, the custodian's account, private until the custodian says
   otherwise. On 2026.12.06 the session that built Phase 1a could not create it (GitHub answered 403 to the
   call), so the work was committed locally on `main`, to be pushed once the custodian has made the empty
   private repository. The session that built Phase 1b tried again the same day and was refused the same way:
   the call to create the repository, 403; the request to attach `scottcochran/lattices-diagrams`, not found.
   *Settled later that day:* the custodian made the repository, private, and `main` was pushed to it. Whether
   and when it becomes public is the custodian's.
2. **The first set.** Settled: R1, R2 and R3 first, as Phase 1a.
3. **The order of the paper posters.** R3 is paper 4 above because it is the smallest; ids in the papers' order
   (R3 paper 1 … R6 paper 4) would read better and build the hardest first.
4. **Whether upstream hears of what the posters find.** The folder's README says it accepts no contributions.
   grh-lean-diagrams decided to send nothing and keep `FINDINGS.md`.
5. **Where Phase 6 is built**, and whether Comparator can be run there. *Settled 2026.12.07:* in a cloud
   container with 4 cores and 15 GB of memory; Comparator ran there, with landrun's sandbox applied as far as
   the kernel had it (Phase 6b). Whether to run both again on a machine whose kernel has Landlock ABI 9 is the
   custodian's.
