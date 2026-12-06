#!/usr/bin/env python3
"""Say whether the folder the posters read has changed past the pin.

    python3 tools/check-pin.py

Reads LATTICES_COMMIT, REPO and FOLDER from diagrams/src/lat.py, as text, and asks GitHub with git: it fetches
the commits and trees of REPO's default branch, without the files, into a temporary directory, and removes it.
Needs no checkout of the formalization, no account and no token (REPO is public), and changes nothing.

REPO holds several projects, and its default branch moves for the others. So the question is not whether the
branch has a commit past the pin, but whether such a commit changes a path the posters read (READ, below: the
folder alone). It reports:

  - the commit LATTICES_COMMIT names, and the head of the default branch;
  - how many commits the branch has past the pin, and which of them change a path of READ;
  - whether each path of READ is the same tree at the head as at the pin, by git's hash of the tree: the same
    hash means every file under it is the same, byte for byte.

Exit 0: the branch holds the pin and every path of READ is the same at its head. Exit 1: a path of READ differs
at the head, or the branch no longer holds the pin, or LATTICES_COMMIT names no commit of it. Exit 2: GitHub
could not be asked, or lat.py does not assign a pin; nothing is known. .github/workflows/sources.yml runs this
daily. It only reports: a move is taken in with the proof-posters:moving-pins skill. Standard library only.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
PINS = ROOT / "diagrams" / "src" / "lat.py"
SHOWN = 20          # the most commits listed, the newest


class Unknown(Exception):
    """GitHub could not be asked, or lat.py does not say what to ask."""


def pin(name, pattern):
    """The value lat.py assigns to `name`, read from its text as the workflows read LATTICES_COMMIT."""
    m = re.search(rf'^{name} = "({pattern})"', PINS.read_text(encoding="utf-8"), re.M)
    if not m:
        raise Unknown(f"{PINS.relative_to(ROOT)} assigns no {name}")
    return m.group(1)


def git(where, *args, ok=(0,)):
    """git's output, stripped; None when it exits with a code of `ok` other than 0."""
    try:
        r = subprocess.run(["git", "-C", str(where), *args], capture_output=True, text=True)
    except FileNotFoundError:
        raise Unknown("git is not installed") from None
    if r.returncode not in ok:
        raise Unknown(f"git {' '.join(args)}: {r.stderr.strip() or 'failed'}")
    return r.stdout.strip() if r.returncode == 0 else None


def main():
    commit, repo = pin("LATTICES_COMMIT", "[0-9a-f]+"), pin("REPO", r"[\w.-]+/[\w.-]+")
    read = [pin("FOLDER", r"[\w.-]+")]      # READ: the paths of REPO the posters read
    url = f"https://github.com/{repo}"

    with tempfile.TemporaryDirectory() as tmp:
        git(tmp, "init", "--quiet", "--bare")
        ref = git(tmp, "ls-remote", "--symref", url, "HEAD")
        m = re.search(r"^ref: refs/heads/(\S+)\s+HEAD$", ref, re.M)
        if not m:
            raise Unknown(f"{url} names no default branch")
        branch = m.group(1)
        git(tmp, "fetch", "--quiet", "--filter=blob:none", url, f"refs/heads/{branch}:refs/heads/{branch}")
        head = git(tmp, "rev-parse", f"refs/heads/{branch}")

        full = git(tmp, "rev-parse", "--verify", "--quiet", commit + "^{commit}", ok=(0, 1, 128))
        if full is None:
            print(f"LATTICES_COMMIT = {commit} names no commit of {branch}, the default branch of {repo}.")
            print("MOVED: the pin is not in the branch's history. Whether the posters check can still check the "
                  "formalization out at it was not asked.")
            return 1
        print(f"LATTICES_COMMIT = {commit} names {full} of {repo}, committed "
              f"{git(tmp, 'show', '-s', '--format=%cs', full)}.")

        if head == full:
            print(f"{branch}, the default branch, is at the pin: no commit is newer.")
            print("The pin holds.")
            return 0
        print(f"{branch}, the default branch, is at {head}.")
        if git(tmp, "merge-base", "--is-ancestor", full, head, ok=(0, 1)) is None:
            behind = git(tmp, "rev-list", "--count", f"{head}..{full}")
            print(f"It does not hold the pin: {behind} commit{'s' * (behind != '1')} of the pin's history "
                  f"{'is' if behind == '1' else 'are'} not in it.")
            print(f"MOVED: {branch} no longer holds the pin. The posters are still those of the pin. To take a "
                  "move in, see the proof-posters:moving-pins skill.")
            return 1
        ahead = int(git(tmp, "rev-list", "--count", f"{full}..{head}"))
        print(f"{ahead} commit{'s' * (ahead != 1)} past the pin.")

        changed = []
        for path in read:
            log = git(tmp, "log", "--format=%h  %cs  %s", "--abbrev=10", f"{full}..{head}", "--", path)
            log = log.splitlines() if log else []
            same = git(tmp, "rev-parse", f"{full}:{path}") == \
                git(tmp, "rev-parse", "--verify", "--quiet", f"{head}:{path}", ok=(0, 1, 128))
            if same:
                print(f"{path}/ is the same tree at the head as at the pin ({git(tmp, 'rev-parse', f'{full}:{path}')}); "
                      f"{len(log)} of the {ahead} commit{'s' * (ahead != 1)} change{'s' * (len(log) == 1)} a file "
                      "under it" + (", and between them they change nothing." if log else "."))
                continue
            changed.append(path)
            print(f"{path}/ differs at the head. {len(log)} of the {ahead} commit{'s' * (ahead != 1)} "
                  f"change{'s' * (len(log) == 1)} a file under it"
                  + (f", the last {SHOWN} listed:" if len(log) > SHOWN else ":"))
            for ln in log[:SHOWN]:
                print("  " + ln)
            files = git(tmp, "diff", "--name-only", full, head, "--", path).splitlines()
            print(f"{len(files)} file{'s' * (len(files) != 1)} under {path}/ differ{'s' * (len(files) == 1)} between "
                  "the pin and the head.")
        if changed:
            print(f"MOVED: {', '.join(p + '/' for p in changed)} of {repo} changed past LATTICES_COMMIT. The "
                  "posters are still those of the pin, and the posters check still passes. To take the move in, "
                  "see the proof-posters:moving-pins skill.")
            return 1
        print("The pin holds: what the posters read is the same at the head.")
        return 0


if __name__ == "__main__":
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    try:
        sys.exit(main())
    except Unknown as e:
        print(f"NOT CHECKED: {e}")
        sys.exit(2)
