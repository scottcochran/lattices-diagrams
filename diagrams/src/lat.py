"""Reading the formalization at its pinned commit: the Lean files of the folder `lattices/` of
anthropics/formal-math and the documents beside them.

Everything a diagram says about the formalization is derived here from the files, strictly: a checkout at another
commit than the one the diagrams were written against, a table of the README whose header changed, a Challenge
file whose theorems are not the ones its comparator configuration names, or a compared theorem with no proof or
two raises, so the generator prints ERROR instead of drawing something stale.

No Lean is built. A declaration is found by its keyword at the start of a line, its full name by the `namespace`
lines around it, its signature by the text up to the first `:=` outside brackets. That is a reading of the source
text: it does not elaborate anything, and what it makes of `open`, `variable` or a notation is a guess that the
posters mark as one. The imports are exact, because `import` lines are.

The declaration reader, the Markdown helpers and the checks of a checkout are taken from grh-lean-diagrams'
grh.py (Apache-2.0, same author); what is read with them is this repository's own.

  load()                 the formalization (Proof), after the commit check; read once per run
  Proof.libs             lakefile.toml: the Lean libraries, each with the comment above it
  Proof.files            every Lean file: library, module, title, head, imports, declarations, lines
  Proof.papers           README.md: the table of the four papers
  Proof.formalized       README.md: the table "What is formalized"
  Proof.configs          the comparator configurations, each with its Challenge and Solution file
  Proof.statements       every theorem Comparator compares: its proposition, its place in a Challenge file, the
                         configuration that names it, and the declaration of the same name that proves it
  Proof.index(paper)     docs/INDEX.md: the items of one paper, each with the files and names it lists and the
                         declaration found for each name; raises on a file or a name the folder does not have
  Proof.departures()     docs/departures.md: its sections, each with its bullets or its paragraphs
  Proof.visible(path)    the files a file imports, directly or through others
  Proof.names(a, b)      whether the source text of declaration b names declaration a, as read here
  rich(md)               Markdown of the documents and docstrings to the drawing library's rich text
  read_tactics()         lean-tactics.json, the tactic steps of the folder's Lean files counted from their text by
                         tools/tactics.py, checked against LEAN_TACTICS_SHA256, the pin and the files read here
"""
import collections
import functools
import hashlib
import json
import os
import pathlib
import re
import subprocess
import tomllib

import lib

ROOT = pathlib.Path(__file__).resolve().parents[2]          # lattices-diagrams
CHECKOUT = pathlib.Path(os.environ.get("FORMAL_MATH") or ROOT.parent / "formal-math")

# The state the diagrams were written against: the commit of anthropics/formal-math every file is read from. The
# build fails if the checkout is at another commit; bump it after reading what changed. CI checks the repository
# out at exactly this (.github/workflows/posters.yml). The repository holds other projects; the posters read the
# folder FOLDER alone.
LATTICES_COMMIT = "6bb031d7ec"

# diagrams/src/lean-tactics.json, which F5 and F6 read: the tactic steps of the folder's Lean files, counted from
# their text by tools/tactics.py with the proof-posters plugin's count-tactics.py. The build fails if the file no
# longer hashes to this, so that a recount is read before the posters are redrawn from it.
LEAN_TACTICS_SHA256 = "91d3e24946a3b5e9fc64e9c43984b2674d3fc20b2583bfe047ab8ae8175a9096"
REPO = "anthropics/formal-math"
REPO_URL = "https://github.com/" + REPO
FOLDER = "lattices"

KINDS = ("theorem", "lemma", "def", "abbrev", "structure", "class", "instance", "inductive")
# One colour for each paper, the same on every poster, and one for each library where libraries are drawn. The
# hues carry no meaning beyond telling them apart.
PAPER_ACCENT = {1: "blue", 2: "teal", 3: "violet", 4: "brown"}
LIB_ACCENT = {"CryptoDefs": "teal", "ConsistencyDefs": "green", "PaperDefs": "blue", "PaperDetails": "violet",
              "Challenge": "amber", "Solution": "brown", "CryptoMeta": "grey", "Crypto": "grey",
              "CryptoConsistency": "grey", "QLStatement": "pink", "QLMeta": "grey", "QL": "red"}


# ------------------------------------------------------------------------------------------------ git
def git_rev(path, pin, what):
    """The full commit of a checkout, checked against `pin`."""
    out = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True)
    if out.returncode:
        raise ValueError(f"{path}: not a git checkout; set FORMAL_MATH to a checkout of {REPO}")
    full = out.stdout.strip()
    if not full.startswith(pin):
        raise ValueError(f"{what} is at {full[:10]}, the diagrams were written against {pin}")
    return full


def git_at(path, pin, what):
    """The commit of a checkout, ten characters, checked against `pin`; a dirty tree under FOLDER gets a trailing
    +. A fixed length, not git's --short, so that two checkouts with different object counts print the same."""
    full = git_rev(path, pin, what)
    dirty = subprocess.run(["git", "-C", str(path), "status", "--porcelain", "--", FOLDER],
                           capture_output=True, text=True).stdout
    return full[:10] + ("+" if dirty.strip() else "")


def linked(url, text):
    """A link run, or the text alone when there is no target."""
    return f"[[@{url}|{text}]]" if url else text


# ------------------------------------------------------------------------------------------------ Lean, as text
_T0 = re.compile(r"/-|--")
_TN = re.compile(r"/-|-/")
_MODS = r"(?:(?:private|protected|noncomputable|nonrec|scoped|local|public|meta|unsafe|partial)\s+)*"
# `class inductive` is one keyword, read as a class. The parenthesis an instance may have before its name is its
# priority; any other is a binder, and the instance has no name.
_DECL = re.compile(r"^(?:@\[[^\]\n]*\]\s*)*" + _MODS
                   + r"(theorem|lemma|def|abbrev|structure|class[ \t]+inductive|class|instance|inductive)\b"
                   r"[ \t]*(?:\(priority\b[^)\n]*\)[ \t]*)?([^\s({\[:⦃]*)")
# A line of attributes and modifiers alone: the keyword of its declaration opens the next line, indented.
_LEAD = re.compile(r"(?:@\[[^\]\n]*\]\s*)*(?:private|protected|noncomputable|nonrec|scoped|local|public|meta|unsafe|partial)"
                   r"(?:\s+(?:private|protected|noncomputable|nonrec|scoped|local|public|meta|unsafe|partial))*")
_SCOPE = re.compile(r"^(?:noncomputable\s+|public\s+|private\s+|meta\s+|@\[expose\]\s+)*(namespace|section|mutual)\b"
                    r"[ \t]*(\S*)")
_END = re.compile(r"^end\b[ \t]*(\S*)")
_OPEN = re.compile(r"^open\s+(?!scoped\b)(.*?)\s*(?:\bin\b.*)?$")
_IMPORT = re.compile(r"^(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)")
_IDENT = re.compile(r"[^\W\d][\w.'!?₀-₉]*")


def strip_comments(text):
    """-> (code, blocks). code: the text with every comment replaced by spaces, line breaks kept, so that a
    position in it is a position in the file. blocks: the (start, end) of every block comment, docstrings and
    module docs among them. A `--` or `/-` inside a string literal is read as a comment."""
    out, blocks, pos, n = [], [], 0, len(text)
    while True:
        m = _T0.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        if m.group() == "--":
            e = text.find("\n", m.start())
            e = n if e < 0 else e
            out.append(" " * (e - m.start()))
            pos = e
            continue
        depth, p = 1, m.end()
        while depth:
            k = _TN.search(text, p)
            if not k:
                raise ValueError("a block comment is not closed")
            depth += 1 if k.group() == "/-" else -1
            p = k.end()
        blocks.append((m.start(), p))
        out.append(re.sub(r"[^\n]", " ", text[m.start():p]))
        pos = p
    return "".join(out), blocks


