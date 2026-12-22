#!/usr/bin/env python3
"""
bibcheck.py — DirectionalStats.bib quality checker.

Scans a BibTeX file for formatting inconsistencies, missing fields,
duplicate entries, and other quality issues. No external dependencies.

Usage:
    python bibcheck.py [--bib FILE] [--fix] [--summary] [--write-keymap CSV]

Options:
    --bib FILE            Path to .bib file (default: DirectionalStats.bib)
    --fix                 Apply auto-fixes in place (review with git diff)
    --summary             Print only issue counts per code, not individual entries
    --write-keymap CSV    Write old,new rows with the keys suggested by W8

Checks performed:
  E1  Duplicate citation keys
  E2  Duplicate DOI values across entries
  E3  Missing required fields for entry type
  E4  DOI field contains URL prefix (should be bare DOI)   [auto-fix]
  E5  Same field name appears twice within one entry
  E6  Non-ASCII character anywhere in the file
  E7  Key in authors.csv or keymap-v1-v2.csv that is not in the bib
  W1  Key year differs from year field by more than 2 years
  W2  Same journal abbreviation maps to different fjournal values
  W3  Same fjournal maps to different journal abbreviations
  W4  @article has 'journal' but no 'fjournal'
  W5  Page range uses single dash instead of double dash   [auto-fix]
  W6  arXiv journal entry with non-arXiv DOI format
  W7  Accent command not wrapped in braces                 [auto-fix]
  W8  Citation key not in <Surname><Year><Keyword> format  [auto-fix]
  W9  Nearly identical journal, publisher, or series names
  W10 Possible typo in a title
  W11 Name in authors.csv that its entry does not have
  I1  Key year differs from year field by 1–2 years (preprint dating)
  I3  @article has no DOI field
  I4  Field present but value is empty
  I5  Author or editor whose given names are all initials
  I6  Article without volume or pages, or chapter or paper without pages

E6 reads the raw file. E7 and W11 read the CSV files next to the bib, if any.
I2 (legacy Springer DOIs) was dropped: they are registered.
"""

from __future__ import annotations

import csv
import difflib
import re
import sys
import argparse
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


# ── Parser ─────────────────────────────────────────────────────────────────────

def parse_bib(filepath: str) -> list[dict]:
    """Return list of entry dicts: {type, key, fields, field_lines, duplicate_fields, line}."""
    with open(filepath, encoding="utf-8") as fh:
        text = fh.read()
    return _parse_text(text)


def _parse_text(text: str) -> list[dict]:
    entries: list[dict] = []
    i, n = 0, len(text)

    while i < n:
        at = text.find("@", i)
        if at == -1:
            break
        i = at + 1

        # Read entry type (letters only)
        j = i
        while j < n and text[j].isalpha():
            j += 1
        etype = text[i:j].lower()
        i = j

        # Skip whitespace to opening brace
        while i < n and text[i] in " \t\n\r":
            i += 1
        if i >= n or text[i] != "{":
            continue
        i += 1  # consume '{'

        entry_line = text.count("\n", 0, at) + 1

        # @preamble / @comment / @string — skip whole brace block
        if etype in ("preamble", "comment", "string"):
            depth = 1
            while i < n and depth > 0:
                if text[i] == "{":
                    depth += 1
                elif text[i] == "}":
                    depth -= 1
                i += 1
            continue

        # Read citation key (up to first comma)
        j = i
        while j < n and text[j] not in (",", "}", "\n"):
            j += 1
        key = text[i:j].strip()
        i = j
        if i >= n or text[i] != ",":
            continue
        i += 1  # consume ','

        # Parse fields until closing } of the entry
        fields: dict[str, str] = {}
        field_lines: dict[str, int] = {}
        duplicate_fields: list[str] = []

        while i < n:
            # Skip whitespace
            while i < n and text[i] in " \t\n\r":
                i += 1
            if i >= n:
                break
            if text[i] == "}":
                i += 1
                break

            # Read field name
            field_start = i
            j = i
            while j < n and (text[j].isalnum() or text[j] == "_"):
                j += 1
            fname = text[i:j].lower()
            i = j

            if not fname:
                i += 1  # skip unrecognised character
                continue

            fname_line = text.count("\n", 0, field_start) + 1

            # Skip whitespace + '='
            while i < n and text[i] in " \t\n\r":
                i += 1
            if i < n and text[i] == "=":
                i += 1
            while i < n and text[i] in " \t\n\r":
                i += 1

            # Read field value
            if i >= n:
                break

            if text[i] == "{":
                depth = 1
                i += 1
                start = i
                while i < n and depth > 0:
                    if text[i] == "{":
                        depth += 1
                    elif text[i] == "}":
                        depth -= 1
                    i += 1
                value = text[start : i - 1]
            elif text[i] == '"':
                i += 1
                start = i
                while i < n and text[i] != '"':
                    if text[i] == "\\" and i + 1 < n:
                        i += 1  # skip escaped character
                    i += 1
                value = text[start:i]
                if i < n:
                    i += 1  # consume closing '"'
            else:
                # Bare number or @string name
                j = i
                while j < n and text[j] not in " \t\n\r,}":
                    j += 1
                value = text[i:j].strip()
                i = j

            if fname in fields:
                duplicate_fields.append(fname)
            else:
                fields[fname] = value
                field_lines[fname] = fname_line

            # Skip trailing comma
            while i < n and text[i] in " \t\n\r":
                i += 1
            if i < n and text[i] == ",":
                i += 1

        entries.append(
            {
                "type": etype,
                "key": key,
                "fields": fields,
                "field_lines": field_lines,
                "duplicate_fields": duplicate_fields,
                "line": entry_line,
            }
        )

    return entries


