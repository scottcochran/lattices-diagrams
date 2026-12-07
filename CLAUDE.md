# lattices-diagrams

Generated SVG posters of the Lean formalization of four papers on lattice problems and lattice-based cryptography,
read from the folder `lattices/` of anthropics/formal-math at a pinned commit: its Lean files and the documents
beside them. F5 and F6 read one derived file, `diagrams/src/lean-tactics.json`, counted from the Lean files and
pinned by its hash. F7, T2, R1 and R3 to R6 read another, `diagrams/src/lean-refs.json`, read once from a build of
the folder at the pin and from a run of Comparator on that build. The build fails when the files no longer say
what a poster draws. `README.md` says what each poster shows, `diagrams/README.md` what is checked, `PLAN.md` what
is planned, decided and done, `FINDINGS.md` what the posters found, each line traced to a recorded value: read it
again when the pin moves or a record changes. The repository is patterned on `../grh-lean-diagrams`; `PLAN.md`,
"Decisions", says where it departs from it.

## Rules every change keeps

From `PLAN.md`, "Rules the design keeps". Read them there in full before changing a poster.

1. Every node is read from the files at build time, or from a derived file the build checks against them
   (`lean-tactics.json` and `lean-refs.json`: its hash, its commit, and the hash of the files it was read from).
   A poster's own words are marked as its own.
2. The arrows are checked. Each poster records what it expects, so a source change is a failing check, never a
   silent redraw.
3. The source is pinned (`LATTICES_COMMIT` in `diagrams/src/lat.py`). Moving it is deliberate: bump, regenerate,
   fix what the checks report.
4. The output is deterministic, and CI fails on the first byte that differs.
5. No Lean is built to draw a poster, by the generator or in CI, and neither runs Comparator. `lean-refs.json`
   alone comes from a build and a run of Comparator, made by hand (`PLAN.md`, Phase 6), and a poster that reads it
   says so. Declarations and the names between them are read from the source text, never claimed proved or
   resolved as Lean resolves them. Imports are exact.
6. Standard library only for the posters, on Python 3.12+.
7. The light page is a grey matched to the content's mean luminance (`diagrams/PAGE.md`).

And:

- **Never loosen a check.** Fix a failure by recording what the source now says, traced to a source line.
- **Never touch a published release or tag:** no edits, moves, deletions or re-creations, and no suggesting them.
  A wrong release gets a successor. The custodian (scottcochran) signs and pushes tags. Draft the message; don't
  push. No release has been made; the first would be `v0.1.0` (`PLAN.md`, Phase 3). `release.yml` and `pages.yml`
  are written and have not run.
- **Never switch Pages on, or make the repository public, on your own judgment.** A Pages site is public even
  while the repository is private. Say what would become public and leave the step to the custodian.
- **The papers are not read.** They are PDF files; a poster links one and says that it does not read it. What a
  paper prints is taken from the folder's own Lean comments and documents, and a poster never says that a Lean
  statement matches its paper.
- **Stage files by name**, never a directory. Keep notes out of the tree.
- Run Python with `uv run`. The generator is `uv run python diagrams/gen-diagrams.py`. Any WARNING or ERROR is a
  failure. An exit of 1 with a NOTE means anchors moved: run it again.
- The source is a checkout of anthropics/formal-math at the pin, at `../formal-math` or wherever `FORMAL_MATH`
  points (the top of the checkout, the directory that holds `lattices/`). The reader takes about 7 seconds to
  read the 4,328 Lean files. CI's sparse checkout needs `lattices/` whole, its `papers/` included: the reader
  checks that each paper's PDF is a file.
- CI does not run the plugin's three scripts (`check-expectations.py`, `determinism.py`, `check-links.py`): the
  plugin is not in this repository. Run them by hand before a commit that changes a poster.
- `diagrams/src/lean-tactics.json` is written by `tools/tactics.py`, never by hand. It needs the plugin's
  `reading-tactics` skill (`--skill`), which CI does not have, so CI reads the file and checks it against the
  source. To recount, change `tools/meta-tactics.json` first; the tool's head says how. The family `own` of
  `tools/tactic-families.toml` is the tactic words the folder's files declare: the tool stops unless the list
  is what it finds.
- `diagrams/src/lean-refs.json` is written by `tools/lean-refs.py`, never by hand, from a checkout of the folder
  at the pin that has been built (`lake exe cache get`, `lake build`: 1 hour 38 minutes on 4 cores, 22 GB of disk,
  outside this repository) and from the logs of a run of Comparator on that build, made with the folder's own
  script. CI has neither, so it reads the file and checks it against the source. After a pin move, build again,
  run Comparator again, change `tools/meta-lean-refs.json` first, run the tool, update `LEAN_REFS_SHA256`; the
  tool's head says how.
- A character outside the embedded fonts is a WARNING. Add it to `WANT` in `tools/build-fonts.py` and rebuild
  the fonts and `diagrams/src/metrics.py`; the script's head says how.

## House style

For READMEs, `PLAN.md` notes, commit messages and tag messages: plain and exact. Give numbers with what they count
("385 of 385 names"), name the pin by name and value, and say what was not checked. No praise words, no hype.
Commit subjects are `<area>: <what changed>` or `Phase <n><x>: <poster>, <what it shows>`. The body says what
moved and what the build now checks.

## Skills

The general method is the `proof-posters` plugin that riemann-diagrams publishes, enabled for this repository by
`.claude/settings.json`, which pins it to the tag `proof-posters-v0.5.0` of that repository (plugin version
0.5.0). It reads this repository's paths from `proof-posters.toml`. The poster recipe is this repository's own, in
`.claude/skills/`.

| Skill | When |
|---|---|
| `proof-posters:moving-pins` | anthropics/formal-math has a commit past the pin that changes `lattices/` (the daily `sources` workflow fails, or `tools/check-pin.py` says so); `LATTICES_COMMIT` fails |
| `proof-posters:recording-expectations` | the method for any poster: read, record, compare both ways, four kinds of sentence, deterministic |
| `proof-posters:linking-posters` | posters are linked, a link lands on nothing, or a target should be framed when a link opens it |
| `proof-posters:reading-tactics` | the tactics file is to be recounted (`LEAN_TACTICS_SHA256` fails, the pin moved, the plugin's rule or the families file changed), or a new fact about how the proofs are written is wanted |
| `proof-posters:extracting-lean-deps` | `lean-refs.json` is to be read again (`LEAN_REFS_SHA256` fails, the pin moved), or a new fact about the compiled folder is wanted; here it is read from a build made by hand, not from an export (`PLAN.md`, Phase 6) |
| `proof-posters:cutting-releases` | a release is due (`PLAN.md`, Phase 3), or a published one needs checking |
| `drawing-posters` | a poster is added, or its layout or wording changes |
