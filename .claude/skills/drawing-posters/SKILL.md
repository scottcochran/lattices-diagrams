---
name: drawing-posters
description: "Adds a poster to lattices-diagrams or reworks one, applying proof-posters:recording-expectations with this repository's library: the diagrams/src/d_<id>_<slug>.py module and its recorded expectations, the lat.py reader of the folder lattices/ of anthropics/formal-math, the link registry, the set built and deterministic, a look in both themes, and every doc that lists posters or checks. Use when asked for a new poster, frame or trace, or to change a poster's layout, wording or cards. Not for moving the source pin (proof-posters:moving-pins) or tagging (proof-posters:cutting-releases)."
---

# Drawing posters

This skill is specific to this repository. The method is the plugin's **recording-expectations**
(`proof-posters:recording-expectations`): read every fact, record what you expect and compare it both ways, four
kinds of sentence, deterministic bytes, say what is not checked, update the docs that count. Read it first. This
skill is how each of those is done here, with this repository's library, and the shared rules are in `CLAUDE.md`.

## Before writing

- Read `PLAN.md` for the poster's entry (the phases list each poster before it is built) and the seven rules at
  its head. A poster with no plan entry gets one first, saying what it shows and what it does not.
- Pick the id and slug. R is a reading at one level, T a trace, F another frame. The id is the next free number
  in its family. The file name is `d_<id lowercase>_<slug with underscores>.py`, and the output is
  `<ID>-<slug>-<date>.svg`.