# ── Checks ─────────────────────────────────────────────────────────────────────

def check_duplicate_keys(entries: list[dict]) -> list[dict]:
    """E1: Same citation key used more than once (BibTeX ignores case)."""
    issues: list[dict] = []
    seen: dict[str, int] = {}
    for e in entries:
        k = e["key"].lower()
        if k in seen:
            issues.append(_issue("E1", e, f"Duplicate key (first at line {seen[k]})"))
        else:
            seen[k] = e["line"]
    return issues


def check_duplicate_dois(entries: list[dict]) -> list[dict]:
    """E2: Same DOI value appears in more than one entry."""
    issues: list[dict] = []
    doi_map: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for e in entries:
        doi = e["fields"].get("doi", "").strip().lower()
        if doi:
            doi_map[doi].append((e["key"], e["line"]))
    for doi, refs in doi_map.items():
        if len(refs) > 1:
            others = "; ".join(f"{k} (line {ln})" for k, ln in refs[1:])
            issues.append(
                {"code": "E2", "key": refs[0][0], "line": refs[0][1],
                 "msg": f"DOI '{doi}' also in: {others}"}
            )
    return issues


_REQUIRED: dict[str, list[str]] = {
    "article":       ["title", "author", "year", "journal"],
    "book":          ["title", "year", "publisher"],
    "inproceedings": ["title", "author", "year", "booktitle"],
    "incollection":  ["title", "author", "year", "booktitle", "publisher"],
    "phdthesis":     ["title", "author", "year", "school"],
    "mastersthesis": ["title", "author", "year", "school"],
    "techreport":    ["title", "author", "year", "institution"],
    "manual":        ["title"],
    "misc":          [],
}


def check_required_fields(entries: list[dict]) -> list[dict]:
    """E3: Entry missing a required field for its type."""
    issues: list[dict] = []
    for e in entries:
        for field in _REQUIRED.get(e["type"], []):
            if not e["fields"].get(field, "").strip():
                issues.append(_issue("E3", e, f"Missing required field '{field}'"))
        if e["type"] == "book":
            if not e["fields"].get("author", "").strip() and \
               not e["fields"].get("editor", "").strip():
                issues.append(_issue("E3", e, "Book missing both 'author' and 'editor'"))
    return issues


_DOI_URL_PREFIXES = (
    "https://doi.org/",
    "http://doi.org/",
    "https://dx.doi.org/",
    "http://dx.doi.org/",
    "doi:",
    "DOI:",
)


def check_doi_prefix(entries: list[dict]) -> list[dict]:
    """E4: DOI field contains a URL prefix; should be bare DOI."""
    issues: list[dict] = []
    for e in entries:
        doi = e["fields"].get("doi", "")
        for pfx in _DOI_URL_PREFIXES:
            if doi.startswith(pfx):
                fixed = doi[len(pfx):]
                issues.append(
                    _fixable("E4", e, f"DOI has URL prefix  →  '{fixed}'",
                             "doi", doi, fixed)
                )
                break
    return issues


def check_duplicate_entry_fields(entries: list[dict]) -> list[dict]:
    """E5: Same field name appears twice within a single entry."""
    issues: list[dict] = []
    for e in entries:
        for fname in e.get("duplicate_fields", []):
            issues.append(_issue("E5", e, f"Duplicate field '{fname}'"))
    return issues


_KEY_YEAR_RE = re.compile(r"((?:19|20)\d{2})")