def _signature(lines, i):
    """The lines of the declaration that starts at code line i, up to the first `:=`, `where` or `|` outside
    brackets: what it states, without its proof or body. -> (lines, the index of the line it ends on)."""
    depth, out = 0, []
    for j in range(i, min(i + 60, len(lines))):
        ln = lines[j]
        if j > i and (not ln.strip() or not ln.startswith((" ", "\t"))):
            return out, j - 1
        k, cut = 0, None
        while k < len(ln):
            ch = ln[k]
            if ch in "([{⟨⦃":
                depth += 1
            elif ch in ")]}⟩⦄":
                depth -= 1
            elif depth <= 0:
                if ln.startswith(":=", k) or (ch == "|" and not ln[:k].strip()):
                    cut = k
                    break
                if ln.startswith("where", k) and (k == 0 or ln[k - 1] in " \t") and not ln[k + 5:].strip():
                    cut = k
                    break
            k += 1
        if cut is not None:
            if ln[:cut].strip():
                out.append(ln[:cut].rstrip())
            return out, j
        out.append(ln.rstrip())
    return out, min(i + 59, len(lines) - 1)


class Decl:
    """One declaration, as the text gives it."""

    def __init__(self, name, kind, file, line, written):
        self.name, self.kind, self.file, self.line, self.written = name, kind, file, line, written
        self.doc = None          # its docstring, Markdown
        self.sig = []            # the lines of its signature
        self.end = line          # the last line of its text: the last indented line after its first
        self.scope = ()          # the namespaces around it, outermost first
        self.opens = ()          # the namespaces opened where it stands, as written
        self.opened = ()         # (namespace, name) for each `open N (name …)` where it stands
        self.variables = ""      # the `variable` lines in force where it stands
        self.last = name.rsplit(".", 1)[-1]

    def __repr__(self):
        return f"<{self.kind} {self.name} {self.file}:{self.line}>"


_KEYW = r"[A-Z][A-Za-z'+]*\d\d[a-z]?"
_CITE = re.compile(r"\[(" + _KEYW + r")(?![\w'+])([^\[\]\n]*)")
_KEY = re.compile(r"(?<![\w'+.])(" + _KEYW + r")(?![\w'+.])")
_LICENCE = re.compile(r"\s*/-\n?Copyright.*?-/\n", re.S)


class File:
    """One Lean file of the folder. path: `proof/QL/Papers/P04`, relative to the folder and without `.lean`;
    module: `QL.Papers.P04`, as an `import` line names it, or None for a file no library holds."""

    def __init__(self, path, module, library, text):
        self.path, self.module, self.library = path, module, library
        self.text = text
        self.n_lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        m = _LICENCE.match(text)
        self.licence = text[:m.end()].count("\n") if m else 0        # the lines of the licence header
        self.own_lines = self.n_lines - self.licence
        code, blocks = strip_comments(text)
        self.code = code.split("\n")
        self.code_lines = sum(1 for ln in self.code if ln.strip())
        self.raw = text.split("\n")
        self.is_module = any(ln.strip() == "module" for ln in self.code[:12])
        self.import_lines = [m.group(1) for ln in self.code for m in [_IMPORT.match(ln)] if m]
        self.imports, self.outside = [], []          # filled by Proof, which knows the modules
        # the module doc at the head of the file: its title, its text
        self.title, self.head = None, ""
        offs, pos = [], 0
        for ln in self.raw:
            offs.append(pos)
            pos += len(ln) + 1
        docs = {}                # the line a docstring ends on -> its text
        first = True
        for a, b in blocks:
            blk = text[a:b]
            if blk.startswith("/-!"):
                if first:
                    first = False
                    body = blk[3:-2].strip("\n")
                    m = re.match(r"\s*# (.+?)(?:\n\s*\n|\Z)", body, re.S)
                    if m:
                        self.title = " ".join(m.group(1).split())
                        self.head = body[m.end():].strip("\n")
                    else:
                        self.head = body.strip()
            elif blk.startswith("/--"):
                docs[_bisect(offs, b - 1)] = blk[3:-2].strip()
        # the declarations, with the namespaces around them and what is opened there
        self.decls = []
        stack = [("file", None, [], [], [])]         # (kind, namespace, opens, opened names, variable lines)
        pending = None           # the docstring waiting for its declaration
        for i, ln in enumerate(self.code):
            if i in docs:
                pending = docs[i]
            if not ln or ln[0] in " \t":
                continue
            m = _SCOPE.match(ln)
            if m:
                stack.append((m.group(1), m.group(2) if m.group(1) == "namespace" else None, [], [], []))
                continue
            m = _END.match(ln)
            if m:
                # `end B` after `namespace A.B` leaves A open; `end A.B` closes `namespace A` and `namespace B`
                rest = m.group(1).split(".") if m.group(1) else []
                while len(stack) > 1:
                    kind, ns = stack[-1][0], stack[-1][1]
                    stack.pop()
                    if kind != "namespace" or not rest:
                        break
                    parts = ns.split(".")
                    if len(parts) > len(rest) and parts[-len(rest):] == rest:
                        stack.append(("namespace", ".".join(parts[:-len(rest)]), [], [], []))
                        break
                    if len(parts) >= len(rest) or rest[-len(parts):] != parts:
                        break
                    rest = rest[:-len(parts)]
                continue
            m = _OPEN.match(ln)
            if m and not ln.rstrip().endswith(" in"):
                rest = m.group(1)
                for ns, only in re.findall(r"([^\s()]+)\s*(?:\(([^)]*)\))?", rest):
                    if ns in ("hiding", "renaming"):
                        break
                    if only:
                        stack[-1][3].extend((ns, x) for x in only.split())
                    else:
                        stack[-1][2].append(ns)
                continue
            if ln.startswith("variable "):
                j = i + 1
                while j < len(self.code) and self.code[j][:1] in (" ", "\t") and self.code[j].strip():
                    j += 1
                stack[-1][4].append(" ".join(self.code[i:j]))
            m = _DECL.match(ln)
            if not m and _LEAD.fullmatch(ln.rstrip()) and self.code[i + 1:i + 2] and self.code[i + 1][:1] in (" ", "\t"):
                m = _DECL.match(ln.rstrip() + " " + self.code[i + 1].strip())
            if not m:
                if not ln.startswith(("@[", "set_option ", "variable ", "include ", "omit ", "attribute ",
                                      "seal ", "unseal ", "universe ", "local ", "scoped ")):
                    pending = None
                continue
            kind, written = " ".join(m.group(1).split()), m.group(2)
            kind = "class" if kind == "class inductive" else kind
            written = written.rstrip(".")        # `name.{u}`: the name stops before the universe parameters
            if not written:
                pending = None
                continue             # an instance without a name
            scope = tuple(n for k, n, _, _, _ in stack if k == "namespace" and n)
            if written.startswith("_root_."):
                name = written[7:]
            else:
                name = ".".join(list(scope) + [written])
            d = Decl(name, kind, path, i + 1, written)
            d.doc, pending = pending, None
            d.sig, _ = _signature(self.code, i)
            d.scope = scope
            d.opens = tuple(o for _, _, os_, _, _ in stack for o in os_)
            d.opened = tuple(o for _, _, _, od, _ in stack for o in od)
            d.variables = " ".join(v for _, _, _, _, vs in stack for v in vs)
            j = i + 1                # its text runs while the lines are indented or blank
            while j < len(self.code) and (not self.code[j].strip() or self.code[j][0] in " \t"):
                j += 1
            while j > i + 1 and not self.code[j - 1].strip():
                j -= 1
            d.end = j
            self.decls.append(d)

    def comments(self):
        """The file's lines with everything but its comments blanked: line comments, block comments, docstrings
        and module docs, the licence header among them."""
        out = []
        for raw, code_ in zip(self.raw, self.code):
            if raw == code_:
                out.append("")
            elif not code_.strip():
                out.append(raw)
            else:
                out.append("".join(r if c_ == " " else " " for r, c_ in zip(raw, code_)))
        return out

    def citations(self):
        """The keys of cited works that the file's comments write in square brackets, each with how often: a
        key is a word of letters that opens with a capital and ends with two digits and at most one small letter
        (`Reg09`, `BLPRS13`, `GN08a`), read where it opens a bracket (`[Reg09, Theorem 3.1]`) or follows another
        key inside one (`[GMSS99; AR05, Appendix A]`). A key written without brackets is not read, nor is a work
        cited by a name (`FIPS 204`); a bracket in code is not a citation (`simp [Reg09.point]`)."""
        out = collections.Counter()
        for ln in self.comments():
            for g in _CITE.finditer(ln):
                out[g.group(1)] += 1
                for more in _KEY.finditer(g.group(2)):
                    out[more.group(1)] += 1
        return out

    def mentions(self):
        """Every word of the shape of a key in the file's comments, with how often, in brackets or not: `Reg09`
        of `Reg09 Lemma 3.20` and of `[Reg09]`, not of `Reg09.point`, a name."""
        out = collections.Counter()
        for ln in self.comments():
            out.update(g.group(1) for g in _KEY.finditer(ln))
        return out

    def body(self, d):
        """The lines of a declaration, comments and blank lines left out."""
        return [ln.rstrip() for ln in self.code[d.line - 1:d.end] if ln.strip()]

    def headings(self):
        """(line, level, title) of every heading of a module comment: the one that opens it, `/-! ## … -/`,
        and any line `## …` further down the same comment. The line is counted from 1, the level is the number
        of `#`, and the title is the rest of that line with the lines that continue it: those up to a blank
        line, another heading or the end of the comment."""
        out, inside, raw, i = [], False, self.raw, 0
        while i < len(raw):
            ln = raw[i]
            opens = ln.startswith("/-!")
            m = re.match(r"(?:/-! )?(#+) (.*)$", ln) if opens or inside else None
            inside = (opens or inside) and "-/" not in ln
            if m:
                text, first = m.group(2), i
                while inside and raw[i + 1].strip() and not raw[i + 1].lstrip().startswith("#"):
                    i += 1
                    text += " " + raw[i]
                    inside = "-/" not in raw[i]
                out.append((first + 1, len(m.group(1)), " ".join(re.sub(r"\s*-/\s*$", "", text).split())))
            i += 1
        return out

    def under(self, d):
        """The headings a declaration stands under, outermost first: for each level, the last heading above it
        that no heading of a lower level follows."""
        out = {}
        for line, level, title in self.headings():
            if line > d.line:
                break
            out = {k: v for k, v in out.items() if k < level}
            out[level] = title
        return [out[k] for k in sorted(out)]

    def paragraphs(self):
        """The paragraphs of the head before its first section (`## …`)."""
        return paragraphs(re.split(r"^## ", self.head, flags=re.M)[0])

    def said(self, label):
        """The text of the head from `**label.**` to the next paragraph that opens with a label in bold, without
        the label; or None."""
        m = re.search(r"^\*\*" + re.escape(label) + r"\.\*\*\s*(.*?)(?=^\*\*[^*\n]+\.\*\*|\Z)", self.head,
                      re.M | re.S)
        return m.group(1).strip() if m else None


