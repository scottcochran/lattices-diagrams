#!/usr/bin/env python3
"""Write diagrams/src/lean-tactics.json: the tactic steps written in the folder's Lean files, counted from their text.

    uv run python tools/tactics.py --skill <the plugin's skills/reading-tactics> > diagrams/src/lean-tactics.json

Reads every `.lean` file of the folder `lattices/` in the checkout of anthropics/formal-math with the
proof-posters plugin's count-tactics.py, whose docstring states the lexical rule and where it is wrong, and sorts
the words by tools/tactic-families.toml, this repository's copy of the plugin's families file with words and one
family added. No Lean is built and nothing is elaborated: the counts are of words in the text. The plugin is not
part of this repository, which is why the posters read a file written here and not the source: --skill names the
directory of its reading-tactics skill (under
~/.claude/plugins/cache/riemann-diagrams/proof-posters/<version>/skills/).

It stops unless everything is what tools/meta-tactics.json records: the checkout at its `commit`, which must be
LATTICES_COMMIT, with no `.lean` file changed or untracked; the script's rule number; the hash of the script; the
hash of the families file. It stops, too, unless the words of the family `own` are the tactic words the folder's
files declare (OWN below). To move any of them, change the meta file or the families file first, run this, and
update LEAN_TACTICS_SHA256 in diagrams/src/lat.py; F5 and F6 then say what they no longer expect.

The file holds summaries only:

- `files_sha256`: the SHA-256 of one `<sha256>  <path>` line per file read, in path order, the path from the top
  of the checkout. The build computes it again from the files it reads, so the file cannot stand for other bytes;
- `totals`, as count-tactics.py gives them, with `tactic_declarations` (declarations with at least one step) and
  `unclassified_words`;
- `families`: per family its sentence, the words added in this repository, its steps, the declarations with at
  least one of its steps, every word of it that was seen with its steps and declarations, and its words never
  seen;
- `unclassified`, the UNCLASSIFIED_TOP words no family holds with the most steps, and `unclassified_rest`, the
  steps and words beyond them; `attributes`, the ATTRIBUTES_TOP written most, and `attributes_rest`;
- `own`: every tactic word the folder's files declare, with the file and line of its first declaration in path
  order, the keyword that declares it, and how many declarations of it there are;
- `areas`: per Lean library of the lakefile (the reader's `library` of a file; a file no library holds is under
  NO_LIBRARY) its files, declarations, declarations with a `by`, steps, steps by family and unclassified steps;
- `subareas`, the same one folder deeper: the first folder under the library's own, or TOP for a file directly
  in it;
- `histogram`: the declarations with at least one step, by how many steps they have, in the buckets BUCKETS;
- `findings`: every step of the families FINDINGS, counted per file and word, with the declarations that hold it;
- `longest`: the LONGEST declarations with the most steps (steps, then file, then line), with file, line and
  steps by family;
- `named`: the theorems Comparator is given (the reader's `statements`: the names of the three configurations),
  each with the file and line of the declaration of that name outside Challenge, its steps and its steps by
  family, or `absent` when the rule finds no declaration of that name in that file.

A tactic word is declared (OWN) by a line that starts, after any `@[…]` and `local`, `scoped` or `private`, with
`syntax`, `macro` or `elab`, whose head (to the first `=>`, or to the next line that is empty or starts in
column 0) ends with `: tactic`; the word is its first quoted string, without the spaces at its ends. Comments are
blanked first. That is a reading of text: a tactic declared another way is not found, and what a word expands to
is not read.

Standard library only, Python 3.12+.
"""
import collections
import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "diagrams" / "src"))
import lat  # noqa: E402

FAMILIES = ROOT / "tools" / "tactic-families.toml"
META = ROOT / "tools" / "meta-tactics.json"
UNCLASSIFIED_TOP = 45
ATTRIBUTES_TOP = 24
LONGEST = 24
BUCKETS = [1, 2, 4, 8, 16, 32, 64, 128, 256]   # lower bounds: 1, 2–3, 4–7, …, 256 and more
FINDINGS = ("trust", "left-in")
NO_LIBRARY = "(no library)"
TOP = "(top level)"
OWN = re.compile(r"^[ \t]*(?:@\[[^\]]*\][ \t\n]*)?(?:(?:local|scoped|private)[ \t]+)*(syntax|macro|elab)\b", re.M)


def git(path, *args):
    r = subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"tactics.py: git {' '.join(args)} failed in {path}: {r.stderr.strip()}")
    return r.stdout.strip()


def ranked(counter):
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))