def check_key_year_mismatch(entries: list[dict]) -> list[dict]:
    """W1/I1: Year in citation key differs from the year field value."""
    issues: list[dict] = []
    for e in entries:
        year_field = e["fields"].get("year", "").strip()
        if not year_field.isdigit():
            continue
        m = _KEY_YEAR_RE.search(e["key"])
        if not m:
            continue
        key_year, actual_year = int(m.group(1)), int(year_field)
        diff = abs(key_year - actual_year)
        if diff == 0:
            continue
        code = "W1" if diff > 2 else "I1"
        issues.append(_issue(code, e, f"key year {key_year} ≠ year {actual_year} (Δ={diff})"))
    return issues


def check_journal_consistency(entries: list[dict]) -> list[dict]:
    """W2/W3: Same journal abbreviation or fjournal used with different counterpart."""
    issues: list[dict] = []
    abbr_to_full: dict[str, set[str]] = defaultdict(set)
    full_to_abbr: dict[str, set[str]] = defaultdict(set)

    for e in entries:
        j  = e["fields"].get("journal",  "").strip()
        fj = e["fields"].get("fjournal", "").strip()
        if j and fj:
            abbr_to_full[j].add(fj)
            full_to_abbr[fj].add(j)

    for abbr, fulls in sorted(abbr_to_full.items()):
        if len(fulls) > 1:
            variants = "; ".join(f'"{f}"' for f in sorted(fulls))
            issues.append({"code": "W2", "key": abbr, "line": 0,
                           "msg": f"'{abbr}' → {len(fulls)} fjournal variants: {variants}"})

    for full, abbrs in sorted(full_to_abbr.items()):
        if len(abbrs) > 1:
            variants = "; ".join(f'"{a}"' for a in sorted(abbrs))
            issues.append({"code": "W3", "key": full, "line": 0,
                           "msg": f"'{full}' ← {len(abbrs)} journal abbr variants: {variants}"})

    return issues


def check_missing_fjournal(entries: list[dict]) -> list[dict]:
    """W4: @article has 'journal' field but no 'fjournal' field."""
    issues: list[dict] = []
    for e in entries:
        if e["type"] == "article":
            j  = e["fields"].get("journal",  "").strip()
            fj = e["fields"].get("fjournal", "").strip()
            if j and not fj:
                issues.append(_issue("W4", e, "has 'journal' but no 'fjournal'"))
    return issues


_SINGLE_DASH_RANGE = re.compile(r"(?<!-)\s*-\s*(?!-)")


def check_page_format(entries: list[dict]) -> list[dict]:
    """W5: Page range uses single dash instead of the BibTeX double dash."""
    issues: list[dict] = []
    for e in entries:
        pages = e["fields"].get("pages", "").strip()
        if not pages or "--" in pages:
            continue
        if _SINGLE_DASH_RANGE.search(pages):
            fixed = _SINGLE_DASH_RANGE.sub("--", pages)
            issues.append(
                _fixable("W5", e, f"pages = {{{pages}}}  →  {{{fixed}}}",
                         "pages", pages, fixed,
                         line=e["field_lines"].get("pages", e["line"]))
            )
    return issues


_ARXIV_JOURNAL = re.compile(r"^arXiv:", re.IGNORECASE)
_ARXIV_DOI     = re.compile(r"^10\.48550/arXiv\.", re.IGNORECASE)


def check_arxiv_consistency(entries: list[dict]) -> list[dict]:
    """W6: Entry with arXiv journal but DOI not in 10.48550/arXiv.* format."""
    issues: list[dict] = []
    for e in entries:
        j   = e["fields"].get("journal", "").strip()
        doi = e["fields"].get("doi",     "").strip()
        if _ARXIV_JOURNAL.match(j) and doi and not _ARXIV_DOI.match(doi):
            issues.append(_issue("W6", e, f"arXiv entry has non-arXiv DOI: '{doi}'"))
    return issues


# Accents: symbol (\'e, \'{e}), letter (\v{s}), and standalone letters (\o, \i)
_SYM  = r"\\[`'\"^~=.]\s*(?:\{(?:\\[ij]|[A-Za-z])\}|\\[ij](?![A-Za-z])|[A-Za-z])"
_LET  = r"\\[uvHckbdrt]\{(?:\\[ij]|[A-Za-z])\}"
_WORD = r"\\(?:ss|aa|AA|ae|AE|oe|OE|[ijoOlL])(?![A-Za-z])"
# Already braced | unbraced | standalone (eats the space TeX would swallow)
_ACCENT = re.compile(rf"\{{({_SYM}|{_LET}|{_WORD})\}}|({_SYM}|{_LET})|({_WORD}) ?")


