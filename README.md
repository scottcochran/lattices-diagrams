# Lattices proof diagrams

Diagrams of the Lean 4 formalization of four papers on lattice problems and lattice-based cryptography, in the
folder [`lattices/`](https://github.com/anthropics/formal-math/tree/main/lattices) of anthropics/formal-math:
three generated posters of what is compared with what, how the 4,328 Lean files are sorted into libraries, and
what one of the papers states, proposition by proposition. More are planned ([PLAN.md](PLAN.md)).

No Lean is built to draw a poster, and the tool Comparator, which the folder's README calls its fuller check, is
not run. The posters are read from the folder at one pinned commit, `LATTICES_COMMIT` = `6bb031d7ec`: its Lean
files, as text, and the documents beside them, `README.md`, `lakefile.toml`, the three `comparator-*.json`,
`docs/INDEX.md` and `docs/departures.md`. A declaration is found by its keyword and an import by its `import`
line; the build fails when the files no longer say what a poster draws
([diagrams/README.md](diagrams/README.md)).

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

[FINDINGS.md](FINDINGS.md) lists what the posters found, each line with the recorded value it rests on.

## What the posters do not say

- That a proof is accepted. No Lean was built; a card says what is stated and where a theorem of the same name
  stands, not that it is proved.
- That a Lean statement says what its paper prints. The papers are not read.
- What a name means to Lean. An arrow between declarations is a reading of the source text
  ([diagrams/TEXT.md](diagrams/TEXT.md), section 5), not Lean's resolution of the name.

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
for the three posters where they were first built.

There is no CI yet. Nothing but a run by hand says that the committed posters are the ones the generator
writes; the last such run is recorded in [PLAN.md](PLAN.md), Phase 1a.

## Licence

Code under the Apache License 2.0 ([LICENSE](LICENSE)); the documents and the posters' own layout, wording and
counts under CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)). What the posters quote is Anthropic's, from
anthropics/formal-math under the Apache License 2.0, and stays under it. [NOTICE](NOTICE) has the particulars.
