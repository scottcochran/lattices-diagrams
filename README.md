# Lattices proof diagrams

Diagrams of the Lean 4 formalization of four papers on lattice problems and lattice-based cryptography, in the
folder [`lattices/`](https://github.com/anthropics/formal-math/tree/main/lattices) of anthropics/formal-math:
eighteen generated posters of what is compared with what, how the 4,328 Lean files are sorted into libraries, what
each of the four papers states, three of them declaration by declaration and the largest file by file, the
machine the statements count steps of and the 63 theorems that hold it against textbook notions, the 190
further statements of the papers, the 36 folders of the proofs, the statements on explicit programs with their README's count of lines made again, the cited works, the tactic steps of the Lean source by family and by word and where in the folder they are, the folder's own list of where its statements differ from the papers, its index of the papers' 744 numbered items,
the longest chain of imports, the longest chain of declarations, and what a build of the folder and a run of
Comparator showed. Every poster of the plan is built ([PLAN.md](PLAN.md)); a release, the links from F4 to the
cited works and one test of CI on GitHub are not made, and are the custodian's to decide.

No Lean is built to draw a poster, and the build of the posters does not run Comparator, the tool the folder's
README calls its fuller check. The posters are read from the folder at one pinned commit, `LATTICES_COMMIT` =
`6bb031d7ec`: its Lean files, as text, and the documents beside them, `README.md`, `lakefile.toml`, the three
`comparator-*.json`, `docs/INDEX.md` and `docs/departures.md`. Two posters, F5 and F6, read one derived file,
`diagrams/src/lean-tactics.json`, counted from the text of the same Lean files by `tools/tactics.py` and pinned
by its hash. A declaration is found by its keyword and an import by its `import` line; the build fails when the
files no longer say what a poster draws ([diagrams/README.md](diagrams/README.md)).

The folder was built once, by hand, at the pin, and Comparator was run once on that build with the folder's own
script (2026.12.07, [PLAN.md](PLAN.md), Phase 6). What they showed was read into a second derived file,
`diagrams/src/lean-refs.json`, pinned by its hash: the axioms each compared theorem reaches, Comparator's verdict
on each of the three configurations, and which compiled declaration refers to which. F7 and T2 draw it, and R1
and R3 to R6 check their reading of the text against it. The build of the posters checks that file against the
source's bytes, its declarations and the pin; it cannot repeat the build or the run.

The four papers are PDF files in the folder. The posters link to them and do not read them. What a paper prints
is taken from the folder's own Lean comments and documents, so a poster checks the folder against itself and
never a Lean statement against its paper. The folder's README leaves that to the reader: "That the statements
say what the papers say is for the reader to judge".

The repository is patterned on [grh-lean-diagrams](https://github.com/scottcochran/grh-lean-diagrams), which
draws a Lean proof from the proof's own repository, and uses the drawing library and the method of
[riemann-diagrams](https://github.com/scottcochran/riemann-diagrams).

## Posters

Open them on their own and zoom in.

- [What is compared](diagrams/R1-compared-2026.12.06.svg): the four papers; the chain of five files that leads
  from a proposition stating a printed result to the theorem that proves it, followed on one statement; and the
  same chain counted for all 385 theorems the three comparator configurations name, beside the README's 132
  main statements, 190 further statements and 63 theorems on the machine.
- [The tree](diagrams/R2-tree-2026.12.06.svg): the 12 Lean libraries of `lakefile.toml`, each with the
  lakefile's comment on it, whether it is marked trusted, and its files and lines; a table of the `import`
  lines between the libraries and to the packages outside the folder; and the 36 folders of `proof/QL`, the
  proofs.
- [Paper 4, statement by statement](diagrams/R3-paper4-2026.12.06.svg): the 30 declarations of
  `PaperDefs/P04.lean`, each with its text and its docstring whole: the 8 propositions that state the paper's
  main results, with the chain under each, and the 22 notions they are written in, with 52 arrows for the names
  one declaration's text has of another.
- [Paper 3, statement by statement](diagrams/R4-paper3-2026.12.06.svg): the same for the 51 declarations of
  `PaperDefs/P03.lean`: the 19 propositions that state the paper's main results and the 32 notions they are
  written in, with 76 arrows.
- [Paper 2, statement by statement](diagrams/R5-paper2-2026.12.06.svg): the same for the 56 declarations of
  `PaperDefs/P02.lean`: 23 propositions that state the paper's main results, the 24th main statement, which
  another file declares, and the 33 notions they are written in, with 80 arrows.
- [Paper 1, by part](diagrams/R6-paper1-2026.12.06.svg): the nine files of `PaperDefs/` that state the paper,
  a card each, with 11 arrows for the `import` lines among them: the start file `PaperDefs/P01.lean`, which
  declares nothing, and the eight files of `PaperDefs/P01/`, which declare 350 names. A table of the 81
  propositions that state the paper's main results, file by file, each with its heading, its printed number in
  the index, the first paragraph of its docstring and the chain under it; and a table of how many declarations
  of which files each file's text names.
- [The machine](diagrams/R7-machine-2026.12.06.svg): the 13 files of `CryptoDefs/` and `ConsistencyDefs/`, a
  card each, with `Challenge/Machine.lean` below them and 20 arrows for the `import` lines among the 14. The 13
  declare 186 names and no theorem. A table of their headings with the declarations under each, and a table of
  the 63 theorems of `Challenge/Machine.lean`, heading by heading, each with its docstring, the declarations of
  the 13 files its text names, and the line of the theorem of the same name in the proofs.
- [The further statements](diagrams/R8-details-2026.12.06.svg): the 190 propositions of `PaperDetails/` that
  the Challenge files state beside the main theorems, file by file, each with its heading, its printed number
  in the index, the first paragraph of its docstring and the chain under it; the folder's 170 files counted;
  and the 54 statements named `X_detailed`, each beside the main statement `X`, with the lines and the names
  of both.
- [The proofs by folder](diagrams/R9-folders-2026.12.06.svg): the 36 folders of `proof/QL/`, a card each in
  the order of their imports, with files, declarations, theorems, the folders each imports and the titles of
  the files other folders import most; and one table, a row and a column for each folder, of the 8,697
  `import` lines between them. Two folders, `Minimal/` and `P01/`, import each other.
- [The statements on explicit programs](diagrams/F3-programs-2026.12.06.svg): `proof/QLStatement/`, 564 files
  that state the papers' results with the printed algorithms written out. The README of that folder, quoted;
  its table of lines by folder and tier (22,322, 15,148 and 25,389 lines), each of its 22 numbers beside the
  count made again from the files by a rule the poster states; the 44 files it calls the files of the main
  theorems; and the 39 rows of its table of the forms of the clause "the program executes the text", with 121 of
  its 122 names found declared in the files it gives.
- [The cited works](diagrams/F4-cited-2026.12.06.svg): the 20 folders of `proof/QL/Cited/`, a card each with
  its files, declarations, theorems, the titles of its first files and the folders that import it; the 35
  files of `proof/QLStatement/Cited/`, each with the opening of its head; and the 68 keys of cited works the
  comments of the Lean files write in square brackets, 839 times, each with where it is written and what the
  README of `proof/QLStatement/` says of it. The bibliographies are in the papers, which are not read: no key
  is set beside a work but in the folder's own words, and the works are not linked.
- [How the proof is written](diagrams/F5-tactics-2026.12.06.svg): the 351,458 tactic steps of the 4,328 Lean
  files, counted from the text by the word that opens each, in 13 families: the steps of each family, each
  family's words, the 30 words used most, the 73 tactics the folder's own files declare (12,090 steps), the
  385 `sorry`, all in `Challenge/`, and the 45 words with the most steps that no family holds. Nothing was
  elaborated: a count is of words as written.
- [Where the tactics are](diagrams/F6-tactic-areas-2026.12.06.svg): the same steps by library and by folder
  (94.1% in the library `QL`, 25.7% in `proof/QL/P01`), each with its mix of families; how many steps a
  declaration's tactic block runs to; the 24 declarations with the most; and the 385 theorems Comparator is
  given, of which 192 have a proof with no step.
- [Where the statements differ](diagrams/F1-departures-2026.12.06.svg): the 20 bullets of `docs/departures.md`
  in its five sections, each quoted whole; under a bullet, each printed number it writes with the item of
  `docs/INDEX.md` that carries it and the declarations the index gives for the item; and the two remarks the
  document says are not formalized.
- [The index by printed number](diagrams/F2-index-2026.12.06.svg): the 744 items of `docs/INDEX.md`, counted by
  kind, by paper and by the folder that states each, then listed, each with the first declaration the document
  gives for it; and the document beside the 322 compared propositions of the papers, of which it lists 289.
  Every one of the 993 files and 5,207 names the document writes is found in the Lean files.
- [What a build showed](diagrams/F7-build-2026.12.06.svg): from a build of the folder at the pin and a run of
  Comparator on it, both made once by hand: each of the 385 compared theorems reaches the axioms
  `Classical.choice`, `Quot.sound` and `propext` and no other; each of the 385 theorems of `Challenge/` has
  `sorry` for its proof and the type of the proved theorem of its name; Comparator ended "Your solution is okay!"
  on each of the 3 configurations, with both kernels; the 385 theorems use 74,410 of the 88,905 declarations
  outside `Challenge/`, counted by library, by the 36 folders of `proof/QL` and by file; their statements alone
  reach 2,230, all in the four libraries the README says a reader has to trust; and the 7,959 pairs the reading
  of text finds in those four libraries beside the 13,824 Lean records, with the 63 pairs Lean does not record.
- [The longest chain of imports](diagrams/T1-trace-imports-2026.12.06.svg): 105 files, each with an `import`
  line for the one before it, from `proof/Crypto/Util/ByRecursor.lean` through 11 folders of `proof/QL` to
  `Solution/Papers2to4.lean` and `scripts/PrintAxioms.lean`; a card for each file with its title, its
  declarations by keyword and its lines of code.
- [The longest chain of declarations](diagrams/T2-trace-declarations-2026.12.06.svg): 117 declarations, the
  compiled form of each referring to the one before it, from `Crypto.Farkas.Ctx` through 40 files to
  `QL.P03.abstract_exponents`, a theorem of paper 3 that `comparator-papers2to4.json` names; a card for each
  with its signature, its docstring and its line. The chain is read from `lean-refs.json`, the cards from the
  source.

[FINDINGS.md](FINDINGS.md) lists what the posters found, each line with the recorded value it rests on.

## What the posters do not say

- That a proof is accepted, on any poster but F7. A card says what is stated and where a theorem of the same
  name stands, not that it is proved. F7 says what one build and one run of Comparator showed, on one machine,
  as `lean-refs.json` records it; the posters' build cannot repeat either.
- That a Lean statement says what its paper prints. The papers are not read.
- What a name means to Lean. An arrow between declarations is a reading of the source text
  ([diagrams/TEXT.md](diagrams/TEXT.md), section 5), not Lean's resolution of the name. Where a poster sets its
  arrows beside the references Lean records, it says so and says which pairs differ.
- That `docs/departures.md` is complete. F1 draws the list the folder keeps; a difference the list does not
  have is on no poster.
- What a file takes from a file it imports. An `import` line says that it may use it.
- What a tactic did, or how hard a step is. F5 and F6 count the words that open tactic steps in the text, by
  a lexical rule that is wrong in the ways its own description lists; a tactic run inside another is not seen.

## Building

Python 3.12 or later, standard library only, run with [uv](https://docs.astral.sh/uv/). The source is a
checkout of anthropics/formal-math at the pin, beside this repository or wherever `FORMAL_MATH` points (the
directory that holds `lattices/`):

```sh
git clone https://github.com/anthropics/formal-math ../formal-math
git -C ../formal-math checkout 6bb031d7ecd6f25331359cd20e5d4333f389da9b
uv run python diagrams/gen-diagrams.py
```

Any WARNING or ERROR is a failure. An exit of 1 with a line that begins NOTE means a poster's anchors moved and
the links of the others have to follow: run it again. A run reads 4,328 Lean files and took about 7 seconds
for the first six posters where they were first built.

F5 and F6 read `diagrams/src/lean-tactics.json`. `tools/tactics.py` writes it from the same checkout with
`count-tactics.py` of the `proof-posters` plugin, which is not in this repository; the build reads the file and
checks its hash, its commit, the hash of the files it was counted from and what it says of them, and does not
count again. The script's head says how to run it.

F7, T2, R1 and R3 to R6 read `diagrams/src/lean-refs.json`. `tools/lean-refs.py` writes it from a checkout of
the folder at the pin that has been built (`lake exe cache get`, `lake build`: 1 hour 38 minutes on 4 cores and
22 GB of disk where it was made) and from the logs of a run of Comparator on that build. The build of the
posters reads the file and checks its hash, its commit, the hash of the files it was read from and what it says
of them. The script's head says how to run it.

CI regenerates the posters from the pinned source on every push to `main` and every pull request, and fails on
a WARNING, an ERROR or a byte that differs from the committed posters
([posters.yml](.github/workflows/posters.yml)). A second workflow asks daily whether `lattices/` has changed in
anthropics/formal-math past the pin ([sources.yml](.github/workflows/sources.yml), `tools/check-pin.py`); that
repository holds other projects, and a commit that changes none of the folder's files does not fail it.

## Licence

Code under the Apache License 2.0 ([LICENSE](LICENSE)); the documents and the posters' own layout, wording and
counts under CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)). What the posters quote is Anthropic's, from
anthropics/formal-math under the Apache License 2.0, and stays under it. [NOTICE](NOTICE) has the particulars.