def _brace_accent(m: re.Match) -> str:
    acc = m.group(1) or m.group(2) or m.group(3)
    if acc[1] in "`'\"^~=.":
        acc = acc[:2] + re.sub(r"[\s{}]", "", acc[2:])
    return "{" + acc + "}"


def brace_accents(text: str) -> str:
    r"""Wrap accents in braces so BibTeX treats them as special characters.

    >>> brace_accents(r"Garc\'ia and \"{U}ber and Hu\v{s}")
    'Garc{\\\'i}a and {\\"U}ber and Hu{\\v{s}}'
    >>> brace_accents(r"Bacanl\i , S. and {\'e} and \textit{x}")
    "Bacanl{\\i}, S. and {\\'e} and \\textit{x}"
    """
    return _ACCENT.sub(_brace_accent, text)


def check_unbraced_accents(entries: list[dict]) -> list[dict]:
    """W7: Accent command not wrapped in braces, e.g. \\'e instead of {\\'e}."""
    issues: list[dict] = []
    for e in entries:
        for fname, fval in e["fields"].items():
            if fname in ("url", "doi"):
                continue
            fixed = brace_accents(fval)
            if fixed != fval:
                changed = sorted({m.group(0).strip() for m in _ACCENT.finditer(fval)
                                  if _brace_accent(m) != m.group(0)})
                issues.append(
                    _fixable("W7", e, f"{fname}: {', '.join(changed)}",
                             fname, fval, fixed)
                )
    return issues


def check_missing_dois(entries: list[dict]) -> list[dict]:
    """I3: @article entry has no DOI field."""
    issues: list[dict] = []
    for e in entries:
        if e["type"] == "article" and not e["fields"].get("doi", "").strip():
            issues.append(_issue("I3", e, "Article has no DOI"))
    return issues


_EMPTY_FIELD_SKIP = frozenset({
    # Commonly used as placeholders when the value is unknown/inapplicable;
    # an empty value here is intentional and should not be flagged.
    "number", "series", "address", "note", "url",
    "subtitle", "booksubtitle", "edition", "editor",
    # Handled by dedicated checks (I3) or genuinely optional for many types
    "doi", "volume", "pages",
})


def check_empty_fields(entries: list[dict]) -> list[dict]:
    """I4: Field is present but its value is empty (skips common placeholder fields)."""
    issues: list[dict] = []
    for e in entries:
        for fname, fval in e["fields"].items():
            if fname in _EMPTY_FIELD_SKIP:
                continue
            if not fval.strip():
                issues.append(
                    _issue("I4", e, f"Empty value for field '{fname}'",
                           line=e["field_lines"].get(fname, e["line"]))
                )
    return issues


def _only_initials(name: str) -> bool:
    r"""Whether "Surname, Given" has no given name spelled out.

    >>> [_only_initials(n) for n in ("Mardia, K. V.", "Leng, K.-D.", "S{\\'a}, {\\'A}.")]
    [True, True, True]
    >>> [_only_initials(n) for n in ("Cook, R. Dennis", "Li, Xi", "Kanika", "others")]
    [False, False, False, False]
    """
    given = _ascii(name.partition(",")[2])
    words = re.findall(r"[A-Za-z]+", given)
    return bool(words) and all(len(w) == 1 for w in words)


def check_initials(entries: list[dict]) -> list[dict]:
    """I5: Author or editor whose given names are all initials."""
    issues: list[dict] = []
    for e in entries:
        for fname in ("author", "editor"):
            names = re.split(r"\s+and\s+", e["fields"].get(fname, ""))
            short = [n.strip() for n in names if _only_initials(n)]
            if short and e["key"] not in _KEEP_KEYS:
                issues.append(
                    _issue("I5", e, f"Only initials in {fname}: " + "; ".join(short),
                           line=e["field_lines"].get(fname, e["line"]))
                )
    return issues


def check_key_format(entries: list[dict]) -> list[dict]:
    """W8: Citation key not in <Surname><Year><Keyword> format."""
    keys, fallback = suggest_keys(entries)
    return [
        _fixable("W8", entries[i], f"Key not <Surname><Year><Keyword>  →  '{k}'"
                 + ("  (letter fallback)" if i in fallback else ""),
                 "key", entries[i]["key"], k, line=entries[i]["line"])
        for i, k in keys.items()
    ]


_NAME_FIELDS = ("journal", "fjournal", "publisher", "series")