def _bisect(offs, p):
    lo, hi = 0, len(offs) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if offs[mid] <= p:
            lo = mid
        else:
            hi = mid - 1
    return lo


# ------------------------------------------------------------------------------------------------ Markdown
def split_row(line):
    """The cells of a Markdown table row; a `|` inside a code span does not end a cell, nor does an escaped one
    (`\\|`), which is read as `|`."""
    cells, cur, code_ = [], [], False
    for ch in line.strip().replace("\\|", "\x00"):
        if ch == "`":
            code_ = not code_
        if ch == "\x00":
            cur.append("|")
        elif ch == "|" and not code_:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    cells.append("".join(cur).strip())
    if cells[0] or cells[-1]:
        raise ValueError(f"not a table row: {line[:80]!r}")
    return cells[1:-1]


def table_after(text, heading, cols, what):
    """The rows of the first table after `heading` in `text`, each a list of `cols` cells, the header checked."""
    at = text.find(heading)
    if at < 0:
        raise ValueError(f"{what}: no {heading!r}")
    lines = text[at:].split("\n")
    i = next((j for j, ln in enumerate(lines) if ln.startswith("|")), None)
    if i is None:
        raise ValueError(f"{what}: no table after {heading!r}")
    head = split_row(lines[i])
    if head != list(cols):
        raise ValueError(f"{what}: the table after {heading!r} has the columns {head}, the diagrams expect {list(cols)}")
    rows = []
    for ln in lines[i + 2:]:
        if not ln.startswith("|"):
            break
        r = split_row(ln)
        if len(r) != len(cols):
            raise ValueError(f"{what}: a row of {len(r)} cells in a table of {len(cols)}: {ln[:80]!r}")
        rows.append(r)
    return rows


def section(md, title, what):
    """The text of a Markdown document's section `## title`, without its heading."""
    m = re.search(r"^## " + re.escape(title) + r"\s*\n(.*?)(?=^## |\Z)", md, re.M | re.S)
    if not m:
        raise ValueError(f"{what} has no section {title!r}")
    return m.group(1).strip()


def braces(path):
    """The paths a document writes as one with alternatives in braces: `a/{b, c}/d` is `a/b/d` and `a/c/d`."""
    m = re.search(r"\{([^{}]*)\}", path)
    if not m:
        return [path]
    return [x for alt in m.group(1).split(",") for x in braces(path[:m.start()] + alt.strip() + path[m.end():])]


def codes(cell):
    """The code spans of a Markdown cell, in order."""
    return re.findall(r"`([^`]+)`", cell)


def md_link(cell):
    """-> (text, target) of a cell that is one Markdown link."""
    m = re.fullmatch(r"\[(.+)\]\(([^)]+)\)", cell.strip())
    if not m:
        raise ValueError(f"not a link: {cell[:80]!r}")
    return m.group(1), m.group(2)


def rich(md):
    """Markdown of the documents, a file's head or a docstring (one paragraph) to rich text: code and bold are
    kept, a link keeps its text, emphasis is dropped, line breaks become spaces."""
    s = " ".join(md.split())
    s = re.sub(r"\[([^\]]+)\]\((?:[^)]+)\)", r"\1", s)
    s = re.sub(r"<(https?://[^>]+)>", r"\1", s)
    s = re.sub(r"(?<![*\w`])\*(?!\*)([^*`]+?)\*(?![*\w])", r"\1", s)
    return s


def plain(md):
    """rich(md) with the marks of code and bold taken out: the words alone, to compare two documents by."""
    return re.sub(r"[`*]", "", rich(md))


def paragraphs(md):
    """Paragraphs of a Markdown body; a bulleted or numbered item is a paragraph of its own, a table, a code
    block or a displayed formula (indented four spaces) is left out."""
    out = []
    md = re.sub(r"^```.*?^```\s*$", "", md, flags=re.M | re.S)
    for block in re.split(r"\n\s*\n", md.strip("\n")):
        if block.lstrip().startswith("|") or block.startswith("    "):
            continue
        for item in re.split(r"\n(?=\s*(?:\d+\.|[-*])\s)", block):
            item = re.sub(r"^\s*(?:\d+\.|[-*])\s+", "", item.strip())
            if item:
                out.append(item)
    return out


def abridge(s, limit):
    """Cut rich text at a sentence end under `limit` characters, never inside a code run."""
    if len(s) <= limit:
        return s
    cut = max(s.rfind(". ", 0, limit), s.rfind("; ", 0, limit))
    cut = cut + 1 if cut > limit // 3 else s.rfind(" ", 0, limit)
    head = s[:cut]
    if head.count("`") % 2:
        head = head[:head.rfind("`")].rstrip()
    if head.count("**") % 2:
        head = head[:head.rfind("**")].rstrip()
    return head.rstrip(" ,;:") + " …"


def code(s, limit=34):
    """A code run that the wrapper can break: a path or dotted name longer than `limit` is split at its separators
    into runs of about `limit` characters, so a long Lean name or file path folds instead of overflowing its card."""
    if len(s) <= limit:
        return f"`{s}`"
    parts = re.split(r"(?<=[/._])", s)
    runs, cur = [], ""
    for p in parts:
        if cur and len(cur) + len(p) > limit:
            runs.append(cur)
            cur = p
        else:
            cur += p
    if cur:
        runs.append(cur)
    return " ".join(f"`{r}`" for r in runs)


def names(xs, limit=10):
    """Names as code runs, each whole so that it can be a link, the first `limit` of them; the rest become a
    count."""
    xs = list(xs)
    head = ", ".join(f"`{x}`" for x in xs[:limit])
    return head + (f" … and {len(xs) - limit} more" if len(xs) > limit else "")