- Find the closest existing poster and start from its module:
  - a chain of cards on one example, and tables that count it for all: `d_r1_compared.py`;
  - a card for each unit of a list, with a table of counts between them: `d_r2_tree.py`;
  - a document of the folder quoted piece by piece, each piece with what the files have for it:
    `d_f1_departures.py`;
  - a long list as tables in columns, with tables that count it: `d_f2_index.py` (`COLUMNS`);
  - a chain of files in rows, an arrow from each to the next: `d_t1_trace_imports.py` (`PATH`);
  - a paper's start file, statement by statement: `d_r5_paper2.py`, `d_r4_paper3.py` or `d_r3_paper4.py`. The drawing
    and the checks are in `paper.py`, which is not a poster; the module records `SECTIONS`, `STATED`, `AMONG`,
    `ELSEWHERE` (a main statement another file declares; R5 has one), `PLACE`, `EXPECTED`, `INDEXED`, `OUTSIDE`,
    `N_UNNAMED` and `N_DEPARTURES`, writes `reading(ctx)`, `key(ctx)` and `UNNAMED`, and hands each to `paper.build`
    by name in its own `build()`, so that `check-expectations.py` sees every record read. Every sentence of `key` is
    computed or raises;
  - a paper, or any subject, in several files with too many declarations for a card each: `d_r6_paper1.py`. A
    card is a file, an arrow an `import` line, a row of a table a statement (`PLACE`, `EXPECTED`, `OUTSIDE`,
    `COUNTS`, `STATED`, `SECTIONS`, `INDEXED`, `NAMED`). Counts of names that were not read by eye are said to
    be so on the poster;
  - files of definitions with the theorems stated on them, heading by heading: `d_r7_machine.py` (`KINDS`,
    `WHERE`, `N_DOTTED`, `SAID` beside R6's records). Its names were read by eye, and the poster says which
    names the reader does not read (`p.after_dot`);
  - statements in tables alone, file by file, and pairs of statements set beside each other by name:
    `d_r8_details.py` (`FOLDERS`, `FILES`, `UNPAIRED`). It has no arrows and five cards, all quoted;
  - units with too many relations for arrows, as a card each in the order of the relation and one table with
    a row and a column for each: `d_r9_folders.py` (`PLACE` as levels, `IMPORTS`, `CYCLE`);
  - a document's own counts made again from the files, each of its numbers beside the reader's, and a table of
    the document checked row by row: `d_f3_programs.py` (`LINES`, `FORMS`, `NOT_FOUND`, `PROGRAMS`). Where the
    document does not say how it counted, the rule is the poster's and the poster says so;
  - the works the papers cite, by the keys the comments write and the folders named with them:
    `d_f4_cited.py` (`KEYS`, with `File.citations`). It links no work: the bibliographies are in the PDFs;
  - counts of tactic steps, as bars and tables: `d_f5_tactics.py` (by family and word; `TOTALS`, `TOP`, `OWN`,
    `FINDINGS`, `EYE`) and `d_f6_tactic_areas.py` (by library and folder; `HISTOGRAM`, `LONGEST`, `NAMED`).
    Both read `lat.read_tactics()`, the checked reading of `src/lean-tactics.json`, and draw with
    `src/tactics.py`. They draw no card `node` makes, so the manifest counts none. A new fact about the
    steps is added to `tools/tactics.py` and the file written again (`proof-posters:reading-tactics`), not
    counted in a poster's module;
  - what a build of the folder showed, as tables: `d_f7_build.py` (`COMPARED`, `VERDICTS`, `KERNELS`, `TOOLS`,
    `BY_LIBRARY`, `TRUSTED`, `BY_FOLDER`, `READ`, `NOT_RECORDED`); and a chain of declarations, an arrow for
    each reference Lean records: `d_t2_trace_declarations.py` (`PATH`). Both read `lat.read_refs()`, the
    checked reading of `src/lean-refs.json`. A new fact about the compiled folder is added to
    `tools/lean-refs.py` and the file written again from the built checkout
    (`proof-posters:extracting-lean-deps`), not computed in a poster's module. A poster that draws arrows
    read from text for declarations of `CryptoDefs/`, `ConsistencyDefs/`, `PaperDefs/` or `PaperDetails/`
    checks them against `read_refs()["graph"]` as `paper.py` does, and records the references that are not
    arrows (`RECORDED`) or the pairs Lean does not record (`NOT_RECORDED`).

## The module

- Expose `ID`, `SLUG` and `build() -> Canvas`. The generator finds `d_*.py` on its own; there is no list to add it
  to.
- Read everything through `lat.load()`, which returns the folder at the pin, read once per run (about 7
  seconds): `libs`, `files` (each with `library`, `module`, `title`, `head`, `said(label)`, `headings()`,
  `under(decl)`, `imports`, `outside`, `decls`, `body(decl)`, `code_lines`), `papers`, `formalized`, `layout`,
  `configs`, `statements`, `compared(paper, tier)`, `index(paper)` (a list of items, each a dict with `item`,
  `note`, `files` and `found`), `departures()`, `programs_readme()` (`proof/QLStatement/README.md`),
  `doc(name)`, `readme_section(title)`; `resolve`, `named_in`,
  `after_dot`, `names`, `visible`, `depth`, `importers`; and `lat.read_tactics()` and `lat.read_refs()` for the two derived files. A table of a document a poster needs and the reader does
  not parse yet is parsed there, strictly: a changed header or a row of the wrong length raises.
- **The papers are not read.** Link a paper with `p.doc_url(paper["pdf"])` and say that the poster does not read
  it. Never write that a Lean statement matches its paper.
- **Anchors and links.** A card's anchor is a name of the source: a declaration's full name, a folder's path
  with dots, or `paper-<n>`. A code run whose text is an anchor, a path of a file or folder, or a key of the
  canvas's `aliases` links on its own, to the card on this poster or, through the manifest, on another; a file
  or folder no poster draws links to the source at the pin. If the poster should be where such a link from
  elsewhere lands, add it to `lib.HOME_ORDER` at the right priority. A link written by hand uses
  `lat.linked(url, text)` with `p.file_url`, `p.decl_url` or `p.doc_url`; any other address fails the build.
- Standard library only. Python 3.12+.

## The method, as this repository does it

| recording-expectations | Here |
|---|---|
| 1. Read, don't restate | Everything comes from `lat.load()`. Nothing the folder's files say is typed into a module, except as a recorded expectation. |
| 2. Record what you expect | `EXPECTED` (edges as `(named, namer)`), `PLACE`, count guards (`N_*`), tables of counts (`COUNTS`, `IMPORTS`, `FOLDERS`); the full list is `[build].expected_names` in `proof-posters.toml`, and a new name is added there. The build raises `ValueError` with both values and what to re-read. |
| 3. Four kinds of sentence | `diagrams/TEXT.md` is the rule. Quotations are in italics, a Lean panel, quotation marks or a card with the pill "quoted", and name their file. An interpretation is computed or guarded, and gets a row in TEXT.md, section 4. |
| 4. Deterministic bytes | The only date is `lib.DATE`. Sort every ranking by count, then by name. `vary_env` is `PYTHONHASHSEED` 0, then 1. |
| 5. Say what is not checked | No Lean is built to draw a poster and the build does not run Comparator; a poster that reads `lean-refs.json` says that it comes from one build and one run made by hand; the papers are not read; a card says what is stated, not that it is proved; an arrow between declarations is a reading of text unless the poster says it is a reference Lean records; an import says a file may use another, not what it uses. |
| 6. The docs that count | The list under "The docs a poster touches", below. |

An arrow read from text is also read against the file by eye, once, when it is recorded, and the poster and
`PLAN.md` say that it was. `named_in` gives fewer names than the text has: it passes over a bound variable, a
field name before `:=`, a name after a dot that follows no name, and `v.f` where `v` is bound without a type
(`diagrams/TEXT.md`, section 5). A poster that counts names says that a count can be short. Where
`lean-refs.json` has the references (its `graph_files`), the reading is also set against them, and a pair read
and not recorded is listed with why, read in the source by eye.

## Build and look

```sh
uv run python diagrams/gen-diagrams.py <ID>     # one poster; exits 1 with NOTE if anchors moved: run again
uv run python diagrams/gen-diagrams.py          # then all, so every poster's links follow
```

Then the plugin's three scripts, from the root of the repository: `check-expectations.py`
(recording-expectations), `determinism.py` (moving-pins) and `check-links.py` (linking-posters). CI
regenerates the posters and compares bytes; it does not run these three, so these runs are the only check of
what they check.

Any WARNING or ERROR is a failure: a word too wide for its cell, two texts overlapping, a character outside the
font subsets (add it to `WANT` in `tools/build-fonts.py` and rebuild the fonts), an anchor that is not an XML
name, or two arrows drawn one on the other (place the cards otherwise, or widen the gutter with `G`; looking
did not find nine such places on R4 and R5, `FINDINGS.md`, 32).

**Look at it** in both themes, opened on its own. Render with Chromium headless at the poster's own size, once
light (the 93% grey page) and once dark, and read it at zoom: a card's text, the arrows' ends, the legend
against what is drawn. Then check that the links resolve.

## The docs a poster touches

A new poster or a changed one updates every place that lists or counts posters, in the same commit:

- `README.md`: the poster list, and any count ("three generated posters").
- `diagrams/README.md`: "Start here", the poster table, the checks table, and the files table.
- `diagrams/TEXT.md`: what it quotes, its interpretations and inferred relations.
- `FINDINGS.md`: what it found, each line with the recorded value it rests on.
- `PLAN.md`: the phase's note, with what the build checks and what was not done.
- `proof-posters.toml`: `expected_names`, for a new kind of expectation.
- `CLAUDE.md` and this skill, if a rule or a recipe changed.

## Check before you stop

- recording-expectations' own list holds.
- `check-expectations.py`, `determinism.py` and `check-links.py` pass.
- The committed SVGs and manifest are the regenerated ones: `git status -- diagrams` is clean after a fresh run.
- The poster looks right in both themes.
- Every doc above that names posters or checks names this one. Files are staged by name.
