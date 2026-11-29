# ENG1011 Study Notes

Unofficial student notes for ENG1011 Engineering Methods, organised by week.
Each week has the optional workshop and practice questions reworded, with redrawn diagrams,
step-by-step solutions revealed one at a time, and final answers checked against the unit's sheets.

Unofficial student notes. Not affiliated with or endorsed by Monash University.

Live site: https://strngebby.github.io/eng1011-study-notes/

## Run it locally

The page is one self-contained HTML file built by plain Python (no packages to install).

```bash
python3 src/build.py
```

That writes `eng1011-study.html`. Open it in a browser, or serve the folder:

```bash
python3 -m http.server 8765
```

Pushing to `main` rebuilds and deploys the site through GitHub Actions (`.github/workflows/deploy.yml`).

## How the site is organised

```
src/build.py          joins every week into one page (runs each week's checks first)
src/layout.py         generates src/template.html: top bar, week sidebar, home cards, search
src/components.css    cards, steps, formula chips and diagram styles
src/week1.json        Week 1 questions and the main formula registry
src/notes.py          each week's Introduction and explanation, plus the home-page intro
src/videos.py         YouTube videos for a week's explanation (click to load, never downloaded)
src/answers.py        reads the numbers out of each practice answer for the "Try it" answer boxes;
                      add a question to NONE if its answer is words, not numbers
src/formulas_extra.py formulas shared from Week 3 on (moments, distributed loads, supports)
src/wN.py             one module per week: new formulas F, questions Q, and check()
src/w3x.py, w4x.py  extra practice sheets for Weeks 3 and 4, with step explanations beside each step
src/svg.py            small SVG drawing helpers (members, forces, supports, springs, pulleys, dimensions)
src/common.py         g = 9.8, trig in degrees, a small linear solver, number formatting
src/B_helpers.py      shear force and bending moment diagram helper (Weeks 8–9)
tools/                figure previews and PDF helpers used while writing
```

Every question has a source tag, a title, the question in my own words, an optional diagram,
numbered steps with formula IDs (the chips link to the Formula references page), the answer and a check line.
Every number in the steps is computed in Python, and `check()` asserts it against the sheet.

## Adding or finishing a week

1. Write `src/wN.py` following `src/w2.py`: `F` (new formulas with a source), `Q` and `check()`.
2. Run `python3 src/build.py --weeks N --out /tmp/preview.html` until the checks pass, and look at the preview.
3. Add `N` to `PUBLISH` at the top of `src/build.py`, then commit and push.

## Editing a week's explanation

Edit that week's entry in `src/notes.py`: an intro paragraph, the outcomes, and sections of
`(heading, text, [formula IDs], source)`. In the text, a line starting `- ` is a bullet and a line
starting `> ` is a formula line. Every section names the pre-workshop slide video it is based on.

## Changing the layout

Edit `src/layout.py` (or `src/components.css`), run `python3 src/layout.py`, then `python3 src/build.py`.

## Content rules

- Only the optional workshop and practice questions. No quizzes, tests, project work or their solutions.
- Same numbers as the sheets; never change an answer. A suspected error is noted in the question's check line.
- No unit PDFs, slides, images or scans in the repository. Diagrams are redrawn as SVG.
- No personal details in files or commits.