def number(cell, what):
    """A count as a document writes it (`1,000`, `132 statements`): its first number."""
    m = re.search(r"\d[\d,]*", cell)
    if not m:
        raise ValueError(f"{what}: no number in {cell!r}")
    return int(m.group().replace(",", ""))


# ------------------------------------------------------------------------------------------------ the folder
_NAME = r"[^\W\d][\w'₀-₉]*"
_QUANT = re.compile(r"[∀∃λ∑∏⋃⋂Σ]!?|\bfun\b|\blet\b")
_SETOF = re.compile(r"\{\s*(" + _NAME + r")\s*(:[^|{}]*)?\|")
_FIELD = re.compile(r"(?:[{,(]|\bwith)\s*(" + _NAME + r")\s*:=")
_AFTER_DOT = re.compile(r"(?<![\w'₀-₉!?.])\.(" + _NAME + r")")
_CLOSE = {"(": ")", "{": "}", "⦃": "⦄", "[": "]", "⟨": "⟩"}


def _binders(text, start, bare):
    """The variables of the chain of binders that begins at `start`: bracketed groups `(a b : T)`, `{a b}`,
    `[inst : C]`, patterns `⟨a, b⟩` and, where `bare`, names that stand alone (`∀ x y,`). -> (typed, untyped).
    The chain ends at the first thing that is none of these, so a type ascription further on, `(f x : ℝ)`, is
    not taken for a binder."""
    typed, untyped, i = set(), set(), start
    while True:
        while i < len(text) and text[i].isspace():
            i += 1
        if i >= len(text):
            break
        ch = text[i]
        if ch in _CLOSE:
            depth, j = 0, i
            while j < len(text):
                if text[j] in _CLOSE:
                    depth += 1
                elif text[j] in _CLOSE.values():
                    depth -= 1
                    if not depth:
                        break
                j += 1
            inner = text[i + 1:j]
            m = re.match(r"\s*((?:" + _NAME + r"\s+)*" + _NAME + r")\s*:(?!=)", inner)
            if m:
                typed |= set(m.group(1).split())
            elif ch == "⟨" or (ch in "({⦃" and re.fullmatch(r"\s*(?:" + _NAME + r"\s*)+", inner)):
                untyped |= set(re.findall(_NAME, inner))
            elif ch != "[":
                break
            i = j + 1
        else:
            m = re.compile(_NAME).match(text, i) if bare else None
            if not m:
                break
            untyped.add(m.group())
            i = m.end()
            m = re.compile(r"\s*:(?!=)").match(text, i)
            if m:                                   # `∃ x : T,`: the name has a type after all
                untyped.discard(text[:i].split()[-1])
                typed.add(text[:i].split()[-1])
                break
    return typed, untyped


@functools.lru_cache(maxsize=None)
def _locals(variables, text):
    """-> (typed, untyped): the variables that the `variable` lines in force and the text of a declaration, from
    after its name, bind: in its signature, after a quantifier, `fun` or `let`, and in `{x | …}`."""
    typed, untyped = _binders(variables, 0, False)
    for start, bare in [(0, False)] + [(m.end(), True) for m in _QUANT.finditer(text)]:
        t, u = _binders(text, start, bare)
        typed |= t
        untyped |= u
    for m in _SETOF.finditer(text):
        (typed if m.group(2) else untyped).add(m.group(1))
    return frozenset(typed), frozenset(untyped - typed)


