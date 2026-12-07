#!/usr/bin/env python3
"""Write the notes of a release from the tag, the pins and the manifest.

    python3 tools/release-notes.py TAG pins.json diagrams/manifest.json > notes.md

The notes carry what a reader needs to check a citation of a poster (PLAN.md, Phase 3): the tag message, which
opens with the kind of move; the pin, with a link to the folder at the commit it resolves to, and the derived
files with what each was counted or read with; one row per poster
with its card and arrow counts, so that what moved between releases can be read without opening the SVGs; and the
workflow run that regenerated and checked the posters at the tag. Standard library only.
"""
import json
import subprocess
import sys


def main(tag, pins_path, manifest_path):
    pins = json.load(open(pins_path, encoding="utf-8"))
    message = subprocess.run(["git", "tag", "-l", "--format=%(contents)", tag], capture_output=True,
                             text=True, check=True).stdout.strip()
    if not message:
        sys.exit(f"release-notes: the tag {tag} has no message here")
    out = [message, ""]
    out.append("## The source")
    out.append("")
    out.append("| Pin | Value | Commit |")
    out.append("|---|---|---|")
    src = pins["source"]
    out.append(f"| The formalization, {src['repository']}, folder `{src['folder']}/` (`LATTICES_COMMIT`) | "
               f"`{src['pin']}` | [{src['commit'][:10]}]({src['url']}) |")
    for name, d in pins["derived"].items():
        if "read" in d:
            c = d["read"]
            out.append(f"| `{d['file']}` (`{name}`) | `{d['sha256'][:12]}` | read at {c['commit'][:10]} from a build "
                       f"with {c['toolchain']} and Mathlib at {c['mathlib'][:10]}, by `{c['script']}`, and from a "
                       "run of Comparator on that build |")
            continue
        c = d["counted"]
        out.append(f"| `{d['file']}` (`{name}`) | `{d['sha256'][:12]}` | counted at {c['commit'][:10]} by rule "
                   f"{c['rule']} of {c['plugin']}, sorted by `{c['families']}` |")
    out.append(f"| lattices-diagrams | `{tag}` | [{pins['generator']['commit'][:10]}]({pins['generator']['url']}) |")
    out.append("")
    out.append(f"Regenerated with Python {pins['python']}; the generator uses the standard library only. F5 and F6 "
               "read the first derived file above; F7, T2, R1 and R3 to R6 the second. The generator checks both "
               "against the source and does not count or build again.")
    out.append("")
    m = json.load(open(manifest_path, encoding="utf-8"))
    out.append("## The posters")
    out.append("")
    out.append("| Id | Poster | Cards | Arrows | File |")
    out.append("|---|---|---:|---:|---|")
    for k, v in m.items():
        title = v["title"].replace("|", "\\|")
        out.append(f"| {k} | {title} | {v['cards']} | {v['arrows']} | `{v['file']}` |")
    out.append("")
    out.append("## Checking a citation")
    out.append("")
    out.append("`SHA256SUMS` covers every asset. A poster's state line, at its foot, names the same pin as the table "
               "above. The posters are SVG only: every browser renders them, and a render to PNG at a legible width "
               "runs to many megabytes a poster, so none is shipped.")
    out.append("")
    out.append(f"The posters were regenerated from the pinned source and compared byte for byte with the tagged "
               f"commit in workflow run [{pins['run']['id']}]({pins['run']['url']}), which passed before this release "
               "was created.")
    out.append("")
    out.append("No Lean was built to draw the posters: `lean-refs.json` was read once from a build of the folder and "
               "a run of Comparator made by hand, and the four papers were not read. What "
               f"the posters quote of {src['repository']} (Copyright 2026 Anthropic, PBC) stays under its Apache "
               "License 2.0; the posters' own layout, wording and counts are CC BY 4.0 (see `NOTICE`).")
    print("\n".join(out))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
