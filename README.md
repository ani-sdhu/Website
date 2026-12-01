# Anitesh Sandhu: academic website

A small multi-page site: a home page plus one page each for research, projects,
teaching, education, industry, and contact. Every page shares a power-line
drawing across the top and a colour-coded menu; hovering a menu item sends a
pulse of that colour along the lines.

It is plain HTML and CSS with a small script. There is no framework, and the
pages read fine with JavaScript turned off.

## Files

| File | What it is |
| --- | --- |
| `index.html`, `research.html`, ... | The pages. These are generated; edit `tools/build_pages.py` instead. |
| `tools/build_pages.py` | All page text and the shared header, menu, and footer. |
| `assets/css/style.css` | Layout, colours, and the type scale (documented at the top). |
| `assets/js/site.js` | Power line, theme switch, and the optional R console. |
| `assets/fonts/` | Hubot Sans (SIL Open Font License) and Nimbus Sans (GPL), with licences. |
| `assets/img/headshot.jpg` | Portrait. |
| `assets/img/og.png` | Image shown when the link is shared. |
| `cv/sandhu_cv.tex` | CV source (LaTeX). Edit this, then rebuild the PDF. |
| `files/cv.pdf` | The CV the site links to. Generated from `cv/sandhu_cv.tex`. |
| `tools/build_cv.sh` | Compiles the CV and copies it to `files/cv.pdf`. |

## Editing

Change the text in `tools/build_pages.py`, then rebuild the pages:

```bash
python3 tools/build_pages.py
```

## Updating the CV

Edit `cv/sandhu_cv.tex`, then rebuild the PDF the site links to (needs a LaTeX
install with pdflatex, or compile on Overleaf and copy the PDF to `files/cv.pdf`):

```bash
bash tools/build_cv.sh
```

## Previewing locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.


## Publishing on GitHub Pages

1. Merge this branch into `main`.
2. In the repository, open Settings, then Pages.
3. Under "Build and deployment," choose "Deploy from a branch," pick `main` and `/ (root)`, and save.

## The R console

"R console" in the navigation bar opens a small console. Each section is an
object: `research()`, `View(methods)`, `ls()`, `help()`, `theme()`, `clear()`,
`q()`. It is an extra; nothing on the site depends on it.

## Link previews and a custom domain

The page sets Open Graph tags so a pasted link shows a card with
`assets/img/og.png`. They assume the site is published at
`https://ani-sdhu.github.io/Website/`. If you move it to a custom domain, update
the four addresses that start with that URL in the `<head>` of `index.html`.

To use a custom domain: buy the domain, add a `CNAME` record pointing to
`ani-sdhu.github.io`, then enter the domain under Settings, Pages, Custom domain
and tick "Enforce HTTPS".