def _same_name(a: str, b: str) -> bool:
    """Whether two different strings are probably the same name.

    Names that differ only in a series letter, a number, or a numeral are not.

    >>> _same_name("PLOS One", "PLOS ONE"), _same_name("Prentice-Hall", "Prentice Hall")
    (True, True)
    >>> _same_name("SIAM Journal of Computing", "SIAM Journal on Computing")
    True
    >>> _same_name("Annals, Series A", "Annals, Series B"), _same_name("Phys. Rev.", "Phys. Rev. E")
    (False, False)
    """
    x, y = (re.findall(r"[a-z0-9]+", _ascii(n).lower()) for n in (a, b))
    if x == y:
        return True
    x, y = (" ".join(w for w in n if not re.fullmatch(r"[a-z]|[ivx]+|.*\d.*", w))
            for n in (x, y))
    return x != y and bool(difflib.get_close_matches(x, [y], 1, 0.92))


def check_similar_names(entries: list[dict]) -> list[dict]:
    """W9: Nearly identical journal, publisher, or series names."""
    issues: list[dict] = []
    for fname in _NAME_FIELDS:
        users: dict[str, list[dict]] = defaultdict(list)
        for e in entries:
            name = e["fields"].get(fname, "").strip()
            if name and not _ARXIV_JOURNAL.match(name):
                users[name].append(e)
        # Most used first, so that the rarer name of each pair is reported
        names = sorted(users, key=lambda n: (-len(users[n]), n))
        for i, rare in enumerate(names):
            for name in names[:i]:
                if _same_name(rare, name):
                    e = users[rare][0]
                    issues.append(
                        _issue("W9", e, f"{fname} '{rare}' ({len(users[rare])}) ~ "
                               f"'{name}' ({len(users[name])})",
                               line=e["field_lines"][fname])
                    )
    return issues


# Correct title words that resemble a common one
_TITLE_OK = frozenset("""
angeles constructing convolution modelos mouvement visualisation
""".split())


def check_title_typos(entries: list[dict]) -> list[dict]:
    r"""W10: Title word used in one entry only that resembles a common one.

    >>> T = ["Wrapped models"] * 5 + ["Wrappped data", "Unwrapped data", "Wrapped model"]
    >>> [i["msg"] for i in check_title_typos(
    ...     [{"key": "", "line": 0, "field_lines": {}, "fields": {"title": t}} for t in T])]
    ["'wrappped' (wrapped?)"]
    """
    users: dict[str, list[dict]] = defaultdict(list)
    for e in entries:
        title = " ".join(e["fields"].get(f, "")
                         for f in ("title", "subtitle", "booktitle", "booksubtitle"))
        for w in set(re.findall(r"[a-z]{5,}", _ascii(title).lower())):
            users[w].append(e)
    common = [w for w, es in users.items() if len(es) >= 5]
    issues: list[dict] = []
    for w, es in users.items():
        if len(es) > 1 or w in _TITLE_OK:
            continue
        for c in difflib.get_close_matches(w, common, 1, 0.91):
            # Inflected and compound words
            if not (w.startswith(c) or w.endswith(c) or c.startswith(w)):
                issues.append(_issue("W10", es[0], f"'{w}' ({c}?)",
                                     line=es[0]["field_lines"].get("title", es[0]["line"])))
    return issues


def check_missing_locators(entries: list[dict]) -> list[dict]:
    """I6: Article without volume or pages, or chapter or paper without pages."""
    needed = {"article": ("volume", "pages"), "incollection": ("pages",),
              "inproceedings": ("pages",)}
    issues: list[dict] = []
    for e in entries:
        if e["key"] in _KEEP_KEYS or _ARXIV_JOURNAL.match(e["fields"].get("journal", "")):
            continue
        missing = [f for f in needed.get(e["type"], ())
                   if not e["fields"].get(f, "").strip()]
        if missing:
            issues.append(_issue("I6", e, f"No {' or '.join(missing)}"))
    return issues


# ── Checks beyond the entries ──────────────────────────────────────────────────

def check_ascii(filepath: str) -> list[dict]:
    """E6: Non-ASCII character anywhere in the file, @comment included."""
    with open(filepath, encoding="utf-8") as fh:
        return [{"code": "E6", "key": " ".join(sorted(set(bad))), "line": n,
                 "msg": "use the LaTeX encoding"}
                for n, line in enumerate(fh, 1)
                if (bad := re.findall(r"[^\x00-\x7f]", line))]


