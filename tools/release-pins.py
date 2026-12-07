#!/usr/bin/env python3
"""Write a release's pins.json: the tag, the pin of the formalization and the commit it resolves to, the folder
read, the derived file with what it was counted with, the commit of this repository, the generator's Python, and
the workflow run.

    python3 tools/release-pins.py TAG LATTICES_COMMIT FULL_COMMIT > pins.json

Run by .github/workflows/release.yml, which reads LATTICES_COMMIT from diagrams/src/lat.py and resolves it
through the GitHub API. REPO and FOLDER are read here from diagrams/src/lat.py, as text; it stops unless the
LATTICES_COMMIT it is given is the one lat.py assigns and FULL_COMMIT begins with it, so that a release cannot
record a pin other than the one its posters were drawn at. LEAN_TACTICS_SHA256 is read from lat.py as well, and
what the tactics file was counted with from tools/meta-tactics.json; it stops unless the file hashes to its pin
and the meta file's commit is FULL_COMMIT, so that a release cannot record a derived file other than the one its
posters were drawn from. LEAN_REFS_SHA256 and tools/meta-lean-refs.json are read and checked the same way, for the
file read from a build. The commit of this repository and the run come from the workflow's environment (GITHUB_SHA,
GITHUB_RUN_ID, GITHUB_SERVER_URL, GITHUB_REPOSITORY); outside a workflow they are written as "local". The Pages
site serves the file, and its deploy job reads the tag back from it. Standard library only.
"""
import hashlib
import json
import os
import pathlib
import platform
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PINS = ROOT / "diagrams" / "src" / "lat.py"
TACTICS = ROOT / "diagrams" / "src" / "lean-tactics.json"
META = ROOT / "tools" / "meta-tactics.json"
REFS = ROOT / "diagrams" / "src" / "lean-refs.json"
META_REFS = ROOT / "tools" / "meta-lean-refs.json"


def pin_of(name, pattern):
    """The value lat.py assigns to `name`, read from its text as the workflows read LATTICES_COMMIT."""
    m = re.search(rf'^{name} = "({pattern})"', PINS.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit(f"release-pins: {PINS.relative_to(ROOT)} assigns no {name}")
    return m.group(1)


def main(tag, pin, full):
    env = os.environ
    here = (f"{env.get('GITHUB_SERVER_URL', 'https://github.com')}/"
            f"{env.get('GITHUB_REPOSITORY', 'scottcochran/lattices-diagrams')}")
    sha, run = env.get("GITHUB_SHA", "local"), env.get("GITHUB_RUN_ID", "local")
    recorded, repo, folder = pin_of("LATTICES_COMMIT", "[0-9a-f]+"), pin_of("REPO", r"[\w.-]+/[\w.-]+"), \
        pin_of("FOLDER", r"[\w.-]+")
    if pin != recorded:
        sys.exit(f"release-pins: given the pin {pin}, {PINS.relative_to(ROOT)} assigns {recorded}")
    if not re.fullmatch("[0-9a-f]{40}", full) or not full.startswith(pin):
        sys.exit(f"release-pins: {full} is not a full commit that begins with the pin {pin}")
    tactics = pin_of("LEAN_TACTICS_SHA256", "[0-9a-f]{64}")
    held = hashlib.sha256(TACTICS.read_bytes()).hexdigest()
    meta = json.loads(META.read_text(encoding="utf-8"))
    if held != tactics:
        sys.exit(f"release-pins: {TACTICS.relative_to(ROOT)} hashes to {held}, LEAN_TACTICS_SHA256 is {tactics}")
    if meta["commit"] != full:
        sys.exit(f"release-pins: {META.relative_to(ROOT)} was counted at {meta['commit']}, the pin resolves to {full}")
    refs = pin_of("LEAN_REFS_SHA256", "[0-9a-f]{64}")
    held = hashlib.sha256(REFS.read_bytes()).hexdigest()
    meta_refs = json.loads(META_REFS.read_text(encoding="utf-8"))
    if held != refs:
        sys.exit(f"release-pins: {REFS.relative_to(ROOT)} hashes to {held}, LEAN_REFS_SHA256 is {refs}")
    if meta_refs["commit"] != full:
        sys.exit(f"release-pins: {META_REFS.relative_to(ROOT)} was read at {meta_refs['commit']}, the pin resolves "
                 f"to {full}")
    print(json.dumps({
        "tag": tag,
        "source": {"repository": repo, "folder": folder, "pin": pin, "commit": full,
                   "url": f"https://github.com/{repo}/tree/{full}/{folder}"},
        "derived": {"LEAN_TACTICS_SHA256": {"sha256": tactics, "file": TACTICS.relative_to(ROOT).as_posix(),
                                            "counted": meta},
                    "LEAN_REFS_SHA256": {"sha256": refs, "file": REFS.relative_to(ROOT).as_posix(),
                                         "read": meta_refs}},
        "generator": {"commit": sha, "url": f"{here}/commit/{sha}"},
        "python": platform.python_version(),
        "run": {"id": run, "url": f"{here}/actions/runs/{run}"},
    }, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
