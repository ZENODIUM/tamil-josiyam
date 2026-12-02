# Third-party material

The app's own code is MIT licensed (see LICENSE). These parts come from others and keep their licences.

| What | Where in this repo | Licence |
|---|---|---|
| Catamaran font (web pages) | `static/fonts/catamaran-*.woff2` | SIL Open Font License 1.1, `static/fonts/OFL-Catamaran.txt` |
| Noto Serif Tamil font (web pages) | `static/fonts/noto-serif-tamil-*.woff2` | SIL Open Font License 1.1, `static/fonts/OFL-NotoSerifTamil.txt` |
| Noto Sans and Noto Sans Tamil (PDF reports) | `tamil_josiyam/ui/assets/fonts/` | SIL Open Font License 1.1, `OFL-NotoSans.txt`, `OFL-NotoSansTamil.txt` in that folder. `JosiyamReport-*.ttf` is a merge of the two made by `scripts/build_pdf_fonts.py`, under the same licence. |
| Animal pictures for yoni | `tamil_josiyam/ui/assets/animals/` | 13 from game-icons.net, CC BY 3.0, authors listed in `CREDITS.md` there. The mongoose is drawn for this app. |
| Place names and time zones | `tamil_josiyam/data/places.tsv.gz` | GeoNames (https://www.geonames.org/), CC BY 4.0 |
| Planet positions | `de421.bsp`, downloaded on first run, not in the repo | NASA JPL DE421, public domain |
| Brihat Jataka text used for traits and livelihood | quoted and summarised in `tamil_josiyam/data/brihat_jataka.py` | tr. N. Chidambaram Aiyar, Madras 1905, public domain |

Python packages listed in `requirements.txt` are installed separately and keep their own licences.