def check_side_files(entries: list[dict], folder: Path) -> list[dict]:
    """E7/W11: authors.csv and keymap-v1-v2.csv do not match the bib."""
    names = {e["key"]: {n.strip() for f in ("author", "editor")
                        for n in re.split(r"\s+and\s+", e["fields"].get(f, ""))}
             for e in entries}
    issues: list[dict] = []

    def add(code: str, key: str, line: int, msg: str) -> None:
        issues.append({"code": code, "key": key, "line": line, "msg": msg})

    path = folder / "keymap-v1-v2.csv"
    if path.exists():
        with open(path, encoding="utf-8", newline="") as fh:
            for row in (rows := csv.reader(fh)):
                if row[1] not in names:
                    add("E7", row[1], rows.line_num, f"not in the bib ({path.name})")

    path = folder / "authors.csv"
    if path.exists():
        with open(path, encoding="utf-8", newline="") as fh:
            for row in (rows := csv.DictReader(fh)):
                for key in row["bib_keys"].split(";"):
                    if key not in names:
                        add("E7", key, rows.line_num, f"not in the bib ({path.name})")
                    elif row["applied_name"] not in names[key]:
                        add("W11", key, rows.line_num,
                            f"no '{row['applied_name']}' in the entry ({path.name})")
    return issues


# ── Keys ───────────────────────────────────────────────────────────────────────

# Exempt keys: the sorting sentinel and the key recommended by the DLMF
_KEEP_KEYS = frozenset({"zzz", "NIST:DLMF"})
_KEY_RE = re.compile(r"^[A-Z][A-Za-z]*\d{4}[A-Z][A-Za-z0-9]*$")

# Title words never used as keywords: function words, name particles,
# non-English articles, and generic words that do not identify a work
_STOP = frozenset("""
a an the of on in for to with and or by from at as into onto via upon over
under about among between through within without against toward towards
its their this that these those is are be
von van de der den di du le la
un une una el los las les des del et y und die das zur zum sur uber il
new note notes some remark remarks comment comments certain further more
recent advances use using statistical statistics analysis general study
studies introduction approach method methods problem problems class family
properties contribution contributions theory data
""".split())


