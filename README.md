DirectionalStats.bib
====================
[![License](https://img.shields.io/badge/license-CC_BY--SA_4.0-blue.svg)](https://creativecommons.org/licenses/by-sa/4.0/)

`DirectionalStats.bib` is a curated BibTeX file with the details of virtually all publications on Directional Statistics published to date. The initial version was compiled by Arthur Pewsey and Eduardo García-Portugués to accompany the invited discussion paper *Recent advances in directional statistics* ([doi:10.1007/s11749-021-00759-x](https://doi.org/10.1007/s11749-021-00759-x)), published in *Test*.

## Usage

[Retrieve the most updated version](https://raw.githubusercontent.com/egarpor/DirectionalStatsBib/master/DirectionalStats.bib) (right click and "Save as") and use it with `\bibliography{DirectionalStats}` in your LaTeX document. For the compatibility of certain characters, consider adding `\usepackage[T1]{fontenc}` in your LaTeX preamble.

A human-readable rendering of all the entries is available in [`DirectionalStats.pdf`](https://github.com/egarpor/DirectionalStatsBib/blob/master/DirectionalStats.pdf), compiled from [`DirectionalStats.tex`](https://github.com/egarpor/DirectionalStatsBib/blob/master/DirectionalStats.tex).

The entries are sorted alphabetically by their type (first `@article`s, second `@book`s, etc), then inverse chronological order, then alphabetical order from the author's surname. The fields of each entry are sorted according to the following order: title, subtitle, author, year, journal, fjournal, booktitle, booksubtitle, publisher, address, series, volume, number, pages, editor, edition, note, url, doi.

## Citation keys

Since v2.0, the citation keys follow the format `<Surname><Year><Keyword>`: the first author's surname, the year, and the first informative word of the title, e.g., `Mardia1999Directional`. Once created, a key does not change, so the key of a preprint keeps its year after publication.

v2.0 renamed all the keys of v1.x (`<Surname><Year>[a-f]`, e.g., `Mardia1999a`). [`keymap-v1-v2.csv`](https://raw.githubusercontent.com/egarpor/DirectionalStatsBib/master/keymap-v1-v2.csv) maps each v1.x key to its v2.0 key. To update the citations of a LaTeX document written with v1.x keys, save `keymap-v1-v2.csv` in the folder of the document and run the following (it rewrites `paper.tex` in place, so keep a copy):

```bash
python3 - paper.tex <<'EOF'
import csv, re, sys
keymap = dict(csv.reader(open("keymap-v1-v2.csv")))
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
remap = lambda m: m.group(1) + re.sub(
    r"[^,\s]+", lambda k: keymap.get(k.group(), k.group()), m.group(2)) + "}"
text = re.sub(r"(\\[A-Za-z]*[Cc]ite[A-Za-z]*\*?(?:\[[^\]]*\])*\{)([^}]*)\}",
              remap, text)
open(path, "w", encoding="utf-8").write(text)
EOF
```

## Contributions

You are most welcome to contribute the details of any paper related to Directional Statistics (or relevant to the field) and report typos. Please contribute new entries following the template style and with full publishing information, including the full given names of the authors. The simplest way to do so is to search previous entries (`@article`, `@book`, `@collection`, `@incollection`, `@inproceedings`, `@manual`, etc.) and imitate as close as possible. To contribute entries, either open a pull request or reach out by email.

## Citation

If you found `DirectionalStats.bib` useful, you may consider citing the *Test* paper:

```
@article{Pewsey2021Directional,
	title        = {Recent advances in directional statistics},
	author       = {Pewsey, Arthur and Garc{\'i}a-Portugu{\'e}s, Eduardo},
	year         = {2021},
	journal      = {Test},
	fjournal     = {Test},
	volume       = {30},
	number       = {1},
	pages        = {1--58},
	doi          = {10.1007/s11749-021-00759-x}
}
```

## License

All the material in this repository is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
