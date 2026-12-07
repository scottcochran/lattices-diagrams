#!/usr/bin/env python3
"""Write diagrams/src/lean-refs.json: what the folder's compiled declarations refer to, as Lean records it.

    uv run python tools/lean-refs.py --build <a built checkout's lattices/> --raw <a file outside this repository> \\
        [--comparator <a folder of Comparator's logs>] > diagrams/src/lean-refs.json

This is the one place a build of the folder is read. `--build` names the folder `lattices/` of a checkout of
anthropics/formal-math at LATTICES_COMMIT in which `lake exe cache get` and `lake build` have been run, with
`lake` on the PATH (PLAN.md, Phase 6, says how long that took and where). The posters do not need it: they read
the file written here, and the build of the posters checks that file against the source as it checks
lean-tactics.json. No poster is drawn from a build.

tools/lean-refs.lean is run in that folder with the folder's own toolchain. The folder declares each compared
theorem twice under one name, in `Challenge/` with `sorry` and in `proof/` with its proof, and one Lean
environment cannot hold both. So the script reads two: first every module but those of `Challenge/`, then those
of `Challenge/` alone. For the first it prints, for every declaration, the declarations its type and its value
refer to, and for each compared theorem the axioms it reaches. For the second it prints, for every declaration,
whether its value is `sorry` and whether the first environment has a declaration of that name with the same
type. That output is written to `--raw`, or read from it when the file is already there; its lines are sorted
before they are hashed, so the order Lean printed them in does not count. The folder's own
`scripts/PrintAxioms.lean`, which is `#print axioms` for each compared theorem, is run there too, and what it
prints is written beside the raw output, to `<raw>.axioms`, or read from it.

`--comparator` names a folder that holds a run of Comparator on that build, made beforehand with the folder's own
`../.github/scripts/comparator-check.sh` (PLAN.md, Phase 6): for each configuration its log, `<name>.log`, and
the configuration it was run with, `<name>.json`, and `tools.json`, the commits of the tools as the script
printed them. This tool does not run Comparator. It reads each verdict from its log: the log's last line, and
the two lines in which Comparator says that each kernel accepts the solution. Without `--comparator` the file
says that Comparator was not run.

It stops unless everything is what tools/meta-lean-refs.json records: the build folder at its `commit`, which
must be LATTICES_COMMIT, with no `.lean` file changed or untracked, and with nothing left for `lake build` to do;
the toolchain; Mathlib's commit in the manifest; the hash of tools/lean-refs.lean. To move any of them, change
the meta file first, run this, and update LEAN_REFS_SHA256 in diagrams/src/lat.py.

Words. A *constant* is a declaration of the compiled modules: what the source declares, and what Lean makes
beside it (constructors, recursors, projections, `_proof_1`, equation lemmas, matchers, instances it names). A
*declaration* is one the posters' reader finds in the source text (lat.py). A declaration is *joined* to the
constant of its file with its name, a private name's prefix left out and the `«»` around a part of a name left
out (Lean prints `Fn.at` for what the source writes `Fn.«at»`), or else to the one constant of its file whose
name ends with the name as written. *The theorems* are the 385 the comparator configurations name, as
`proof/` declares them.

A constant is *reached* from a constant when a walk from it arrives there: from a constant to every constant its
type or value refers to, from an inductive type to its constructors, from a constructor or a recursor to its
type. It is *used* when a theorem reaches it, and *stated with* when the type of a theorem refers to it or to a
constant that reaches it: what a reader of the statement alone would have to read. A declaration is used, or
stated with, when its constant is. Declaration A *refers to* declaration B when A's constant refers to B's in its
type or value (for an inductive type, also in the types of its constructors), or reaches it so through constants
no declaration is joined to. So A refers to what its own `_proof_1` uses, and also to what the type of a
projection it applies mentions: it is at least what A's term names, and can be more.

The file holds summaries only:

- `files_sha256`, `files`: the hash and the number of the folder's `.lean` files, computed as tools/tactics.py
  computes them, so the build can check that the source it reads is the source that was built;
- `raw_sha256`: the hash of the sorted lines of the raw output;
- `constants`: how many, by kind, and how many of each kind are used and are stated with;
- `axioms`: the axioms the theorems reach together, and how many declarations, the library's included, that
  walk reached (tools/lean-refs.lean's walk);
- `theorems`: for each theorem its name, under `is` the declaration its type is when its type is one name and
  nothing else (`theorem t : P`) and null otherwise, the axioms it reaches by that walk, the axioms Lean's
  `#print axioms` gives for it in the order Lean prints them, how many constants and joined declarations of the
  folder it is stated with, how many it reaches, and the length of the longest chain of declarations from it;
- `challenge`: of the constants of `Challenge/`'s modules, how many, of which kinds, how many have `sorry` for
  their value, how many the first environment declares too and with the same type, and every one that differs;
- `comparator`: for each configuration Comparator's verdict, or that it was not run;
- `declarations`: how many the reader finds outside `Challenge/`, how many are joined by name and by the name as
  written, those not joined by kind, and how many are used and stated with;
- `by_library` and `by_file`: `[constants, constants used, declarations joined, declarations used, declarations
  stated with]`;
- `unused`: by kind, the joined declarations no theorem reaches;
- `circles`: the sets of declarations that refer to each other in a circle;
- `chain`: the longest chain of declarations from a theorem, each referring to the next; among chains of that
  length, the one whose names come first;
- `graph_files`, the files and folders the meta file lists under `graph`, and `graph`: for every joined
  declaration of those files, the declarations of those files it refers to.

Standard library only, Python 3.12+.
"""
import collections
import hashlib
import json
import pathlib
import re
import subprocess
import sys