def _ascii(s: str) -> str:
    """Strip LaTeX accents, macros, math markup, and possessives from s."""
    s = re.sub(r"\\[`'^\"~=.]|\\[uvHckrbdt](?=[{ ])", "", s)
    s = re.sub(r"\\(aa|AA|ae|AE|oe|OE|ss|o|O|l|L|i|j)(?![A-Za-z])", r"\1", s)
    s = re.sub(r"\\[A-Za-z]+", " ", s)
    s = re.sub(r"[$_^]", "", s)
    s = re.sub(r"'s\b", "", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return s.replace("{", "").replace("}", "")


def _camel(s: str) -> str:
    r"""Join the alphanumeric parts of s, each with its first letter capitalized.

    >>> _camel("Garc\\'ia-Portugu\\'es"), _camel("von Mises"), _camel("{\\o}")
    ('GarciaPortugues', 'VonMises', 'O')
    """
    return "".join(p[:1].upper() + p[1:]
                   for p in re.split(r"[^A-Za-z0-9]+", _ascii(s)))


def _key_parts(e: dict) -> tuple[str, list[str]]:
    """Return <Surname><Year> and the candidate keywords from the title."""
    f = e["fields"]
    name = (f.get("author") or f.get("editor") or "").split(" and ")[0].strip()
    if "," in name:
        name = name.split(",")[0]
    elif not name.startswith("{"):
        name = name.split()[-1] if name else ""
    words = [w for w in map(_camel, _ascii(f.get("title", "")).split())
             if w and w.lower() not in _STOP]
    # The keyword must not start with a digit, as it follows the year
    while words and words[0][0].isdigit():
        words.pop(0)
    return _camel(name) + re.sub(r"\D", "", f.get("year", "")), words


def suggest_keys(entries: list[dict]) -> tuple[dict[int, str], set[int]]:
    r"""Suggest <Surname><Year><Keyword> keys for the non-conforming entries.

    Conforming keys are frozen. Keys are compared lowercased, as BibTeX keys
    are case-insensitive. Colliding suggestions append their first remaining
    title word not shared by all the colliders; a letter suffix is the last
    resort. Returns {entry index: key} and the indexes with a letter suffix.

    >>> E = [{"key": k, "fields": {"author": a, "year": "1975", "title": t}}
    ...      for k, a, t in [
    ...      ("Mardia1975c", "Mardia, K. V.", "Algorithm AS 81: circular"),
    ...      ("Mardia1975e", "Mardia, K. V.", "Algorithm AS 80: spherical"),
    ...      ("Mardia1975Algorithm", "Mardia, K. V.", "Algorithm"),
    ...      ("Mises", "von Mises, R.", "\\\"{U}ber die Ganzzahligkeit")]]
    >>> suggest_keys(E)
    ({0: 'Mardia1975Algorithm81', 1: 'Mardia1975Algorithm80', 3: 'VonMises1975Ganzzahligkeit'}, set())
    """
    taken = {e["key"].lower() for e in entries
             if e["key"] in _KEEP_KEYS or _KEY_RE.match(e["key"])}
    todo: dict[int, tuple[str, list[str], list[str]]] = {}
    for i, e in enumerate(entries):
        if e["key"].lower() not in taken:
            base, words = _key_parts(e)
            todo[i] = (base, words[:1], words[1:])
    fallback: set[int] = set()

    while True:
        cands = {i: (b + "".join(c)).lower() for i, (b, c, _) in todo.items()}
        count = Counter(cands.values())
        clashes: dict[str, list[int]] = defaultdict(list)
        for i, cand in cands.items():
            if count[cand] > 1 or cand in taken:
                clashes[cand].append(i)
        if not clashes:
            return {i: b + "".join(c) for i, (b, c, _) in todo.items()}, fallback

        moved = False
        for ids in clashes.values():
            # Words shared by all the colliders do not disambiguate them
            shared = set.intersection(*(set(todo[i][2]) for i in ids)) \
                if len(ids) > 1 else set()
            for i in ids:
                b, c, rest = todo[i]
                rest = [w for w in rest if w not in shared]
                if rest:
                    todo[i] = (b, c + rest[:1], rest[1:])
                    moved = True
        if not moved:
            for ids in clashes.values():
                for j, i in enumerate(ids):
                    b, c, _ = todo[i]
                    todo[i] = (b, c + ["abcdefghijklmnopqrstuvwxyz"[j % 26]], [])
                    fallback.add(i)


# ── Helpers ────────────────────────────────────────────────────────────────────

def _issue(code: str, e: dict, msg: str, line: int | None = None) -> dict:
    return {
        "code": code,
        "key":  e["key"],
        "line": line if line is not None else e["line"],
        "msg":  msg,
    }


def _fixable(
    code: str,
    e: dict,
    msg: str,
    field: str,
    old_value: str,
    new_value: str,
    line: int | None = None,
) -> dict:
    d = _issue(code, e, msg,
               line if line is not None else e["field_lines"].get(field, e["line"]))
    d.update({"fixable": True, "field": field,
              "old_value": old_value, "new_value": new_value})
    return d


# ── Report ─────────────────────────────────────────────────────────────────────

_DESCRIPTIONS: dict[str, str] = {
    "E1": "Duplicate citation keys",
    "E2": "Duplicate DOI values",
    "E3": "Missing required fields",
    "E4": "DOI field contains URL prefix  [auto-fix]",
    "E5": "Duplicate field within entry",
    "E6": "Non-ASCII character",
    "E7": "Key of a CSV file missing from the bib",
    "W1": "Key year mismatch > 2 years",
    "W2": "Same journal abbreviation → different fjournal",
    "W3": "Same fjournal → different journal abbreviation",
    "W4": "Article missing fjournal field",
    "W5": "Page range with single dash  [auto-fix]",
    "W6": "arXiv entry with non-arXiv DOI format",
    "W7": "Accent command not wrapped in braces  [auto-fix]",
    "W8": "Key not in <Surname><Year><Keyword> format  [auto-fix]",
    "W9": "Nearly identical journal, publisher, or series names",
    "W10": "Possible typo in a title",
    "W11": "Name in authors.csv missing from its entry",
    "I1": "Key year mismatch 1–2 years (preprint dating — usually expected)",
    "I3": "Article missing DOI",
    "I4": "Empty field value",
    "I5": "Given names are only initials",
    "I6": "Missing volume or pages",
}


def print_report(
    all_issues: list[dict],
    total_entries: int,
    bib_file: str,
    summary_only: bool = False,
) -> None:
    by_code: dict[str, list[dict]] = defaultdict(list)
    for iss in all_issues:
        by_code[iss["code"]].append(iss)

    W = 64
    print("=" * W)
    print("  DirectionalStats.bib — Quality Report")
    print(f"  File:    {bib_file}")
    print(f"  Entries: {total_entries}")
    print(f"  Issues:  {len(all_issues)}")
    print("=" * W)

    for sev, label in (("E", "ERRORS"), ("W", "WARNINGS"), ("I", "INFO")):
        codes = sorted((c for c in by_code if c.startswith(sev)), key=lambda c: int(c[1:]))
        if not codes:
            continue
        count = sum(len(by_code[c]) for c in codes)
        print(f"\n{'─' * W}")
        print(f"  {label}  ({count})")
        print(f"{'─' * W}")

        for code in codes:
            isslist = by_code[code]
            print(f"\n[{code}] {_DESCRIPTIONS.get(code, code)}  ({len(isslist)})")
            if summary_only:
                continue
            for iss in sorted(isslist, key=lambda x: x["line"]):
                loc = f" (line {iss['line']})" if iss["line"] else ""
                print(f"  • {iss['key']}{loc}: {iss['msg']}")

    fixable = [i for i in all_issues if i.get("fixable")]
    if fixable:
        print(f"\n{'─' * W}")
        print(f"  AUTO-FIXABLE  ({len(fixable)} issues — rerun with --fix)")
        print(f"{'─' * W}")
        fc: dict[str, int] = defaultdict(int)
        for i in fixable:
            fc[i["code"]] += 1
        for code, cnt in sorted(fc.items()):
            print(f"  [{code}] {_DESCRIPTIONS.get(code, code)}: {cnt} issue(s)")

    print()


# ── Fix ────────────────────────────────────────────────────────────────────────

def apply_fixes(filepath: str, fixable_issues: list[dict]) -> str:
    """Return corrected file content with all auto-fixable issues applied."""
    with open(filepath, encoding="utf-8") as fh:
        lines = fh.readlines()

    replacements: dict[int, list[tuple[str, str]]] = defaultdict(list)
    for iss in fixable_issues:
        replacements[iss["line"]].append((iss["old_value"], iss["new_value"]))

    for line_no, repls in replacements.items():
        idx = line_no - 1
        if 0 <= idx < len(lines):
            line = lines[idx]
            for old, new in repls:
                # {old} is a field value, {old, an entry key
                line = re.sub(r"\{" + re.escape(old) + r"(?=[},])",
                              lambda _: "{" + new, line, count=1)
            lines[idx] = line

    return "".join(lines)


# ── Main ───────────────────────────────────────────────────────────────────────

_ALL_CHECKS = [
    check_duplicate_keys,
    check_duplicate_dois,
    check_required_fields,
    check_doi_prefix,
    check_duplicate_entry_fields,
    check_key_year_mismatch,
    check_journal_consistency,
    check_missing_fjournal,
    check_page_format,
    check_arxiv_consistency,
    check_unbraced_accents,
    check_missing_dois,
    check_empty_fields,
    check_initials,
    check_key_format,
    check_similar_names,
    check_title_typos,
    check_missing_locators,
]


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Check a BibTeX file for quality issues.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    ap.add_argument("--bib",     default="DirectionalStats.bib",
                    help="BibTeX file to check (default: DirectionalStats.bib)")
    ap.add_argument("--fix",     action="store_true",
                    help="Apply auto-fixes in place (review with git diff)")
    ap.add_argument("--summary", action="store_true",
                    help="Print only counts per issue code")
    ap.add_argument("--write-keymap", metavar="CSV",
                    help="Write old,new rows with the keys suggested by W8")
    args = ap.parse_args()

    entries = parse_bib(args.bib)

    all_issues: list[dict] = []
    for check in _ALL_CHECKS:
        all_issues.extend(check(entries))
    all_issues.extend(check_ascii(args.bib))
    all_issues.extend(check_side_files(entries, Path(args.bib).parent))

    print_report(all_issues, len(entries), args.bib, summary_only=args.summary)

    if args.fix:
        fixable = [i for i in all_issues if i.get("fixable")]
        if fixable:
            fixed_content = apply_fixes(args.bib, fixable)
            with open(args.bib, "w", encoding="utf-8") as fh:
                fh.write(fixed_content)
            counts = Counter(i["code"] for i in fixable)
            print(f"Fixed {len(fixable)} issue(s) in place: "
                  + ", ".join(f"[{c}] {n}" for c, n in sorted(counts.items())))
            # New keys must be visible even with --summary
            for i in fixable:
                if i["code"] == "W8":
                    print(f"  {i['old_value']}  →  {i['new_value']}")
            print("Review the changes with: git diff")
        else:
            print("No auto-fixable issues found.")

    if args.write_keymap:
        keys, fallback = suggest_keys(entries)
        with open(args.write_keymap, "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh, lineterminator="\n").writerows(
                (entries[i]["key"], k) for i, k in keys.items())
        print(f"Keymap written to: {args.write_keymap}  ({len(keys)} keys, "
              f"{len(fallback)} with letter fallback)")

    has_errors = any(i["code"].startswith("E") for i in all_issues)
    return 1 if has_errors else 0


if __name__ == "__main__":
    sys.exit(main())
