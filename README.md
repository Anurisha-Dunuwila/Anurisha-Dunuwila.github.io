# Anurisha Dunuwila: personal website

A static, single-page academic site served by GitHub Pages: one scrolling page with a fixed navigation bar on
the left. `index.html` is generated: edit the content, then rebuild.

| File | What it holds |
| --- | --- |
| `src/content.py` | All text and the section order: about, news, education, certifications, experience, research, publications, portfolio, awards, volunteering, expertise & skills |
| `src/build.py` | The page template; writes `index.html` |
| `src/scholar.py` | Pulls the publication list from Google Scholar into `data/scholar.json` |
| `assets/css/site.css` | The stylesheet (Virginia Tech maroon and orange) |
| `assets/js/site.js` | Mobile navigation, research-focus tags, portfolio filters, image viewer |
| `assets/img/` | Photos and figures; organisation logos are in `assets/img/logos/` |

```sh
python src/build.py            # rebuild the page
python src/build.py --serve    # rebuild on every change and serve at http://localhost:8000
python src/scholar.py          # refresh publications from Google Scholar, then rebuild
```

Images still to come use `assets/img/placeholder.svg`: replace the file name in `src/content.py` with the
real photo. The research-focus tags in the About section link to the research projects that list the same
tag; the build warns if a tag is misspelled or unused.

Python 3.8 or newer, standard library only. The *Update publications* workflow in
`.github/workflows/` refreshes the publication list from Google Scholar every Monday.