class Proof:
    def __init__(self):
        if not (CHECKOUT / FOLDER / "lakefile.toml").is_file():
            raise ValueError(f"no {FOLDER}/ at {CHECKOUT}; set FORMAL_MATH to a checkout of {REPO}")
        self.commit = git_at(CHECKOUT, LATTICES_COMMIT, "the formalization")
        self.full = git_rev(CHECKOUT, LATTICES_COMMIT, "the formalization")
        self.dir = CHECKOUT / FOLDER
        self.blob = f"{REPO_URL}/blob/{self.full}/{FOLDER}"
        self.tree = f"{REPO_URL}/tree/{self.full}/{FOLDER}"
        self._depth, self._visible = {}, {}
        self._index = {}
        self._read_lakefile()
        self._read_files()
        self._read_readme()
        self._read_compared()
        lib.PINNED[:] = [f"{REPO_URL}/blob/{self.full}/", f"{REPO_URL}/tree/{self.full}/"]
        lib.EXTERNAL.clear()
        lib.EXTERNAL.update({p.replace("/", "."): self.file_url(p) for p in self.files})
        folders = {"/".join(q.split("/")[:n]) for q in self.files for n in range(1, q.count("/") + 1)}
        lib.EXTERNAL.update({q.replace("/", "."): f"{self.tree}/{q}" for q in sorted(folders - set(self.files))})

    # -- links out, at the pin
    def file_url(self, path, line=None):
        return f"{self.blob}/{path}.lean" + (f"#L{line}" if line else "")

    def doc_url(self, name):
        return f"{self.blob}/{name}"

    def decl_url(self, d):
        return self.file_url(d.file, d.line)

    def doc(self, name):
        return (self.dir / name).read_text(encoding="utf-8")

    # -- lakefile.toml
    def _read_lakefile(self):
        """The libraries, in the file's order, each with the comment lines above its table: what the file says of
        it. A library's files are those its globs name under its source directory."""
        text = self.doc("lakefile.toml")
        cfg = tomllib.loads(text)
        said = re.findall(r"((?:^#[^\n]*\n)+)\[\[lean_lib\]\]\nname = \"(\w+)\"", text, re.M)
        said = {name: " ".join(ln.lstrip("# ").strip() for ln in c.strip().split("\n")) for c, name in said}
        self.libs = []
        for t in cfg["lean_lib"]:
            globs = t.get("globs")
            if not globs or len(globs) != 1 or not re.fullmatch(re.escape(t["name"]) + r"\.[*+]", globs[0]):
                raise ValueError(f"lakefile.toml: the library {t['name']} has the globs {globs}, not one `Name.*` "
                                 "or `Name.+`")
            if t["name"] not in said:
                raise ValueError(f"lakefile.toml: no comment above the library {t['name']}")
            note = said[t["name"]]
            trust = note.split(":", 1)[0] if note.startswith(("Trusted:", "Untrusted:")) else None
            self.libs.append({"name": t["name"], "src": t.get("srcDir", "."), "root": globs[0].endswith("*"),
                              "said": note, "trust": trust, "precompiled": bool(t.get("precompileModules"))})
        if cfg["defaultTargets"] != [x["name"] for x in self.libs]:
            raise ValueError("lakefile.toml: defaultTargets is not the list of its libraries, in order")
        req = cfg["require"]
        if len(req) != 1 or req[0]["name"] != "mathlib" or not re.fullmatch(r"[0-9a-f]{40}", req[0]["rev"]):
            raise ValueError("lakefile.toml: not one requirement, Mathlib at a full commit")
        self.mathlib = req[0]["rev"]
        m = re.fullmatch(r"leanprover/lean4:(v[\w.-]+)", self.doc("lean-toolchain").strip())
        if not m:
            raise ValueError("lean-toolchain: cannot parse it")
        self.lean = m.group(1)

    # -- the Lean files
    def _read_files(self):
        lean = sorted(f.relative_to(self.dir).with_suffix("").as_posix() for f in self.dir.rglob("*.lean")
                      if ".lake" not in f.relative_to(self.dir).parts)
        self.files, self.by_module = {}, {}
        for p in lean:
            module = library = None
            for x in self.libs:
                rel = p if x["src"] == "." else (p[len(x["src"]) + 1:] if p.startswith(x["src"] + "/") else None)
                if rel is None:
                    continue
                if rel.startswith(x["name"] + "/") or (rel == x["name"] and x["root"]):
                    module, library = rel.replace("/", "."), x["name"]
            f = File(p, module, library, (self.dir / (p + ".lean")).read_text(encoding="utf-8"))
            self.files[p] = f
            if module:
                if module in self.by_module:
                    raise ValueError(f"two files are the module {module}")
                self.by_module[module] = p
        self.unowned = sorted(p for p, f in self.files.items() if f.library is None)
        self.importers = collections.defaultdict(list)       # path -> the files that import it
        for p, f in self.files.items():
            for m in f.import_lines:
                if m in self.by_module:
                    f.imports.append(self.by_module[m])
                    self.importers[self.by_module[m]].append(p)
                else:
                    f.outside.append(m)
        self.by_name = collections.defaultdict(list)
        self.by_last = collections.defaultdict(list)
        for f in self.files.values():
            for d in f.decls:
                self.by_name[d.name].append(d)
                self.by_last[d.last].append(d)

    def in_lib(self, name):
        """The files of a library, in path order."""
        return [p for p, f in self.files.items() if f.library == name]

    def code_lines(self, paths):
        return sum(self.files[p].code_lines for p in paths)

    def lines(self, paths):
        return sum(self.files[p].n_lines for p in paths)

    def count_code(self, pattern, paths=None):
        """How many lines of code, comments left out, match `pattern` in the given files, or in all."""
        rx = re.compile(pattern)
        return sum(1 for p in (paths if paths is not None else self.files) for ln in self.files[p].code
                   if rx.search(ln))

    # -- README.md
    def _read_readme(self):
        text = self.doc("README.md")
        self.readme = text
        self.papers = []
        for n, title, start, main, further in table_after(
                text, "## The papers", ("Paper", "Title", "Start at", "Main statements", "Further statements"),
                "README.md"):
            t, pdf = md_link(title)
            s, target = md_link(start)
            path = target.removesuffix(".lean")
            if not n.isdigit() or codes(s) != [path.rsplit("/", 1)[-1] + ".lean"] or path not in self.files:
                raise ValueError(f"README.md: cannot read the row of paper {n}: {start!r}")
            if not (self.dir / pdf).is_file():
                raise ValueError(f"README.md: paper {n} is {pdf}, which the folder does not have")
            f = self.files[path]
            if f.title is None or plain(f.title) != f"Paper {n}: {plain(t)}":
                raise ValueError(f"README.md titles paper {n} {t!r}, the head of {path} {f.title!r}")
            self.papers.append({"n": int(n), "title": t, "pdf": pdf, "start": path, "main": int(main),
                                "further": int(further)})
        if [x["n"] for x in self.papers] != list(range(1, len(self.papers) + 1)):
            raise ValueError("README.md: the papers are not numbered from 1")
        self.formalized = [{"what": a, "where": b, "by": c} for a, b, c in table_after(
            text, "## What is formalized", ("What", "Stated in", "Checked by"), "README.md")]
        self.layout = table_after(text, "## How the files are laid out", ("Path", "What it holds"), "README.md")

    def readme_section(self, title):
        return section(self.readme, title, f"{FOLDER}/README.md")

    def index(self, paper):
        """docs/INDEX.md for one paper: a list of items in the document's order, each a dict. `item` is a printed
        number, `Theorem 1.2`; `note` is what the document says where it gives no declaration, `not stated`, or
        None; `files` is {file: [names]}, a file written as the document writes it (`PaperDefs/P04`, `S/…` for
        proof/QLStatement, `Q/…` for proof/QL) and the names those it lists for the file, without the `…` that
        stands for further declarations; `found` is {(file, name): (declaration, field)}: the declaration of the
        file the name means, with `QL.` and `P0n.` supplied where the document leaves them out, and for a name
        that is a field of a structure or class of the file, that declaration and the field. A file the folder
        does not have, or a name its file does not declare, raises: the document says every one is there."""
        if paper in self._index:
            return self._index[paper]
        what = f"{FOLDER}/docs/INDEX.md, Paper {paper}"
        out = []
        for ln in section(self.doc("docs/INDEX.md"), f"Paper {paper}", what).split("\n"):
            m = re.match(r"- \*\*(.+?)\.\*\* (.*)$", ln)
            if not m:
                if ln.strip():
                    raise ValueError(f"{what}: a line that is no item: {ln[:80]!r}")
                continue
            e = {"item": m.group(1), "note": None, "files": {}, "found": {}}
            for part in m.group(2).split("; "):
                if part.startswith("not stated"):
                    e["note"] = part.strip()
                    continue
                path, _, names = part.partition(": ")
                path = path.strip()
                real = self.index_path(path)
                if real not in self.files:
                    raise ValueError(f"{what}, {e['item']}: no file {real}.lean")
                f = self.files[real]
                own = {d.name: d for d in f.decls}
                e["files"][path] = [n for n in (x.strip() for x in names.split(", ")) if n and n != "…"]
                for n in e["files"][path]:
                    d = next((own[c] for c in (n, "QL." + n, f"QL.P0{paper}." + n) if c in own), None)
                    field = None
                    if d is None and "." in n:
                        pre, field = n.rsplit(".", 1)
                        d = next((own[c] for c in (pre, "QL." + pre, f"QL.P0{paper}." + pre)
                                  if c in own and own[c].kind in ("structure", "class") and re.search(
                                      r"(?m)^\s*\(?\s*(?:[^\W\d][\w'₀-₉]*\s+)*" + re.escape(field)
                                      + r"(?:\s+[^\W\d][\w'₀-₉]*)*\s*(?::|\(|\{|\[|$)", self.text_of(own[c]))), None)
                    if d is None:
                        raise ValueError(f"{what}, {e['item']}: {real}.lean declares no {n}")
                    e["found"][(path, n)] = (d, field)
            if not e["files"] and not e["note"]:
                raise ValueError(f"{what}, {e['item']}: neither a file nor `not stated`")
            out.append(e)
        self._index[paper] = out
        return out

    def departures(self):
        """docs/departures.md: a list of (section title, bullets, paragraphs) in the document's order. A bullet
        is a line that opens with `- `, without the mark; a paragraph is any other text of the section. A section
        with both raises: the document has bullets or prose under a heading, not the two."""
        md = self.doc("docs/departures.md")
        out = []
        for title in re.findall(r"^## (.+)$", md, re.M):
            body = section(md, title.strip(), f"{FOLDER}/docs/departures.md")
            bullets = [ln[2:].strip() for ln in body.split("\n") if ln.startswith("- ")]
            rest = paragraphs("\n".join(ln for ln in body.split("\n") if not ln.startswith("- ")))
            if bullets and rest:
                raise ValueError(f"{FOLDER}/docs/departures.md, {title}: bullets and prose under one heading")
            out.append((title.strip(), bullets, rest))
        return out

    def programs_readme(self):
        """proof/QLStatement/README.md, the document of the statements on explicit programs, strictly: a dict with
        `sections` (the titles of level 2, in order), `intro` (the paragraphs before the first), `tiers` (the
        numbered items of "Three tiers", each (title in bold, text)), `forms` (the rows of the table of "The forms
        of the clause": (form, file, what it says)), `counted` (the paragraphs of "Lines" before its table),
        `lines` (the rows of that table, each a dict of its five cells), `main` (folder -> the files of the main
        theorems, as "The files of the main theorems" lists them, a remark in parentheses taken out), `keys`
        (the text of "Keys of cited works"), `differences` (its keys that differ from the papers', each (the
        folder's key, the papers' key, the paper or None)) and `proofs_only` (its works cited in proofs only, each
        (key, the work in words)). A changed header, a row of the wrong length, an item of "Three
        tiers" without a title in bold or a line of the list of files that is not a folder in code, a colon and names raises."""
        name = "proof/QLStatement/README.md"
        what = f"{FOLDER}/{name}"
        md = self.doc(name)
        out = {"name": name, "sections": [t.strip() for t in re.findall(r"^## (.+)$", md, re.M)]}
        m = re.match(r"# (.+)\n", md)
        if not m:
            raise ValueError(f"{what}: no title")
        out["title"] = m.group(1).strip()
        out["intro"] = paragraphs(re.split(r"^## ", md[m.end():], flags=re.M)[0])
        tiers = section(md, "Three tiers", what)
        items = re.findall(r"^(\d+)\. (.*?)(?=^\d+\. |\n\s*\n|\Z)", tiers, re.M | re.S)
        out["tiers"] = []
        for i, (n, body) in enumerate(items, 1):
            t = re.match(r"\*\*(.+?)\.\*\*\s*(.*)", body, re.S)
            if int(n) != i or not t:
                raise ValueError(f"{what}, Three tiers: item {n} is not `{i}. **Title.** text`")
            out["tiers"].append((t.group(1), " ".join(t.group(2).split())))
        forms_at = f"## {next((t for t in out['sections'] if t.startswith('The forms of the clause')), '?')}"
        out["forms"] = [tuple(r) for r in table_after(md, forms_at, ("Form", "File", "What it says"), what)]
        lines = section(md, "Lines", what)
        out["counted"] = paragraphs(lines)
        cols = ("Folder", "Main line", "Lemmas and side claims", "Texts", "Named programs")
        out["lines"] = [dict(zip(("folder", "main", "lemmas", "texts", "named"), r))
                        for r in table_after(md, "## Lines", cols, what)]
        out["main"] = {}
        body = section(md, "The files of the main theorems", what)
        for item in re.split(r"\n(?=- )", body):
            t = re.fullmatch(r"- `(\w+)`: (.+)", item.strip(), re.S)
            if not t or t.group(1) in out["main"]:
                raise ValueError(f"{what}, The files of the main theorems: cannot read {item[:80]!r}")
            names = [x.strip() for x in re.sub(r"\([^()]*\)", "", " ".join(t.group(2).split())).split(",")]
            if not all(re.fullmatch(r"[\w/]+", x) for x in names):
                raise ValueError(f"{what}, The files of the main theorems, {t.group(1)}: cannot read {names}")
            out["main"][t.group(1)] = names
        out["keys"] = " ".join(section(md, "Keys of cited works", what).split())
        m = re.fullmatch(r"Keys are those of the papers' bibliographies, with these differences: (.+?)\. Cited in "
                         r"proofs only: (.+)\.", out["keys"])
        if not m:
            raise ValueError(f"{what}, Keys of cited works: not the two sentences the reader expects")
        out["differences"] = []          # (the folder's key, the papers' key, of which paper or None)
        for item in m.group(1).split(", "):
            t = re.fullmatch(r"(\S+) = (\S+?)(?: of paper (\d))?", item)
            if not t:
                raise ValueError(f"{what}, Keys of cited works: cannot read the difference {item!r}")
            out["differences"].append((t.group(1), t.group(2), int(t.group(3)) if t.group(3) else None))
        out["proofs_only"] = re.findall(r"(\w+) \(([^()]+)\)", m.group(2))          # (key, the work in words)
        if ", ".join(f"{k} ({w})" for k, w in out["proofs_only"]) != m.group(2):
            raise ValueError(f"{what}, Keys of cited works: cannot read the works cited in proofs only")
        return out

    def documents(self):
        """The Markdown documents of the folder, by path."""
        return sorted(str(q.relative_to(self.dir)) for q in self.dir.rglob("*.md"))

    @staticmethod
    def index_path(path):
        """A file as docs/INDEX.md writes it, as a path of the folder: `S/` is proof/QLStatement/, `Q/` proof/QL/."""
        for short, long in (("S/", "proof/QLStatement/"), ("Q/", "proof/QL/")):
            if path.startswith(short):
                return long + path[len(short):]
        return path

    # -- what Comparator compares
    def _read_compared(self):
        """The comparator configurations, the Challenge file of each and the theorems of the same names that the
        Solution file reaches. A configuration's names must be the theorems of its Challenge file, in order; a
        theorem of a paper must be stated as `theorem N : _root_.P := by sorry` for a proposition P that
        PaperDefs or PaperDetails defines as a `def … : Prop`, under a heading that says which of the two; and
        each name must be declared exactly once outside Challenge, in a file the Solution file imports, directly
        or through others."""
        self.configs, self.statements = [], {}
        for cfg_path in sorted(self.dir.glob("comparator-*.json")):
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            if sorted(cfg) != ["challenge_module", "enable_nanoda", "permitted_axioms", "solution_module",
                               "theorem_names"]:
                raise ValueError(f"{cfg_path.name}: its keys are {sorted(cfg)}")
            for k in ("challenge_module", "solution_module"):
                if cfg[k] not in self.by_module:
                    raise ValueError(f"{cfg_path.name}: no file is the module {cfg[k]}")
            ch = self.files[self.by_module[cfg["challenge_module"]]]
            sol = self.files[self.by_module[cfg["solution_module"]]]
            if ch.library != "Challenge" or sol.library != "Solution" or \
                    ch.path.split("/")[-1] != sol.path.split("/")[-1]:
                raise ValueError(f"{cfg_path.name}: its modules are not a file of Challenge and the file of the "
                                 "same name of Solution")
            theorems = [d for d in ch.decls if d.kind == "theorem"]
            if [d.name for d in theorems] != cfg["theorem_names"] or len(theorems) != len(ch.decls):
                raise ValueError(f"{cfg_path.name} does not name the theorems of {ch.path}.lean, in its order, or "
                                 "the file declares something that is not a theorem")
            if sol.decls:
                raise ValueError(f"{sol.path}.lean declares {sol.decls[:3]}; it should only import")
            reach = self.visible(sol.path)
            headings = self._headings(ch)
            entry = {"file": cfg_path.name, "challenge": ch.path, "solution": sol.path,
                     "axioms": cfg["permitted_axioms"], "nanoda": cfg["enable_nanoda"], "names": [],
                     "solution_imports": list(sol.imports)}
            for d in theorems:
                body = " ".join(" ".join(ch.body(d)).split())
                if not body.endswith(":= by sorry"):
                    raise ValueError(f"{ch.path}.lean:{d.line}: {d.name} does not end with `:= by sorry`")
                heading = max((h for h in headings if h[0] < d.line), default=(0, None))[1]
                st = {"name": d.name, "challenge": d, "config": cfg_path.name, "heading": heading,
                      "paper": None, "tier": "machine", "prop": None}
                m = re.fullmatch(r"theorem (\S+) : _root_\.(\S+) := by sorry", body)
                hm = re.fullmatch(r"Paper (\d), the (theorems|details) \(`(PaperDefs|PaperDetails)/`\)", heading or "")
                if hm:
                    if not m or m.group(1) != d.name:
                        raise ValueError(f"{ch.path}.lean:{d.line}: {d.name} is not stated as "
                                         "`theorem N : _root_.P := by sorry`")
                    props = [x for x in self.by_name.get(m.group(2), []) if x.kind == "def"
                             and self.files[x.file].library in ("PaperDefs", "PaperDetails")]
                    if len(props) != 1:
                        raise ValueError(f"{d.name} is stated as {m.group(2)}, which PaperDefs and PaperDetails "
                                         f"define {len(props)} times")
                    pd = props[0]
                    if not re.fullmatch(r".*: Prop", " ".join(" ".join(pd.sig).split())):
                        raise ValueError(f"{pd.file}.lean:{pd.line}: {pd.name} is not a `def … : Prop`")
                    if self.files[pd.file].library != hm.group(3):
                        raise ValueError(f"{ch.path}.lean puts {d.name} under “{heading}”, and {pd.name} is "
                                         f"defined in {pd.file}.lean")
                    st.update(paper=int(hm.group(1)), tier="main" if hm.group(3) == "PaperDefs" else "further",
                              prop=pd)
                elif m or (heading or "").startswith("Paper "):
                    raise ValueError(f"{ch.path}.lean:{d.line}: {d.name} stands under the heading {heading!r}")
                proofs = [x for x in self.by_name.get(d.name, []) if self.files[x.file].library != "Challenge"]
                if len(proofs) != 1 or proofs[0].kind != "theorem":
                    raise ValueError(f"{d.name}: {len(proofs)} declarations of that name outside Challenge, not "
                                     f"one theorem: {proofs[:3]}")
                st["proof"] = proofs[0]
                if proofs[0].file not in reach:
                    raise ValueError(f"{d.name} is proved in {proofs[0].file}.lean, which {sol.path}.lean does "
                                     "not import, directly or through other files")
                st["direct"] = proofs[0].file in sol.imports
                if d.name in self.statements:
                    raise ValueError(f"{d.name} is named by two comparator configurations")
                self.statements[d.name] = st
                entry["names"].append(d.name)
            self.configs.append(entry)

    @staticmethod
    def _headings(f):
        """(line, text) of every `/-! ## … -/` heading of a file, the line counted from 1."""
        return [(i + 1, " ".join(m.group(1).split())) for i, ln in enumerate(f.raw)
                for m in [re.match(r"/-! ##+ (.*?)(?: -/)?$", ln)] if m]

    def compared(self, paper=None, tier=None):
        """The compared statements of a paper and a tier (`main`, `further`, `machine`), in the Challenge files'
        order."""
        return [s for s in self.statements.values()
                if (paper is None or s["paper"] == paper) and (tier is None or s["tier"] == tier)]

    # -- names
    def text_of(self, d):
        """The source of a declaration, comments left out."""
        return "\n".join(self.files[d.file].code[d.line - 1:d.end])

    def resolve(self, written, b, field=True):
        """The declarations an identifier in the text of declaration b may mean, among those b's file can see
        (its own and the files it imports, directly or through others). As Lean looks a name up, in outline:
        under each namespace around b, innermost first, and under b's own name; then under each namespace opened
        where b stands, and by the names an `open N (name)` lists. A name written `v.f` that is none of these
        is taken for field notation: where the text of b, or a `variable` line in force, binds `v : T`, with or
        without brackets (`(v : T)`, `∃ v : T,`), it is `T.f`, if that is declared; where it binds no `v` and `v`
        is in lower case, it is `f` in the one namespace, among those visible, that ends in a capitalised
        component and declares it. A reading of the text, not Lean's resolution: it does not know a local
        variable from a declaration of the same name, nor the type of a `v` bound without one."""
        seen = self.visible(b.file) | {b.file}
        w = written.rstrip(".")
        prefixes = []
        for start in (b.name.rsplit(".", 1)[0] if "." in b.name else "", ".".join(b.scope)):
            parts = start.split(".") if start else []
            for n in range(len(parts), -1, -1):
                pre = ".".join(parts[:n])
                if pre not in prefixes:
                    prefixes.append(pre)

        def found(full):
            return [d for d in self.by_name.get(full, []) if d.file in seen]

        for pre in prefixes:
            ds = found(f"{pre}.{w}" if pre else w)
            if ds:
                return ds
        out = []
        for o in b.opens:
            for pre in prefixes:
                out += found(f"{pre}.{o}.{w}" if pre else f"{o}.{w}")
        for ns, name in b.opened:
            if w == name or w.startswith(name + "."):
                for pre in prefixes:
                    out += found(f"{pre}.{ns}.{w}" if pre else f"{ns}.{w}")
        if out:
            return list({id(d): d for d in out}.values())
        parts = w.split(".")
        if field and len(parts) == 2 and parts[0][:1].isalpha():
            bound = re.findall(r"(?<![\w.'])" + re.escape(parts[0]) + r"(?:\s+[^\W\d][\w'₀-₉]*)*\s*:\s*([^\W\d][\w.']*)",
                               b.variables + " " + self.text_of(b))
            if bound:
                out = []
                for t in bound:
                    for td in self.resolve(t, b, field=False):
                        out += found(f"{td.name}.{parts[1]}")
                return list({id(d): d for d in out}.values())
            ds = [d for d in self.by_last.get(parts[1], []) if d.file in seen and "." in d.name
                  and d.name.split(".")[-2][:1].isupper()]
            if parts[0][:1].islower() and len({d.name for d in ds}) == 1 \
                    and parts[0] not in _locals(b.variables, self._after(b))[1]:
                return ds
        return []

    def _after(self, b):
        """The text of b from after its name."""
        text = self.text_of(b)
        return text[text.find(b.written) + len(b.written):]

    def named_in(self, b):
        """The names of the declarations the text of b names after its own name, as resolve() reads them. Three
        kinds of identifier are not read, since the text alone does not say what they mean: one written after a
        dot that follows no name (`.empty`, `(C n).size`), which Lean resolves from a type; one that the text or
        a `variable` line in force binds as a variable (`(P : Prog Ω Ξ)`, `∀ x,`), where it stands alone; and
        the name of a field or argument before `:=` (`{ B with qubits := n }`, `(k := 2)`)."""
        text = self._after(b)
        local = set().union(*_locals(b.variables, text))
        fields = {m.start(1) for m in _FIELD.finditer(text)}
        out = set()
        for m in _IDENT.finditer(text):
            w = m.group()
            if text[m.start() - 1:m.start()] == "." or m.start() in fields or ("." not in w and w in local):
                continue
            for d in self.resolve(w, b):
                if d is not b:
                    out.add(d.name)
        return out

    def after_dot(self, b):
        """The identifiers the text of b writes after a dot that follows no name, in the text's order: `empty` of
        `.empty`, `size` of `(C n).size`. named_in() does not read them."""
        return [m.group(1) for m in _AFTER_DOT.finditer(self._after(b))]

    def names(self, a, b):
        """Whether the source text of declaration b names declaration a, as resolve() reads it."""
        return a is not b and a.name in self.named_in(b)

    # -- the import graph
    def visible(self, path):
        """The files a file imports, directly or through others."""
        if path not in self._visible:
            seen, todo = set(), list(self.files[path].imports)
            while todo:
                q = todo.pop()
                if q not in seen:
                    seen.add(q)
                    todo.extend(self.files[q].imports)
            self._visible[path] = frozenset(seen)
        return self._visible[path]

    def depth(self, path):
        """The length of the longest chain of imports from a file down to one that imports no file of the folder."""
        todo = [path]
        while todo:
            p = todo[-1]
            if p in self._depth:
                todo.pop()
                continue
            wait = [q for q in self.files[p].imports if q not in self._depth]
            if wait:
                todo.extend(wait)
            else:
                self._depth[p] = 1 + max((self._depth[q] for q in self.files[p].imports), default=-1)
                todo.pop()
        return self._depth[path]