def uncommented(raw):
    """`raw` with comments replaced by spaces, strings kept (count-tactics' blank removes those too)."""
    text = re.sub(r"/-.*?-/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), raw, flags=re.S)
    return re.sub(r"--[^\n]*", lambda m: " " * len(m.group(0)), text)


def declared(raw):
    """-> [(word, line, keyword)]: the tactic words a file declares (OWN, in the docstring above)."""
    text, out = uncommented(raw), []
    for m in OWN.finditer(text):
        rest = text[m.end():]
        end = re.search(r"=>|\n[ \t]*\n|\n(?=\S)", rest)
        head = rest[:end.start() if end else len(rest)]
        cat = re.search(r":[ \t]*([A-Za-z_.]+)[ \t]*$", head.strip())
        atom = re.search(r'"([^"]*)"', head)
        if cat and cat.group(1) == "tactic" and atom:
            out.append((atom.group(1).strip(), text.count("\n", 0, m.start()) + 1, m.group(1)))
    return out


def area(p, f):
    """-> (library, the folder one deeper), for a file of the reader."""
    if f.library is None:
        return NO_LIBRARY, None
    src = next(x["src"] for x in p.libs if x["name"] == f.library)
    rel = f.path if src == "." else f.path[len(src) + 1:]
    parts = rel.split("/")                       # the library's name, then its folders, then the file
    return f.library, f"{f.library}/{parts[1]}" if len(parts) > 2 else f"{f.library}/{TOP}"


def count(ct, data, family, p):
    combinators = set(data["families"]["combinators"]["tactics"])
    ignore = set(data["ignore"]["words"])
    words, word_decls, fam_decls, attributes = (collections.Counter() for _ in range(4))
    areas = collections.defaultdict(collections.Counter)
    subareas = collections.defaultdict(collections.Counter)
    hist = collections.Counter()
    longest, found, by_file, digest = [], {}, collections.defaultdict(list), hashlib.sha256()
    own = collections.defaultdict(list)
    n_decl = n_by = n_tac = n_sorry = 0
    on_disk = sorted(f.relative_to(p.dir).with_suffix("").as_posix() for f in p.dir.rglob("*.lean")
                     if ".lake" not in f.relative_to(p.dir).parts)
    if on_disk != sorted(p.files):
        sys.exit("tactics.py: the reader's files are not the `.lean` files of the folder")
    for path in on_disk:
        rel = path + ".lean"
        raw = (p.dir / rel).read_bytes()
        digest.update(f"{hashlib.sha256(raw).hexdigest()}  {lat.FOLDER}/{rel}\n".encode())
        source = raw.decode("utf-8")
        for w, line, how in declared(source):
            own[w].append({"file": rel, "line": line, "how": how})
        text = ct.blank(source)
        n_sorry += len(re.findall(r"(?<![A-Za-z0-9_'.])sorry(?![A-Za-z0-9_'?!])", text))
        for m in ct.ATTRIBUTE.finditer(text):
            for part in m.group(1).split(","):
                ws = [w for w in part.split() if w not in ("local", "scoped")]
                if ws:
                    attributes[ws[0]] += 1
        a, sub = area(p, p.files[path])
        tallies = [areas[a]] + ([subareas[sub]] if sub else [])
        for t in tallies:
            t["files"] += 1
        for kind, name, line, body in ct.declarations(text):
            heads, has_by = ct.steps(body, family, combinators, ignore)
            n_decl += 1
            n_by += has_by
            c = collections.Counter(heads)
            byfam = collections.Counter()
            for w, n in c.items():
                byfam[family.get(w, "unclassified")] += n
            by_file[rel].append({"name": name, "line": line, "kind": kind, "steps": len(heads),
                                 "families": dict(sorted(byfam.items()))})
            for t in tallies:
                t["declarations"] += 1
                t["with_by"] += has_by
                t["steps"] += len(heads)
                for k, n in byfam.items():
                    t["family:" + k] += n
            if not heads:
                continue
            n_tac += 1
            words.update(c)
            word_decls.update(c.keys())
            fam_decls.update(byfam.keys())
            hist[max(b for b in BUCKETS if b <= len(heads))] += 1
            longest.append((-len(heads), rel, line, name, dict(sorted(byfam.items()))))
            longest = sorted(longest)[:LONGEST]
            for w in sorted(c):
                if family.get(w) in FINDINGS:
                    e = found.setdefault((family[w], rel, w), {"word": w, "family": family[w], "file": rel,
                                                               "steps": 0, "declarations": 0, "first": name,
                                                               "line": line})
                    e["steps"] += c[w]
                    e["declarations"] += 1

    listed = sorted(data["families"]["own"]["tactics"])
    if listed != sorted(own):
        sys.exit(f"tactics.py: the family `own` of {FAMILIES.name} lists {len(listed)} words and the files declare "
                 f"{len(own)}: only listed {sorted(set(listed) - set(own))}, only declared "
                 f"{sorted(set(own) - set(listed))}")

    fams = {}
    for name, entry in data["families"].items():
        seen = {w: {"steps": words[w], "declarations": word_decls[w]} for w in entry["tactics"] if words[w]}
        fams[name] = {"say": entry["say"], "added": entry["added"], "steps": sum(v["steps"] for v in seen.values()),
                      "declarations": fam_decls[name],
                      "words": dict(sorted(seen.items(), key=lambda kv: (-kv[1]["steps"], kv[0]))),
                      "never": [w for w in entry["tactics"] if not words[w]]}
    uncl = ranked(collections.Counter({w: n for w, n in words.items() if w not in family}))
    classified = sum(v["steps"] for v in fams.values())
    attrs = ranked(attributes)

    def tally(t):
        return {"files": t["files"], "declarations": t["declarations"], "with_by": t["with_by"], "steps": t["steps"],
                "unclassified": t["family:unclassified"],
                "families": {k: t["family:" + k] for k in fams if t["family:" + k]}}

    out = {"files_sha256": digest.hexdigest()}
    out["totals"] = {"files": len(on_disk), "declarations": n_decl, "declarations_with_by": n_by,
                     "tactic_declarations": n_tac, "steps": sum(words.values()), "classified": classified,
                     "unclassified": sum(words.values()) - classified, "unclassified_words": len(uncl),
                     "sorry_tokens": n_sorry}
    out["families"] = dict(sorted(fams.items(), key=lambda kv: (-kv[1]["steps"], kv[0])))
    out["unclassified"] = [{"word": w, "steps": n, "declarations": word_decls[w]} for w, n in uncl[:UNCLASSIFIED_TOP]]
    out["unclassified_rest"] = {"words": len(uncl[UNCLASSIFIED_TOP:]),
                                "steps": sum(n for _, n in uncl[UNCLASSIFIED_TOP:])}
    out["attributes"] = [{"attribute": w, "uses": n} for w, n in attrs[:ATTRIBUTES_TOP]]
    out["attributes_rest"] = {"attributes": len(attrs[ATTRIBUTES_TOP:]),
                              "uses": sum(n for _, n in attrs[ATTRIBUTES_TOP:])}
    out["own"] = [{"word": w, **own[w][0], "declared": len(own[w]), "steps": words[w],
                   "declarations": word_decls[w]} for w in sorted(own, key=lambda w: (-words[w], w))]
    out["areas"] = {k: tally(areas[k]) for k in sorted(areas)}
    out["subareas"] = {k: tally(subareas[k]) for k in sorted(subareas)}
    out["histogram"] = [{"from": b, "declarations": hist[b]} for b in BUCKETS]
    out["findings"] = sorted(found.values(), key=lambda x: (x["family"], x["file"], x["word"]))
    out["longest"] = [{"declaration": name, "file": rel, "line": line, "steps": -n, "families": byfam}
                      for n, rel, line, name, byfam in longest]
    named = []
    for st in p.statements.values():
        d = st["proof"]
        rel = d.file + ".lean"
        got = [x for x in by_file[rel] if x["name"] == d.name]
        e = {"name": d.name, "config": st["config"], "paper": st["paper"], "tier": st["tier"], "file": rel}
        named.append({**e, **({k: got[0][k] for k in ("line", "steps", "families")} if len(got) == 1
                              else {"absent": True})})
    out["named"] = named
    return out


def main():
    args = sys.argv[1:]
    if len(args) != 2 or args[0] != "--skill":
        sys.exit(__doc__.split("\n\n")[1])
    skill = pathlib.Path(args[1]).expanduser().resolve()
    meta = json.loads(META.read_text(encoding="utf-8"))
    script = skill / "scripts" / "count-tactics.py"
    spec = importlib.util.spec_from_file_location("count_tactics", script)
    ct = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ct)
    fam_sha = hashlib.sha256(FAMILIES.read_bytes()).hexdigest()
    script_sha = hashlib.sha256(script.read_bytes()).hexdigest()
    if (ct.RULE, script_sha, fam_sha) != (meta["rule"], meta["script_sha256"], meta["families_sha256"]):
        sys.exit(f"tactics.py: rule {ct.RULE}, script {script_sha[:12]}… and families {fam_sha[:12]}…; "
                 f"{META.name} has rule {meta['rule']}, {meta['script_sha256'][:12]}… and "
                 f"{meta['families_sha256'][:12]}…")
    p = lat.load()                       # fails unless the checkout is at LATTICES_COMMIT
    if p.full != meta["commit"] or git(lat.CHECKOUT, "rev-parse", "HEAD") != meta["commit"]:
        sys.exit(f"tactics.py: the checkout is at {p.full}, {META.name} has {meta['commit']}")
    if git(lat.CHECKOUT, "status", "--porcelain", "--", f"{lat.FOLDER}/*.lean"):
        sys.exit(f"tactics.py: a .lean file in {lat.CHECKOUT / lat.FOLDER} differs from the commit or is untracked")

    data, family = ct.load_families(FAMILIES)
    out = dict(meta)
    out["what"] = ("tactic steps counted from Lean source text by a lexical rule; nothing was elaborated or built")
    out.update(count(ct, data, family, p))
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