sys.setrecursionlimit(100000)         # a chain is followed one call a declaration

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "diagrams" / "src"))
import lat  # noqa: E402

META = ROOT / "tools" / "meta-lean-refs.json"
SCRIPT = ROOT / "tools" / "lean-refs.lean"
ALONE = "Challenge"                    # the library whose modules are read in an environment of their own
OKAY = "Your solution is okay!"        # Comparator's last line when it accepts a configuration
KERNELS = ["nanoda kernel accepts the solution", "Lean default kernel accepts the solution"]
CIRCLE_MOST = 6                        # the most declarations of a circle whose paths are all tried
_PRIVATE = re.compile(r"_private\.(?:.+?)\.0\.(.+)$")


def stop(msg):
    sys.exit("lean-refs.py: " + msg)


def run(cwd, *args):
    r = subprocess.run(list(args), cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        stop(f"{' '.join(args[:4])} failed in {cwd}: {(r.stderr or r.stdout).strip()[-600:]}")
    return r.stdout.strip()


def public(name):
    m = _PRIVATE.match(name)
    return m.group(1) if m else name


def check_build(build, meta, p):
    top = run(build, "git", "rev-parse", "--show-toplevel")
    if pathlib.Path(top) / lat.FOLDER != build:
        stop(f"{build} is not the folder {lat.FOLDER}/ of a checkout")
    if run(build, "git", "rev-parse", "HEAD") != meta["commit"] or p.full != meta["commit"]:
        stop(f"the build is at {run(build, 'git', 'rev-parse', 'HEAD')}, the posters at {p.full}, {META.name} has "
             f"{meta['commit']}")
    if run(build, "git", "status", "--porcelain", "--", "*.lean", "lakefile.toml", "lake-manifest.json",
           "lean-toolchain", "scripts", "comparator-*.json"):
        stop(f"a .lean file or a file of the build's set-up in {build} differs from the commit or is untracked")
    toolchain = (build / "lean-toolchain").read_text(encoding="utf-8").strip()
    manifest = json.loads((build / "lake-manifest.json").read_text(encoding="utf-8"))
    mathlib = [q["rev"] for q in manifest["packages"] if q["name"] == "mathlib"]
    script = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    got = {"toolchain": toolchain, "mathlib": mathlib[0] if len(mathlib) == 1 else None, "script_sha256": script}
    for k, v in got.items():
        if meta[k] != v:
            stop(f"{k} is {v}, {META.name} has {meta[k]}")
    run(build, "lake", "build", "--no-build")       # fails when a module is not built or is out of date


def read_raw(build, raw, roots, first, second, theorems):
    if not raw.exists():
        r = subprocess.run(["lake", "env", "lean", "--run", str(SCRIPT), ",".join(roots), ",".join(theorems),
                            *first, "--", *second], cwd=build, capture_output=True)
        if r.returncode != 0:
            stop(f"lean-refs.lean failed: {r.stderr.decode()[-600:]}")
        raw.write_bytes(r.stdout)
    lines = sorted(raw.read_text(encoding="utf-8").splitlines())
    consts, alone, axioms, together = {}, {}, {}, None
    for line in lines:
        j = json.loads(line)
        if "of" in j:
            axioms[j["of"]] = j["axioms"]
        elif "all" in j:
            together = j
        elif "c" in j:
            alone[j["c"]] = j
        elif j["n"] in consts:
            stop(f"{raw} has {j['n']} twice")
        else:
            consts[j["n"]] = j
    return consts, alone, axioms, together, hashlib.sha256(("\n".join(lines) + "\n").encode()).hexdigest()


def print_axioms(build, raw, theorems):
    """What `#print axioms` says of each theorem, from the folder's scripts/PrintAxioms.lean."""
    kept = raw.with_name(raw.name + ".axioms")
    if not kept.exists():
        kept.write_text(run(build, "lake", "env", "lean", "scripts/PrintAxioms.lean") + "\n", encoding="utf-8")
    said = dict(re.findall(r"^'(.+?)' depends on axioms: \[(.*?)\]$", kept.read_text(encoding="utf-8"),
                           re.M | re.S))
    if sorted(said) != sorted(theorems):
        stop(f"{kept} does not give the axioms of the {len(theorems)} theorems: it has {len(said)}, and "
             f"{sorted(set(said) ^ set(theorems))[:6]} are in one list only")
    return {t: [a.strip() for a in said[t].split(",") if a.strip()] for t in theorems}


def read_comparator(folder, p, meta):
    """-> for each configuration what its log says, or stop."""
    tools = json.loads((folder / "tools.json").read_text(encoding="utf-8"))
    if tools != meta["comparator"]:
        stop(f"{folder}/tools.json is not what {META.name} records under `comparator`")
    out = []
    for cfg in p.configs:
        name = cfg["file"][:-len(".json")]
        ran = json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))
        ours = json.loads((p.dir / cfg["file"]).read_text(encoding="utf-8"))
        if {**ours, "enable_nanoda": True} != ran:
            stop(f"{folder}/{name}.json is not {cfg['file']} with the second kernel switched on")
        lines = (folder / (name + ".log")).read_text(encoding="utf-8").splitlines()
        if not lines or lines[-1] != OKAY:
            stop(f"{folder}/{name}.log does not end with {OKAY!r}: it ends {lines[-1:]}")
        for kernel in KERNELS:
            if lines.count(kernel) != 1:
                stop(f"{folder}/{name}.log has the line {kernel!r} {lines.count(kernel)} times")
        out.append({"configuration": cfg["file"], "theorems": len(ran["theorem_names"]),
                    "permitted_axioms": sorted(ran["permitted_axioms"]), "nanoda": ran["enable_nanoda"],
                    "kernels": KERNELS, "verdict": lines[-1], "log_lines": len(lines),
                    "log_sha256": hashlib.sha256((folder / (name + ".log")).read_bytes()).hexdigest()})
    return out