@functools.lru_cache(maxsize=None)
def load():
    return Proof()


@functools.lru_cache(maxsize=None)
def files_sha256(p):
    """The SHA-256 of one `<sha256>  <path>` line per `.lean` file the reader holds, in path order, the path from
    the top of the checkout. The derived files record it, and the build makes it again from the bytes it reads."""
    h = hashlib.sha256()
    for path in sorted(p.files):
        one = hashlib.sha256((p.dir / (path + ".lean")).read_bytes()).hexdigest()
        h.update(f"{one}  {FOLDER}/{path}.lean\n".encode())
    return h.hexdigest()


_TACTIC_DECL = re.compile(r"\s*(?:@\[[^\]]*\]\s*)?(?:(?:local|scoped|private)\s+)*(syntax|macro|elab)\b")


@functools.lru_cache(maxsize=None)
def read_tactics():
    """lean-tactics.json, checked. Its hash is LEAN_TACTICS_SHA256. Its commit is the pin's. The hash it records of
    the files it was counted from is the hash of the `.lean` files the checkout holds now, computed here the same
    way, so the counts are of the bytes the other posters read. Its libraries, with the files of each, are the
    reader's. Each tactic word it says the folder declares stands in quotation marks in a `syntax`, `macro` or
    `elab` that opens at the file and line it gives. And the theorems it names are the theorems Comparator is
    given, in the reader's order, each at the file and line of the reader's declaration that proves it.
    tools/tactics.py writes the file and says what it holds. What the build cannot check without the plugin is the
    count itself."""
    p = load()
    raw = (pathlib.Path(__file__).parent / "lean-tactics.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != LEAN_TACTICS_SHA256:
        raise ValueError(f"src/lean-tactics.json hashes to {digest[:12]}…, not {LEAN_TACTICS_SHA256[:12]}…: read "
                         "what changed, bring F5 and F6 up to date, and update LEAN_TACTICS_SHA256")
    t = json.loads(raw)
    if t["commit"] != p.full:
        raise ValueError(f"src/lean-tactics.json was counted at {t['commit'][:10]}, the posters are drawn from "
                         f"{p.commit}: change tools/meta-tactics.json and run tools/tactics.py")
    if files_sha256(p) != t["files_sha256"] or len(p.files) != t["totals"]["files"]:
        raise ValueError(f"src/lean-tactics.json was counted from other `.lean` files than {FOLDER}/ holds now "
                         f"({t['totals']['files']} files then, {len(p.files)} now): run tools/tactics.py")
    here = collections.Counter(f.library or "(no library)" for f in p.files.values())
    there = {k: a["files"] for k, a in t["areas"].items()}
    if there != dict(here):
        raise ValueError("src/lean-tactics.json and the reader give the libraries different files: "
                         f"{sorted(set(there.items()) ^ set(here.items()))[:6]}")
    for o in t["own"]:
        f = p.files.get(o["file"][:-len(".lean")])
        head = "\n".join(f.raw[o["line"] - 1:o["line"] + 5]) if f else ""
        m = _TACTIC_DECL.match(head)
        if not m or m.group(1) != o["how"] or not re.search(r'"\s*' + re.escape(o["word"]) + r'\s*"', head):
            raise ValueError(f"src/lean-tactics.json says {o['file']}:{o['line']} declares the tactic "
                             f"`{o['word']}` with `{o['how']}`; the reader does not find it there")
    if [x["name"] for x in t["named"]] != list(p.statements):
        raise ValueError("src/lean-tactics.json names other theorems than the comparator configurations do now: "
                         "run tools/tactics.py")
    for x in t["named"]:
        d = p.statements[x["name"]]["proof"]
        if x.get("absent") or (x["file"], x["line"]) != (d.file + ".lean", d.line):
            raise ValueError(f"src/lean-tactics.json has {x['name']} at {x['file']}:{x.get('line')}, the reader "
                             f"at {d.file}.lean:{d.line}")
    return t


LEAN_REFS_SHA256 = "c24d31eed8d9ac870e07eea964f9ac72ec922fa5804cf051b09038bf5a0c4377"


@functools.lru_cache(maxsize=None)
def read_refs():
    """lean-refs.json, checked. Its hash is LEAN_REFS_SHA256. Its commit is the pin's, its toolchain and Mathlib
    those the folder pins. The hash it records of the folder's `.lean` files is the hash of the files the checkout
    holds now, so what was built is what the other posters read. Its files are the reader's files outside
    `Challenge/`, with no more declarations joined than the reader finds in each, and its libraries add up to
    them; the declarations it counts are the reader's count; its theorems are the names the comparator
    configurations give, in their order; the constants it counts in `Challenge/` are no fewer than the theorems
    the reader finds there; every declaration on its chain, in its circles and in its graph, and every
    proposition it says a theorem states, is one the reader finds, on the chain at that file and line with that
    keyword; and a verdict of Comparator it records is for a configuration of the
    folder, with its names counted and its axioms. tools/lean-refs.py writes the file and says what it holds.
    What the build cannot check is what only the compiled modules say: which constant refers to which, the
    axioms, and what Comparator printed."""
    p = load()
    raw = (pathlib.Path(__file__).parent / "lean-refs.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != LEAN_REFS_SHA256:
        raise ValueError(f"src/lean-refs.json hashes to {digest[:12]}…, not {LEAN_REFS_SHA256[:12]}…: read what "
                         "changed, bring the posters that read it up to date, and update LEAN_REFS_SHA256")
    t = json.loads(raw)
    if t["commit"] != p.full:
        raise ValueError(f"src/lean-refs.json was read from a build at {t['commit'][:10]}, the posters are drawn "
                         f"from {p.commit}: change tools/meta-lean-refs.json and run tools/lean-refs.py")
    if files_sha256(p) != t["files_sha256"] or len(p.files) != t["files"]:
        raise ValueError(f"src/lean-refs.json was read from a build of other `.lean` files than {FOLDER}/ holds "
                         f"now ({t['files']} files then, {len(p.files)} now): run tools/lean-refs.py")
    if (t["toolchain"], t["mathlib"]) != ("leanprover/lean4:" + p.lean, p.mathlib):
        raise ValueError("src/lean-refs.json was read with another toolchain or Mathlib than the folder pins: "
                         f"{t['toolchain']}, {t['mathlib'][:10]}")
    mine = {q: f for q, f in p.files.items() if f.module and f.library != "Challenge"}
    by_file, d, k = t["by_file"], t["declarations"], t["constants"]
    if set(by_file) != set(mine) or any(v[2] > len(mine[q].decls) or v[3] > v[2] or v[4] > v[3] or v[1] > v[0]
                                        for q, v in by_file.items()):
        raise ValueError("src/lean-refs.json and the reader give the folder different files, or a file more "
                         "declarations than it has")
    read = sum(len(f.decls) for f in mine.values())
    sums = [sum(v[i] for v in by_file.values()) for i in range(5)]
    libs = collections.defaultdict(lambda: [0] * 5)
    for q, v in by_file.items():
        libs[mine[q].library] = [a + b for a, b in zip(libs[mine[q].library], v)]
    if (d["read"], d["joined"] + sum(d["unjoined"].values()), d["used"] + d["unused"], sum(t["unused"].values())) != (
            read, read, d["joined"], d["unused"]) \
            or sums != [k["all"], k["used"], d["joined"], d["used"], d["stated_with"]] \
            or dict(libs) != t["by_library"] \
            or [sum(v[i] for v in k["kinds"].values()) for i in range(3)] != [k["all"], k["used"], k["stated_with"]]:
        raise ValueError(f"src/lean-refs.json counts {d['read']} declarations and the reader {read}, or its counts "
                         "do not add up")
    if [x["theorem"] for x in t["theorems"]] != list(p.statements):
        raise ValueError("src/lean-refs.json names other theorems than the comparator configurations do now: run "
                         "tools/lean-refs.py")
    for x in t["theorems"]:
        if x["stated_with"][0] > x["reaches"][0] or x["stated_with"][1] > x["reaches"][1] \
                or x["reaches"][0] > k["used"] or x["chain"] > len(t["chain"]):
            raise ValueError(f"src/lean-refs.json: the counts of {x['theorem']} do not fit the totals")
    ch = t["challenge"]
    n_ch = sum(len(f.decls) for f in p.files.values() if f.library == "Challenge")
    if ch["theorems"] > n_ch or ch["constants"] < n_ch or sum(ch["kinds"].values()) != ch["constants"] \
            or ch["same_type"] > ch["there"] or ch["there"] > ch["constants"] \
            or len(ch["differing"]) != ch["constants"] - ch["same_type"]:
        raise ValueError("src/lean-refs.json: the counts of `Challenge/` do not fit the reader's "
                         f"{n_ch} declarations there")
    where = {(x.name, x.file, x.line, x.kind) for f in mine.values() for x in f.decls}
    for e in t["chain"]:
        if (e["declaration"], e["file"], e["line"], e["kind"]) not in where:
            raise ValueError(f"src/lean-refs.json names {e['declaration']} at {e['file']}:{e['line']}, which the "
                             "reader does not find there")
    on_chain = [e["declaration"] for e in t["chain"]]
    if not on_chain or on_chain[0] not in p.statements or len(set(on_chain)) != len(on_chain) \
            or len(on_chain) != max(x["chain"] for x in t["theorems"]):
        raise ValueError("src/lean-refs.json: the chain does not start at a compared theorem, names a declaration "
                         "twice, or is not as long as the longest chain it gives a theorem")
    known = {x[0] for x in where}
    circled = [n for c in t["circles"] for n in c]
    if set(circled) - known or len(set(circled)) != len(circled) or any(
            len(c) < 2 or c != sorted(c) for c in t["circles"]):
        raise ValueError("src/lean-refs.json: a circle names a declaration the reader does not find, or names one "
                         "twice")
    for x in t["theorems"]:
        if x["is"] is not None and x["is"] not in known:
            raise ValueError(f"src/lean-refs.json: {x['theorem']} is said to state {x['is']}, which the reader does "
                             "not find")
    drawn = collections.Counter(x.name for q, f in mine.items() for x in f.decls
                                if any(q == g or q.startswith(g + "/") for g in t["graph_files"]))
    for a, bs in t["graph"].items():
        if drawn[a] != 1 or any(drawn[b] != 1 for b in bs) or a in bs or bs != sorted(set(bs)):
            raise ValueError(f"src/lean-refs.json: the graph's entry for {a} names what the reader does not find "
                             f"once in {t['graph_files']}")
    cmp = t["comparator"]
    if cmp["run"] != bool(cmp["configurations"]) or (cmp["run"] and [
            (c["configuration"], c["theorems"], c["permitted_axioms"]) for c in cmp["configurations"]] != [
            (c["file"], len(c["names"]), sorted(c["axioms"])) for c in p.configs]):
        raise ValueError("src/lean-refs.json: Comparator's verdicts are not for the folder's configurations, their "
                         "names counted and their axioms")
    return t
