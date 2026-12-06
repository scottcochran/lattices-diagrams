#!/usr/bin/env python3
"""Write a release's pins.json: the tag, the pin of the formalization and the commit it resolves to, the folder
read, the commit of this repository, the generator's Python, and the workflow run.

    python3 tools/release-pins.py TAG LATTICES_COMMIT FULL_COMMIT > pins.json

Run by .github/workflows/release.yml, which reads LATTICES_COMMIT from diagrams/src/lat.py and resolves it
through the GitHub API. REPO and FOLDER are read here from diagrams/src/lat.py, as text; it stops unless the
LATTICES_COMMIT it is given is the one lat.py assigns and FULL_COMMIT begins with it, so that a release cannot
record a pin other than the one its posters were drawn at. The posters read no derived file, so there is none to
record. The commit of this repository and the run come from the workflow's environment (GITHUB_SHA,
GITHUB_RUN_ID, GITHUB_SERVER_URL, GITHUB_REPOSITORY); outside a workflow they are written as "local". The Pages
site serves the file, and its deploy job reads the tag back from it. Standard library only.
"""
import json
import os
import pathlib
import platform
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PINS = ROOT / "diagrams" / "src" / "lat.py"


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
    print(json.dumps({
        "tag": tag,
        "source": {"repository": repo, "folder": folder, "pin": pin, "commit": full,
                   "url": f"https://github.com/{repo}/tree/{full}/{folder}"},
        "generator": {"commit": sha, "url": f"{here}/commit/{sha}"},
        "python": platform.python_version(),
        "run": {"id": run, "url": f"{here}/actions/runs/{run}"},
    }, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