def components(nodes, out):
    """Tarjan's strongly connected components, without recursion -> every component, each after all it reaches."""
    index, low, on, stack, found, n = {}, {}, set(), [], [], 0
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(out(root)))]
        index[root] = low[root] = n
        n += 1
        stack.append(root)
        on.add(root)
        while work:
            v, it = work[-1]
            for w in it:
                if w not in index:
                    index[w] = low[w] = n
                    n += 1
                    stack.append(w)
                    on.add(w)
                    work.append((w, iter(out(w))))
                    break
                if w in on:
                    low[v] = min(low[v], index[w])
            else:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == index[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        on.discard(w)
                        comp.append(w)
                        if w == v:
                            break
                    found.append(sorted(comp))
    return found


def dump(out):
    """One line for each entry of a long list or table, so a change is a change of lines."""
    def one(v):
        return json.dumps(v, ensure_ascii=False, separators=(", ", ": "))
    parts = []
    for k, v in out.items():
        if isinstance(v, list) and v and isinstance(v[0], (list, dict)):
            body = "[\n" + ",\n".join("  " + one(x) for x in v) + "\n ]"
        elif isinstance(v, dict) and v and all(isinstance(x, (list, dict)) for x in v.values()):
            body = "{\n" + ",\n".join(f"  {json.dumps(a, ensure_ascii=False)}: {one(b)}" for a, b in v.items()) + "\n }"
        else:
            body = one(v)
        parts.append(f" {json.dumps(k)}: {body}")
    return "{\n" + ",\n".join(parts) + "\n}\n"


def main():
    args = sys.argv[1:]
    if len(args) not in (4, 6) or args[0] != "--build" or args[2] != "--raw" or args[4:5] not in ([], ["--comparator"]):
        stop("usage: lean-refs.py --build <a built checkout's lattices/> --raw <file> [--comparator <folder>] "
             "> diagrams/src/lean-refs.json")
    build, raw = pathlib.Path(args[1]).resolve(), pathlib.Path(args[3]).resolve()
    comparator = pathlib.Path(args[5]).resolve() if len(args) == 6 else None
    if ROOT in raw.parents or (comparator and ROOT in comparator.parents):
        stop("--raw and --comparator must be outside this repository")
    meta = json.loads(META.read_text(encoding="utf-8"))
    p = lat.load()                                   # fails unless the posters' checkout is at LATTICES_COMMIT
    check_build(build, meta, p)
    theorems = list(p.statements)
    roots = [x["name"] for x in p.libs]
    files = [f for f in p.files.values() if f.module]
    first = sorted(f.module for f in files if f.library != ALONE)
    second = sorted(f.module for f in files if f.library == ALONE)
    consts, alone, axioms, together, raw_sha = read_raw(build, raw, roots, first, second, theorems)
    if sorted(axioms) != sorted(theorems) or {c["m"] for c in consts.values()} - set(first) \
            or {c["m"] for c in alone.values()} - set(second) or together is None:
        stop(f"{raw} was not written for these theorems and modules: delete it and run again")

    # the constants as numbers, and what each refers to
    names = sorted(consts)
    num = {n: i for i, n in enumerate(names)}
    ctors = collections.defaultdict(list)
    for n, c in consts.items():
        if c["k"] == "ctor":
            ctors[n.rsplit(".", 1)[0]].append(n)

    def links(n, what):
        c = consts[n]
        out = list(c[what]) if what == "t" else c["t"] + c["v"]
        if c["k"] == "inductive":
            out = out + ctors[n]
        elif c["k"] in ("ctor", "recursor"):
            out = out + [n.rsplit(".", 1)[0]]
        for y in out:
            if y not in num:
                stop(f"{n} refers to {y}, which is no constant of the modules")
        return [num[y] for y in out]

    refs = [links(n, "all") for n in names]
    of_type = [links(n, "t") for n in names]

    def walk(start):
        seen = bytearray(len(names))
        todo = []
        for i in start:
            if not seen[i]:
                seen[i] = 1
                todo.append(i)
        while todo:
            for y in refs[todo.pop()]:
                if not seen[y]:
                    seen[y] = 1
                    todo.append(y)
        return seen

    # join the reader's declarations to constants, file by file
    by_module = collections.defaultdict(dict)
    for n, c in list(consts.items()) + list(alone.items()):
        if public(n) in by_module[c["m"]]:
            stop(f"{c['m']} has two constants named {public(n)}")
        by_module[c["m"]][public(n)] = n
    const_of, decl_of, unjoined, by_suffix = {}, {}, [], 0      # Decl -> constant; constant -> Decl
    decls = [d for f in files if f.library != ALONE for d in f.decls]
    for f in sorted(files, key=lambda f: f.path):
        if f.library == ALONE:
            continue
        here = by_module[f.module]
        for d in f.decls:
            n = here.get(d.name) or here.get(d.name.replace("«", "").replace("»", ""))
            if n is None:
                cand = [c for k, c in here.items() if k == d.written or k.endswith("." + d.written)]
                if len(cand) == 1 and cand[0] not in decl_of:
                    n, by_suffix = cand[0], by_suffix + 1
            if n is None or n in decl_of:
                unjoined.append({"declaration": d.name, "kind": d.kind, "file": f.path, "line": d.line})
            else:
                const_of[d], decl_of[n] = n, d
    joined = bytearray(len(names))
    for n in decl_of:
        joined[num[n]] = 1

    # what a declaration refers to: joined declarations, met through constants that are none
    def mentions(i):
        """Types and values, and for an inductive type what its constructors' types refer to."""
        c = consts[names[i]]
        out = [num[y] for y in c["t"] + c["v"]]
        if c["k"] == "inductive":
            out = out + [num[y] for k in ctors[names[i]] for y in consts[k]["t"] if y != names[i]]
        return out

    refers = {}                                      # joined declaration's number -> those it refers to
    for o in sorted(num[n] for n in decl_of):
        out, seen, todo = set(), {o}, [o]
        while todo:
            for y in mentions(todo.pop()):
                if y not in seen:
                    seen.add(y)
                    if joined[y]:
                        out.add(y)
                    else:
                        todo.append(y)
        refers[o] = sorted(out)

    def name_of(i):
        return decl_of[names[i]].name

    # Circles: declarations that refer to each other, as the types of one `mutual` block do. A chain passes each
    # declaration once, so inside a circle every path that repeats nothing is tried; CIRCLE_MOST bounds that.
    comps = components(sorted(refers), lambda i: refers[i])
    circles = [c for c in comps if len(c) > 1]
    if any(len(c) > CIRCLE_MOST for c in circles):
        stop(f"a circle of {max(map(len, circles))} declarations: more than the {CIRCLE_MOST} this tool tries the "
             "paths of")
    comp_of = {i: k for k, c in enumerate(comps) for i in c}

    def paths(c, v):
        """Every path from v inside the circle c that repeats nothing."""
        out, work = [], [[v]]
        while work:
            path = work.pop()
            out.append(path)
            work.extend(path + [y] for y in refers[path[-1]] if comp_of[y] == comp_of[v] and y not in path)
        return out

    # the longest chain from each declaration, and among the longest the one whose names come first
    leave, depth = {}, {}                  # the longest chain that leaves the circle at once; the longest
    for c in comps:
        for v in c:
            leave[v] = 1 + max((depth[y] for y in refers[v] if comp_of[y] != comp_of[v]), default=0)
        for v in c:
            depth[v] = max(len(q) - 1 + leave[q[-1]] for q in paths(c, v)) if len(c) > 1 else leave[v]
    best = {}

    def chain_from(i):
        """The chain of depth[i] declarations from i whose names come first. Kept, so each is worked out once."""
        if i not in best:
            cands = []
            for q in (paths(comps[comp_of[i]], i) if len(comps[comp_of[i]]) > 1 else [[i]]):
                if len(q) - 1 + leave[q[-1]] != depth[i]:
                    continue
                nxt = [y for y in refers[q[-1]] if comp_of[y] != comp_of[i] and depth[y] == leave[q[-1]] - 1]
                cands.extend(q + chain_from(y) for y in nxt) if leave[q[-1]] > 1 else cands.append(q)
            best[i] = min(cands, key=lambda c: [name_of(z) for z in c])
        return best[i]

    starts = [num[t] for t in theorems]
    for t in theorems:
        if t not in decl_of:
            stop(f"the theorem {t} is joined to no declaration")
    used = walk(starts)
    stated = walk([y for i in starts for y in of_type[i]])
    printed = print_axioms(build, raw, theorems)
    rows = []
    for t, i in zip(theorems, starts):
        s, u = walk(of_type[i]), walk([i])
        what = consts[t]["is"]
        rows.append({"theorem": t, "is": decl_of[what].name if what in decl_of else what,
                     "axioms": axioms[t], "print_axioms": printed[t],
                     "stated_with": [sum(s), sum(1 for a, b in zip(s, joined) if a and b)],
                     "reaches": [sum(u), sum(1 for a, b in zip(u, joined) if a and b)],
                     "chain": depth[i]})
    deepest = max(depth[i] for i in starts)
    chain = min((chain_from(i) for i in starts if depth[i] == deepest), key=lambda c: [name_of(z) for z in c])

    def entry(i):
        d = decl_of[names[i]]
        return {"declaration": d.name, "kind": d.kind, "file": d.file, "line": d.line}

    def five(cs, ds):
        return [len(cs), sum(used[i] for i in cs), len(ds), sum(used[i] for i in ds), sum(stated[i] for i in ds)]

    kinds = collections.Counter(c["k"] for c in consts.values())
    kinds_used = collections.Counter(consts[names[i]]["k"] for i in range(len(names)) if used[i])
    kinds_stated = collections.Counter(consts[names[i]]["k"] for i in range(len(names)) if stated[i])
    by_file, by_library = {}, collections.defaultdict(lambda: [0, 0, 0, 0, 0])
    for f in sorted(files, key=lambda f: f.path):
        if f.library == ALONE:
            continue
        cs = [num[n] for n in by_module[f.module].values()]
        ds = [num[const_of[d]] for d in f.decls if d in const_of]
        by_file[f.path] = five(cs, ds)
        by_library[f.library] = [a + b for a, b in zip(by_library[f.library], by_file[f.path])]
    prefixes = meta["graph"]
    drawn = sorted((num[n] for n, d in decl_of.items()
                    if any(d.file == q or d.file.startswith(q + "/") for q in prefixes)),
                   key=lambda i: (decl_of[names[i]].file, decl_of[names[i]].line))
    label = {i: name_of(i) for i in drawn}
    if len(set(label.values())) != len(label):
        stop("two declarations of the graph's files have one name")

    out = {k: v for k, v in meta.items() if k not in ("graph", "comparator")}
    out["what"] = ("what the compiled declarations of the folder refer to, read from a build of it at the commit; "
                   "the posters are not drawn from a build and check this file against the source")
    out["files_sha256"], out["files"] = lat.files_sha256(p), len(p.files)
    out["raw_sha256"] = raw_sha
    out["constants"] = {"all": len(consts), "used": sum(used), "stated_with": sum(stated),
                        "kinds": {k: [kinds[k], kinds_used[k], kinds_stated[k]] for k in sorted(kinds)}}
    out["axioms"] = {"reached": together["all"], "axioms": together["axioms"]}
    out["theorems"] = rows
    there = [n for n, c in alone.items() if c["there"] is not None]
    out["challenge"] = {"constants": len(alone),
                        "kinds": dict(sorted(collections.Counter(c["k"] for c in alone.values()).items())),
                        "sorry": sum(c["sorry"] for c in alone.values()), "there": len(there),
                        "same_type": sum(c["type"] for c in alone.values()),
                        "theorems": sum(1 for t in theorems if t in alone and alone[t]["k"] == "theorem"
                                        and alone[t]["sorry"] and alone[t]["type"] and alone[t]["there"] == "theorem"),
                        "differing": sorted(n for n, c in alone.items() if not c["type"])}
    out["comparator"] = {"run": bool(comparator), "tools": meta["comparator"] if comparator else None,
                         "configurations": read_comparator(comparator, p, meta) if comparator else []}
    n_used = sum(used[num[n]] for n in decl_of)
    out["declarations"] = {"read": len(decls), "joined": len(decl_of), "joined_as_written": by_suffix,
                           "unjoined": dict(sorted(collections.Counter(u["kind"] for u in unjoined).items())),
                           "used": n_used, "unused": len(decl_of) - n_used,
                           "stated_with": sum(stated[num[n]] for n in decl_of)}
    out["by_library"] = dict(by_library)
    out["by_file"] = by_file
    out["unused"] = dict(sorted(collections.Counter(d.kind for n, d in decl_of.items() if not used[num[n]]).items()))
    out["circles"] = sorted(sorted(name_of(i) for i in c) for c in circles)
    out["chain"] = [entry(i) for i in chain]
    out["graph_files"] = prefixes
    out["graph"] = {label[i]: sorted(label[y] for y in refers[i] if y in label) for i in drawn}
    sys.stdout.write(dump(out))
    print(f"lean-refs.py: {len(unjoined)} declarations not joined", file=sys.stderr)
    for u in unjoined[:40]:
        print("  ", u, file=sys.stderr)


if __name__ == "__main__":
    main()
