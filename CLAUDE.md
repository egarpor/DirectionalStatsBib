# DirectionalStats.bib — Agent Instructions

## Repository purpose

Curated BibTeX bibliography on Directional Statistics (~1,780 entries). Primary file: `DirectionalStats.bib`.

---

## Automatic bib-cleaning agent

When asked to clean, check, validate, or audit the bibliography, run
`bibcheck.py` and act on its output.

### Quick check (read-only, no changes)

```bash
python bibcheck.py
```

Use `--summary` for a compact count-only view.

### Clean (single command)

```bash
./bibclean.sh
git diff   # review
```

It applies the auto-fixes in place (`bibcheck.py --summary --fix`), then sorts
and formats with bibtex-tidy. The auto-fixes (E4, W5, W7, W8) are always safe
to apply without human review: W8 renames only keys not yet in
`<Surname><Year><Keyword>` format, i.e., new entries, and prints `old → new`.

---

## Issue codes

| Code | Severity | Meaning | Action |
|------|----------|---------|--------|
| E1 | Error | Duplicate citation key | Fix manually — keep the more complete entry |
| E2 | Error | Same DOI in two entries | Investigate — usually one entry is wrong or a duplicate |
| E3 | Error | Missing required field | Add the field |
| E4 | Error | DOI has URL prefix | Auto-fix with `./bibclean.sh` |
| E5 | Error | Field duplicated within entry | Remove duplicate |
| E6 | Error | Non-ASCII character, even in `@comment` | Use the LaTeX encoding |
| E7 | Error | Key of `authors.csv` or `keymap-v1-v2.csv` not in the bib | Update the CSV file, or restore the key |
| W1 | Warning | Key year differs from year field by >2 | Check whether the key or the year is wrong |
| W2 | Warning | Same journal abbreviation → different fjournal | Unify the fjournal value |
| W3 | Warning | Same fjournal → different journal abbreviation | Unify the journal abbreviation |
| W4 | Warning | Article has journal but no fjournal | Add the full journal name |
| W5 | Warning | Page range with single dash | Auto-fix with `./bibclean.sh` |
| W6 | Warning | arXiv entry with non-arXiv DOI | Use `10.48550/arXiv.XXXX.XXXXX` format |
| W7 | Warning | Accent command not wrapped in braces | Auto-fix with `./bibclean.sh` |
| W8 | Warning | Key not in `<Surname><Year><Keyword>` format | Auto-fix with `./bibclean.sh` |
| W9 | Warning | Nearly identical journal, publisher, or series names | Unify them, unless they are really different |
| W10 | Warning | Possible typo in a title | Fix it; if the word is right, add it to `_TITLE_OK` in `bibcheck.py` |
| W11 | Warning | Name in `authors.csv` that its entry does not have | Update `applied_name` (and `bib_name`) in `authors.csv` |
| I1 | Info | Key year ± 1–2 years | Usually expected (preprint → published); skip unless clearly wrong |
| I3 | Info | Article missing DOI | Look up the DOI and add it |
| I4 | Info | Non-placeholder field is empty | Investigate and fill in or remove |
| I5 | Info | Given names are only initials | Look up the full names; leave them if unknown |
| I6 | Info | Article without volume or pages, or chapter or paper without pages | Look them up; leave them if there are none |

---

## BibTeX conventions

### Entry field order

All entries must use this exact field order (bibclean.sh enforces it):

```
title, subtitle, author, year, journal, fjournal, booktitle, booksubtitle,
publisher, address, series, volume, number, pages, editor, edition, note, url, doi
```

### Citation key format

`<Surname><Year><Keyword>` (since v2.0), e.g. `Mardia1999Directional`,
`GarciaPortugues2023ProjectionBased`, `VonMises1918Ganzzahligkeit`:

- `Surname`: first author's (or first editor's) full surname, ASCII, accents
  stripped, each part capitalized and joined (`Garc{\'i}a-Portugu{\'e}s` →
  `GarciaPortugues`, `von Mises` → `VonMises`).
- `Year`: the 4-digit `year` field when the key is created.
- `Keyword`: first title word not in `_STOP` (function words, name particles,
  generic words such as *new*, *note*, *statistical*, *analysis*), capitalized;
  hyphenated compounds are joined (`GoodnessOfFit`).
- Collisions (case-insensitive) append the first title word not shared by all
  colliders (`Lo1977ExponentialCircle`); a letter suffix is the last resort.
- Exempt keys: `zzz` (sorting sentinel) and `NIST:DLMF` (official DLMF key).

New entries may use any placeholder key (e.g. `new1`): `./bibclean.sh` assigns
the final one (W8). Keys are frozen once they conform: do not rename them after
correcting the author, title, or year. Hence a preprint key keeps its year
after publication (W1/I1 then flag it, which is expected). `keymap-v1-v2.csv`
maps the v1 keys (`SurnameYYYY[a-f]`) to v2.0.

### Author and editor names

`Surname, Given`, with the given names spelled out (since v2.0), as far as the
paper signs them. Expand the initials that the paper prints, and add or drop
none:

- Signed `K. V. Mardia` → `Mardia, Kanti V.`; middle names can stay as
  initials.
- Signed `P. Ainsleigh` → `Ainsleigh, Phillip`, even if other papers print
  `Phillip L.`.
- The surname, its accents, and the author order also follow each paper's own
  byline. Do not unify a person's name across entries.
- Unknown given names stay as initials (I5). Never guess them from the surname
  and the topic: many authors share surname and initials.

`authors.csv` keeps the evidence: the signed name, the full name, the name
used in the bib, the sources, and the keys.

### Journal fields

Every `@article` must have both:
- `journal` — abbreviated name (e.g., `Ann. Stat.`)
- `fjournal` — full name (e.g., `Annals of Statistics`)

For arXiv preprints:
- `journal = {arXiv:XXXX.XXXXX}` and `fjournal = {arXiv:XXXX.XXXXX}`
- `doi = {10.48550/arXiv.XXXX.XXXXX}`

### Sorting

Entries are sorted: by type → inverse chronological order → alphabetical by
first author surname. `bibtex-tidy` handles this automatically.

### Special characters

Use LaTeX encoding throughout, with the whole accent braced: `{\'e}`, `{\"o}`,
`{\c{c}}`, `{\o}`, `{\i}` (W7). Braced, BibTeX treats the accent as one special
character, so sorting, initials, labels, and case changes keep it with its
letter (https://tex.stackexchange.com/a/57745). Write `{\'i}`, not `{\'\i}`.
Do **not** use Unicode directly: the file is pure ASCII, even in `@comment`.

### DOIs

- Bare DOI only — no `https://doi.org/` prefix.
- All lowercase preferred, though mixed case is acceptable.
- Legacy Springer BF-format DOIs (`10.1007/bf…`) are fine: all the ones in the
  bib are registered in Crossref.

## Files

| File | Purpose |
|------|---------|
| `DirectionalStats.bib` | Main bibliography (edit this) |
| `bibcheck.py` | Quality checker / auto-fixer |
| `bibclean.sh` | Applies the bibcheck.py auto-fixes, then sorts and formats with bibtex-tidy |
| `.github/workflows/bibcheck.yml` | Runs `bibcheck.py` on every push and pull request; fails on errors (E) only |
| `processing.R` | R utilities: journal consistency, missing DOIs |
| `other-bibs/` | Derived subset files (do not edit directly) |
| `authors.csv` | Full author names and their sources |
| `keymap-v1-v2.csv` | Maps the v1 keys to the v2.0 keys (old,new; no header) |
