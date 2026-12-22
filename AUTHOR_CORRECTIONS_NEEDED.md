# Author-name corrections needed

Status 2026-10-04: the corroborated fixes (75 edits in 65 lines of `DirectionalStats.bib`) are applied, each re-verified on the publication's own page, PDF, or title page (`verify_out.csv` in the session scratchpad; 71 of 71 verified), without changing keys or expanding initials; `authors.csv` was re-pointed to the corrected name strings. The items marked as not applied still need a byline check or a decision.

Status 2026-12-22: the full given names are applied to the bib (issue #27), each expanded only as far as the entry signs it. The names below therefore show the form before the expansion.

These problems in `DirectionalStats.bib` were found while building `authors.csv` for issue #27 (October 2026). The evidence for each one is in the `notes` and `sources` columns of `authors.csv`. Keys are v1 keys; map them through `keymap-v1-v2.csv`.

## Fixed

- `Breckling1989`: the field was `editor` and is now `author`. The title page of the local PDF prints "Author: Jens Breckling". Crossref wrongly lists him as editor.

## Handled by the v2 key rename (no manual action)

These keys are misspelled. `keymap-v1-v2.csv` already renames them correctly.

- `Zernkie1928` → `Zernike1928Wahrscheinlichkeitsrechnung`
- `Vincez1960` → `Vincenz1960Probability`
- `Kurtz2015` → `Kurz2015Directional`

## Name errors, double-checked against the publications (APPLIED 2026-10-04)

| key | field | current | proposed | evidence |
|---|---|---|---|---|
| Chikuse1993a, Sarma1993 | editor | `Matsusita, K.` | `Matusita, K.` | zbMATH 0835.00024, library catalog |
| Sapiro2001a | editor | `Devore, R. A.` | `DeVore, R. A.` | zbMATH 0962.00005, print catalog record |
| Okumura1997 | editor | `Gy{\"o}r, I.` | `Gy{\H{o}}ri, I.` | zbMATH 0885.00051 |
| Downs1974 | editor | `van der Wiele, L.` | `Vande Wiele, R. L.` | NLM authority, BnF record, citing works |
| Downs1974 | editor | (missing) | add `Richart, R. M.` (third of four editors: Ferin, Halberg, Richart, Vande Wiele) | NLM catalog, citing works |
| Sanchez2012 | author | `S{\'a}nchez, E. H.` | `Hern{\'a}ndez-S{\'a}nchez, E.` | journal PDF byline |
| RamabhadraSarma2011 | author | `Rao, A. V. D.` | `Dattatreya Rao, A. V.` | T&F byline, Crossref |
| Solari2016 | author | `Angel Losada, M.` | `Losada, M. {\'A}.` | ScienceDirect byline |
| Berens2018 | author | `Berens, B.` | `Berens, P.` | PyCircStat `setup.py`, PyPI |
| Jupp1995 | editor | `Tiit, M.` | `Tiit, E.-M.` | zbMATH |
| Farebrother1995 | editor | `Tiit, E. M.` | `Tiit, E.-M.` | zbMATH (same volume as Jupp1995); being re-verified on the volume's title page, since it was proposed for consistency rather than from the print |
| Kent2017, Kent2017a | editor | `Leve, F. W.` | `Leve, F. A.` | title-page statement in the library catalog |
| Sklar1959 | author | `Sklar, M.` | `Sklar, A.` (decision: the paper prints only "M. SKLAR", M. = Monsieur, so no given initial is printed) | local PDF: "M." is "Monsieur"; Sklar (1996) cites it as "Sklar, A. (1959)" |
| Dudley1975 | author | `Gin{\'e}, M. E.` | `Gin{\'e}, E.` | local PDF byline "EVARIST GINE M." (M. = Masdeu, his second surname) |
| Felicisimo2014 | author | `Garc{\'i}a Rodr{\'i}guez, J. C.` | `Garc{\'i}a Rodr{\'i}guez, P.` | CRAN DESCRIPTION v1.6 |
| Felicisimo2014 | author | `Ru{\'i}z Cuetos, J. C.` | `Ruiz Cuetos, J. C.` | CRAN DESCRIPTION v1.6 |

## Name errors found by the agents (not yet double-checked; NOT applied unless also listed in an applied section)

| key | current | proposed | note |
|---|---|---|---|
| Illes2013 | `Boue, M.` | `Bou{\'e}, M.` | accent printed by Crossref and ScienceDirect |
| Fisher1984, Best1979 | `Best, D.` | `Best, D. J.` | both papers print D. J. Best |
| Best1979 | `Fisher, N.` | `Fisher, N. I.` | |
| Bingham1975 | `Bingham, M. S.` only | add `Mardia, K. V.` | Crossref and Springer chapter list both authors |
| Purkayastha1992 | `Purkayastha, S.` only | add `Mukerjee, R.` | zbMATH 148969 |
| Gadsen1983 | `Gadsen, R. J.` | `Gadsden, R. J.` | publisher misprint copied into the bib |
| Kent2017b | `Hussein, I.` | `Hussein, I. I.` | same author as in the other Kent2017 entries |
| Arnold2018a | `Jupp, P.` | `Jupp, P. E.` | |
| Kelker1987 | `Kelker, D. G.` | `Kelker, Douglas` | APPLIED 2026-12-22: the paper prints only D.; the person is Douglas H. Kelker |
| Klemela1997 | `Klemel{\"a}, J. S` | `Klemel{\"a}, J.` | APPLIED 2026-12-22 as `Klemel{\"a}, Jussi`: no middle name S. in any source |
| Morris1974 | `Morris, J.` | `Morris, J. E.` | Biometrika byline, JSTOR, MathSciNet |
| Ngoc2018 | `Ngoc, T. M. P.` | `Pham Ngoc, T. M.` | compound surname Pham Ngoc |
| Comte2003 | `Taupin, M. L.` | `Taupin, M.-L.` | APPLIED 2026-12-22 as `Taupin, Marie-Luce` |
| Xu2002 | `Xu, P. L.` | `Xu, P.` | APPLIED 2026-12-22 as `Xu, Peiliang`; "L." is the second syllable |
| MorenoChavez2018 | `Rodriguez-Sedano, L. A.` | `Rodr{\'i}guez-Sedano, L. A.` | accent printed in the publication |
| Martin1999 | `Santabarbara, J. M.` | `Moreno Santab{\`a}rbara, J.` | Josep Moreno Santab{\`a}rbara: the byline's "M." is his first surname, Moreno, and Santab{\`a}rbara takes an accent (UPC research portal) |
| Martin1999 | `Martin, M.` | `Mart{\'i}n, M.` | accent in the byline (Manel Mart{\'i}n, UPC) |
| Jona-Lasinio2020, Mastrantonio2015, Mastrantonio2015a, Mastrantonio2016, Mastrantonio2016a, Mastrantonio2019 | `Jona Lasinio, G.` | one form for all | the same person appears under three surname strings |
| Wang2015, Jona-Lasinio2012, Jona-Lasinio2018 | `Jona-Lasinio, G.` | (same) | |
| JonaLasinio2019 | `{Jona Lasinio}, G.` | (same) | |
| McGraw2006 | `Yezierski, B.` | `Yezierski, R.` (judgement call) | the IEEE record prints B., but the person is Robert P. Yezierski (companion MICCAI 2006 paper) |
| Pizer2020, Zhang2013 | `Fletcher, T.` | `Fletcher, P. T.` (judgement call) | APPLIED 2026-12-22: `Fletcher, Tom` in Pizer2020 and `Fletcher, P. Thomas` in Zhang2013, whose PDF prints "P. Thomas Fletcher" |
| Zernkie1928 | `Radakovic, T.` | `Radakovi{\'c}, T.` (judgement call) | Wikipedia uses the accent; Springer prints Radakovic |

## Found while checking the full names (2026-12-22, NOT applied unless marked APPLIED)

Keys are v2.0 keys. "Opened" means that the source was opened again after the agent reported it; the others are as reported by the agents.

| key | current | proposed | evidence |
|---|---|---|---|
| Farrell1966Least | `Brook, J. E.` | `Brock, John E.` | opened: the reprint in "Problems in Applied Mathematics: Selections from SIAM Review" prints "J. E. Brock", and the resume of John Edison Brock (Naval Postgraduate School) lists this solution; Crossref has "Brook" |
| Waterman1963Spatial | `Frisch, Karl von` | `von Frisch, Karl` | opened: Crossref prints "Karl v. Frisch"; "von" is a particle, not a given name |
| Ngoc2018Noisy | `Ngoc, Thanh Mai Pham` | `Pham Ngoc, Thanh Mai` | compound surname Pham Ngoc (also listed above) |
| Fisher1989TwoDimensional | `Powell, Christopher McA.` | `Powell, C. McA.` as the signed form | the paper prints "C.McA. Powell"; the bib had `Powell, C. M.` |
| Vincenz1960Probability | `Bruckshaw, John McGarva` | `Bruckshaw, J. McG.` as the signed form | the paper prints "J. McG. Bruckshaw"; the bib had `Bruckshaw, J. M.` |
| Hodges1955Bivariate | `Hodges, Joseph L.` | `Hodges, Jr., Joseph L.` | the paper prints "J. L. Hodges, Jr." |
| Kurz2014Recursive | `Julier, Simon J.` | `Julier, Simon` | the paper prints "Simon Julier" |
| Bijral2007Mixture | `Grudic, Gregory Z.` | `Grudic, Greg` | the paper prints "Greg Grudic" |
| Dhillon2003Modeling | `Dhillon, Inderjit` | `Dhillon, Inderjit S.` | the report prints "Inderjit S. Dhillon" |
| Banerjee2009Text | `Dhillon, Inderjit S.` | `Dhillon, Inderjit` | the table of contents prints "Inderjit Dhillon" |
| Oliveira2013NonparametricDensity | `Oliveira, Mar{\'i}a` | `Oliveira P{\'e}rez, Mar{\'i}a` | thesis record |
| Shimizu2013Directional | `Wang, Min-Zhen` | `Wang, Minzhen` | opened: the English byline of the PDF prints "Minzhen Wang" |
| Collett1981Discriminating | title: "wrappped" | "wrapped" | APPLIED 2026-12-22: typo |
| Kent2017AnglesOnly | title: "discrimination analysis" | "discriminant analysis" | university repository record |
| Chikuse1995Large | title: "of the test for uniformity" | "of tests for uniformity" | APPLIED 2026-12-22: local PDF |

## Bib vs. Crossref author discrepancies, validated against the bylines (APPLIED 2026-10-04, except as noted)

Found by comparing every bib author list with Crossref, then checked by an agent against the printed byline. Not applied, because the agent's own evidence conflicts with the printed source: the unification of `Jona Lasinio`/`Jona-Lasinio` (the hyphenated bylines print the hyphen), `Mass{\'e}` in Genest2019 (the package DESCRIPTION prints Masse), `P{\k{e}}kalska` in Wilson2014 (the ogonek is only inferred), and `Rodr{\'i}guez-Casal` in Ameijeiras-Alonso2018 (the chapter byline is unhyphenated). In RodriguezLujan2017 only the order was changed; `Larra{\~n}aga, Pedro` was kept as is. 56 of 91 flagged discrepancies are real; the other 35 are Crossref noise (parse errors, swapped East Asian name order, truncated lists). Rows marked * repeat an issue listed above.

| key | kind | current | proposed | byline evidence |
|---|---|---|---|---|
| Barnett2020 | count | `Barnett, A. and Baker, P.` | `Barnett, A. and Baker, P. and Hughes, O.` | CRAN DESCRIPTION of season (2025 release, matching the bib year) lists 'Adrian Barnett [aut, cre], Peter Baker [aut], Oliver Hughes [aut]'. |
| Bingham1975* | count | `Bingham, M. S.` | `Bingham, M. S. and Mardia, K. V.` | Byline prints 'M. |
| Abe2009 | order | `Abe, T. and Shimizu, K. and Pewsey, A.` | `Abe, T. and Pewsey, A. and Shimizu, K.` | Byline prints 'Toshihiro Abe, Arthur Pewsey, Kunio Shimizu'; zbMATH and Crossref agree. |
| RodriguezLujan2017 | order | `Rodriguez-Lujan, L. and Bielza, C. and Larra{\~n}aga, Pedro` | `Rodriguez-Lujan, L. and Larra{\~n}aga, P. and Bielza, C.` | Byline prints 'Luis Rodriguez-Lujan, Pedro Larrañaga, Concha Bielza' (no accents on Rodriguez-Lujan). |
| Cai2012 | surname | `Cai, T.` | `Cai, T. T.` | Surname Cai is right (Crossref put 'Tony' into the family name). |
| Cordeiro1991 | surname | `Ferrari, S.` | `de Paula Ferrari, S. L.` (exact byline form; first applied as `Ferrari, S. L. P.`) | Byline prints 'GAUSS M. |
| Delechelle2007 | surname | `Delechelle, E.` | `Del{\'e}chelle, E.` | HAL record of this paper gives 'Eric Deléchelle, Marie-Cécile Péron, Steve Guyot'; Crossref ('Delchelle', 'Pron', 'Marie-Ccile') and IEEE ('Marie-Ccile') dropped exactly the accented e's, showing the  |
| Delechelle2007 | surname | `Peron, M.-C.` | `P{\'e}ron, M.-C.` | HAL record gives 'Marie-Cécile Péron'; Crossref 'Pron, Marie-Ccile' is the same name with the é's stripped. |
| Dudley1975* | surname | `Gin{\'e}, M. E.` | `Gin{\'e}, E.` | Byline prints 'RICHARD M. |
| Kanatani1984 | surname | `Kanatani, K.` | `Kanatani, K.-I.` | Byline prints 'Ken-Ichi Kanatani'. |
| Laha2019 | surname | `Raja, A. C. P.` | `Pravida Raja, A. C.` | Byline prints 'Arnab Kumar Laha, A. |
| RamabhadraSarma2011* | surname | `Rao, A. V. D.` | `Dattatreya Rao, A. V.` | T&F byline prints 'Ramabhadra Sarma, A. |
| Rao1984 | surname | `Rao, J. S.` | `Jammalamadaka, S. R.` | The chapter byline prints 'S. |
| SenGupta1991 | surname | `Rao, J. S.` | `Jammalamadaka, S. R.` | Byline prints 'A. |
| Solari2016* | surname | `Angel Losada, M.` | `Losada, M. {\'A}.` | Byline prints 'Sebastián Solari, Miguel Ángel Losada': Ángel is part of the given name (Miguel Ángel), surname Losada. |
| Larsen2002,Barndorff-Nielsen1982; Blesild1979 | surname variants | `Blaesild, P. | Bl{\ae}sild, P.` | `Bl{\ae}sild, P.` | Bylines print 'P. |
| Best1979; Fisher2001,Beran1998,Fisher1996,Lewis1995,Fisher1994,Fisher1993a,Fisher1992,Fisher1991,Fisher1991a,Fisher1990,Fisher1990a,Fisher1989a,Fisher1989b,Fisher1989,Fisher1987a,Best1986,Fisher1986c,Fisher1986,Fisher1986a,Fisher1986b,Diggle1985,Fisher1985a,Fisher1985b,Fisher1985,Fisher1984,Fisher1983,Fisher1983a,Fisher1982b,Fisher1982,Lewis1982,Best1981,Fisher1981,Fisher1981a,Fisher1978,Fisher1993,Fisher1987,Fisher1992a,Fisher1982a; Diggle1989,Diggle1985a | surname variants | `Fisher, N. | Fisher, N. I. | {F}isher, N. I.` | `Fisher, N. I.` | Same person (N. |
| Vuollo2018; Vuollo2016 | surname variants | `Holmstrom, L. | Holmstr{\"o}m, L.` | `Holmstr{\"o}m, L.` | Vuollo2018 byline prints 'Lasse Holmström'; Vuollo2016 already uses Holmstr{\"o}m. |
| Jona-Lasinio2020,Mastrantonio2019,Mastrantonio2016,Mastrantonio2016a,Mastrantonio2015,Mastrantonio2015a; Wang2015,Jona-Lasinio2012,Jona-Lasinio2018; JonaLasinio2019 | surname variants | `Jona Lasinio, G. | Jona-Lasinio, G. | {Jona Lasinio}, G.` | `Jona Lasinio, G.` | ORCID family name is 'Jona Lasinio' (Jona-Lasinio listed as another name); recent bylines (Mastrantonio2019, Jona-Lasinio2020, CircSpaceTime) print Jona Lasinio. |
| Markovic2015; Bukal2017 | surname variants | `Markovic, I. | Markovi{\'c}, I.` | `Markovi{\'c}, I.` | IEEE Xplore prints 'Ivan Marković' for both Markovic2015 and Bukal2017. |
| Genest2019; Leon2006 | surname variants | `Masse, J.-C. | Mass{\'e}, J.-C.` | `Mass{\'e}, J.-C.` | Leon2006 byline prints 'Jean-Claude Massé'. |
| Wilson2014; Wilson2010 | surname variants | `Pekalska, E. | P{\k{e}}kalska, E.` | `P{\k{e}}kalska, E.` | Wilson2010 byline prints 'Elżbieta Pękalska'. |
| Markovic2015; Bukal2017 | surname variants | `Petrovic, I. | Petrovi{\'c}, I.` | `Petrovi{\'c}, I.` | IEEE Xplore prints 'Ivan Petrović' for both Markovic2015 and Bukal2017. |
| Ameijeiras-Alonso2018; Ameijeiras-Alonso2019b,Oliveira2014,Oliveira2014a,Oliveira2013,Oliveira2012,Cuevas2006 | surname variants | `Rodr{\'i}guez Casal, A. | Rodr{\'i}guez-Casal, A.` | `Rodr{\'i}guez-Casal, A.` | His usual form is hyphenated (Ameijeiras-Alonso2019b on Project Euclid: 'Alberto Rodríguez-Casal'; Oliveira papers). |
| Barndorff-Nielsen1982 | accent | `Blaesild, P.` | `Bl{\ae}sild, P.` | Royal Society byline gives 'O. |
| Carta2008 | accent | `Ramirez, P.` | `Ram{\'i}rez, P.` | Byline prints 'José A. |
| Illes2013* | accent | `Boue, M.` | `Bou{\'e}, M.` | Byline prints 'M. |
| Jacimovic2017 | accent | `Jacimovic, V.` | `Ja{\'c}imovi{\'c}, V.` | Byline prints 'Vladimir Jaćimović, Aladin Crnkić' (both accents on c). |
| Martin1999* | accent | `Martin, M.` | `Mart{\'i}n, M.` | Byline prints 'M. |
| Martin1999* | accent | `Santabarbara, J. M.` | `Santab{\`a}rbara, J. M.` | Byline prints 'J.M. |
| MorenoChavez2018 | accent | `Moreno Chavez, G.` | `Moreno Ch{\'a}vez, G.` | Byline prints 'G. |
| MorenoChavez2018* | accent | `Rodriguez-Sedano, L. A.` | `Rodr{\'i}guez-Sedano, L. A.` | Byline prints 'L.A. |
| Sadys2015 | accent | `Sadys, M.` | `Sady{\'s}, M.` | Byline prints 'Magdalena Sadyś, Roy Kennedy, Carsten Ambelas Skjøth'. |
| Sadys2015 | accent | `Skjoth, C. A.` | `Skj{\o}th, C. A.` | Byline prints 'Carsten Ambelas Skjøth' (Ambelas is a middle name, so C. |
| Soderkvist1993 | accent | `Soderkvist, I.` | `S{\"o}derkvist, I.` | Byline prints 'Inge Söderkvist, Per-Åke Wedin'. |
| Vuollo2018 | accent | `Holmstrom, L.` | `Holmstr{\"o}m, L.` | Byline prints 'Ville Vuollo, Lasse Holmström'. |
| Ameijeiras-Alonso2019b* | middle initial | `Pereira, J. M.` | `Pereira, J. M. C.` | Project Euclid citation_author lists 'José M. |
| Barros2012* | middle initial | `Pereira, J.` | `Pereira, J. M. C.` | Byline prints 'Ana M.G. |
| Benali2017* | middle initial | `Pereira, J.` | `Pereira, J. M. C.` | Byline prints 'José M. |
| Best1979* | middle initial | `Best, D.` | `Best, D. J.` | Printed first page (JSTOR scan) reads 'By D. |
| Best1979* | middle initial | `Fisher, N.` | `Fisher, N. I.` | Printed first page (JSTOR scan) reads 'By D. |
| Borodavka2023 | middle initial | `Borodavka, J.` | `Borodavka, J. I.` | Byline (accepted version) prints 'Jaroslav I. |
| Dagpunar1990 | middle initial | `Dagpunar, J.` | `Dagpunar, J. S.` | T&F byline prints 'J. |
| Ducharme1985 | middle initial | `Romano, J.` | `Romano, J. P.` | Byline prints 'GILLES R. |
| Fisher1984* | middle initial | `Best, D.` | `Best, D. J.` | Byline prints 'N. |
| Fraser1988* | middle initial | `Fraser, D.` | `Fraser, D. A. S.` | Byline prints 'D.A.S. |
| Gamage2002 | middle initial | `Gamage, S. S.` | `Gamage, S. S. H. U.` | Byline prints 'Sahan S. |
| Huber1964 | middle initial | `Huber, P.` | `Huber, P. J.` | Project Euclid citation_author gives 'Peter J. |
| Leng2012 | middle initial | `Leng, K.` | `Leng, K.-D.` | Byline prints 'Kuang-dai Leng and Qiang Yang'; hyphenated given name written as K.-D. |
| Lo1987* | middle initial | `Lo, A.` | `Lo, A. Y.` | Project Euclid citation_author and zbMATH give 'Albert Y. |
| Lund2002 | middle initial | `Lund, U.` | `Lund, U. J.` | T&F byline prints 'Ulric J. |
| McClintock2018* | middle initial | `McClintock, B.` | `McClintock, B. T.` | Byline prints 'Brett T. |
| Morris1974* | middle initial | `Morris, J.` | `Morris, J. E.` | Byline prints 'J. |
| Selkirk1982 | middle initial | `Selkirk, K.` | `Selkirk, K. E.` | Byline prints 'K. |
| Soderkvist1993 | middle initial | `Wedin, P.` | `Wedin, P.-{\AA}.` | Byline prints 'Per-Åke Wedin'; hyphenated given name gives P.-Å. |
| Wang2012* | middle initial | `Wang, M.` | `Wang, M.-Z.` | Byline prints 'Min-zhen Wang, Kunio Shimizu'. |

## Same person written with different initials across entries (not errors by themselves)

Each entry must keep the exact way the author signs that paper: authors change how they sign over time (e.g., `Rao, J. S.` in the papers signed "J. S. Rao" and `Jammalamadaka, S. R.` in those signed "S. Rao Jammalamadaka"). The differences below are therefore not errors unless an entry differs from its own byline; the ones found to differ have been fixed above. They are listed only as candidates for a per-entry byline check.

- Inconsistent hyphenation of initials: `Chou, R. J.` / `Chou, R.-J.`; `Koo, J. Y.` / `Koo, J.-Y.`; `Siew, H. Y.` / `Siew, H.-Y.`.
- Full given name in some entries, initials in others: `Breidt, F. J.` / `Breidt, F. Jay`; `Cressie, N.` / `Cressie, Noel`; `Damon, J.` / `Damon, James`; `Landler, L.` / `Landler, Lukas`; `Larra{\~n}aga, P.` / `Larra{\~n}aga, Pedro`; `Malkemper, E. P.` / `Malkemper, E. Pascal`; `Ruxton, G. D.` / `Ruxton, Graeme D.`; `Wood, A. T. A.` / `Wood, Andrew T. A.`; `Yoon, Y.` / `Yoon, Youngjoo`.
- Middle initial dropped in some entries: `Bowman, A.` / `Bowman, A. W.`; `Dhillon, I.` / `Dhillon, I. S.`; `Dunson, D.` / `Dunson, D. B.`; `Fraser, D.` / `Fraser, D. A. S.`; `Gelfand, A.` / `Gelfand, A. E.`; `Kent, J.` / `Kent, J. T.`; `Kim, P.` / `Kim, P. T.`; `Laidlaw, D.` / `Laidlaw, D. H.`; `Lo, A.` / `Lo, A. Y.`; `Mardia, K.` / `Mardia, K. V.`; `McClintock, B.` / `McClintock, B. T.`; `Narcowich, F.` / `Narcowich, F. J.`; `Nordman, D.` / `Nordman, D. J.`; `Pereira, J.` / `Pereira, J. M.`; `Potgieter, C.` / `Potgieter, C. J.`; `Rothman, E.` / `Rothman, E. D.`; `Ruymgaart, F.` / `Ruymgaart, F. H.`; `Sarma, Y.` / `Sarma, Y. R.`; `Siegwart, R.` / `Siegwart, R. Y.`; `Snoek, C.` / `Snoek, C. G. M.`; `Walker, S.` / `Walker, S. G.`; `Ward, J.` / `Ward, J. D.`; `Wellner, J.` / `Wellner, J. A.`; `Wang, M.` / `Wang, M.-Z.`; `Wang, X.` / `Wang, X. M.`; `Li, L.` / `Li, L. N.`; `Zhao, L.` / `Zhao, L. C.`.
- Already listed above as errors: `Berens`, `Best`, `Fletcher`, `Gin{\'e}`, `Hussein`, `Jupp`, `Klemel{\"a}`, `Tiit`.

## Other field errors found on the way

Applied 2026-10-04: the title of Chikuse1993a ("concentrated matrix Langevin", per the volume's table of contents), the booktitle and series of Jupp1995 (booktitle "Multivariate Statistics and Matrices in Statistics", series "New Trends in Probability and Statistics", as in Farebrother1995), the booktitle of Chikuse1993a and Sarma1993, the title of Sanchez2012, the publisher of Jupp1995, the editor order of Kent2017 and Kent2017a, and `{\'C}esi{\'c}, J.` in Markovic2015. The rest are not applied.

- Chikuse1993a, Sarma1993: booktitle should read "Statistical Sciences and Data Analysis" (not "Science").
- Sanchez2012: the printed title ends "wind directions".
- Okumura1997: zbMATH gives the publisher as Gordon and Breach, Langhorne, PA, not Amsterdam.
- Jupp1995: the publisher "VSR" should be VSP.
- Kent2017, Kent2017a: the title page orders the editors McMahon, Guo, Leve, Sims.
- Karmaker2016: the Concordia record lists an MSc thesis, but the bib entry is `@phdthesis`.
- Jensen1959: the institution should be Geodaetisk Institut (Meddelelse No. 38, Copenhagen, 1959).
- Barndorff-Nielsen1982: the byline prints "O. Barndorff-Nielsen"; the bib has O. E.
- Markovic2015: `Cesic, J.` is printed "Josip {\'C}esi{\'c}", so it should be `{\'C}esi{\'c}, J.`.
- Peker2015: `Peker, K. {\"O}zg{\"u}r` spells out a given name where the bib uses initials elsewhere (`Peker, K. {\"O}.`).
- Mardia1977 (needs the printed Bull. ISI 47 version): the archived DTIC report's title page reads "R. Edwards, K. V. Mardia and M. L. Puri"; the bib has Mardia, Edwards, Puri, and Crossref has Puri, Mardia, Edwards (from the DTIC cover sheet).
- Farebrother1995: the proceedings name is in `subtitle` (the paper's subtitle) instead of `booksubtitle`.
- Mardia1980: pages 109--140 are those of the whole discussion paper, not of Mardia's contribution.
- Craig1988 (unverified): the Mathematics Genealogy Project gives the thesis as "Time series of angles", 1989; the bib has "Time Series Analysis for Directional Data", 1988.

## Withdrawn

- RamabhadraSarma2011: the byline prints "Ramabhadra Sarma" (given name Ramabhadra), so `Sarma, R.` is faithful.

- Zuo2000: the author order Zuo, Serfling in the bib is correct (Project Euclid PDF byline); Crossref has it reversed.

- Pewsey2003: `Pewsey, A. R.` is correct; Dialnet confirms the middle initial R.

## Errors in external metadata (not in the bib)

- Crossref lists Breckling (1989) as editor of his own monograph.
- Crossref splits "Evarist Gine M." as family name "Gine M." (Dudley1975).
- Crossref and Cambridge Core write "Devore" for Ronald A. DeVore.
- zbMATH indexes Sklar (1959) as "Sklar, M." (from "Monsieur").
