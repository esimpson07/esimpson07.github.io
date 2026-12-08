# CHM 129 Study Lab

A static study site for CHM 12901 (General Chemistry with a Biological Focus), Fall 2026, built from the lecture-by-lecture topic checklist (Lectures 1–39).

**Live:** https://esimpson07.github.io/

## What it does
- **Practice:** pick lectures and question types. Every answer gets instant feedback and an explanation.
- **Problem generators:** 34 calculation types (pH, buffers, half-life, ICE tables, ΔG, stoichiometry and more) with fresh numbers each time.
- **Weak spots:** a mastery score for every checklist item, weighted toward recent answers, plus your own "shaky / not yet / got it" ratings. One click drills the weakest topics.
- **Review queue:** missed or "not sure" questions come back after 0, 1, 3, 7 and 14 days.
- **Practice tests:** timed, with no feedback until you submit. Section A is MC/TF (2 pts each) and Section B is calculations (10 pts each). Results are broken down by lecture.
- **Checklist, browse/search and formulas.**

Progress is stored in the browser (localStorage). Use Export/Import on the home page to move it between devices.

## Files
- `index.html`, `css/`, `js/`: the site (no build step)
- `data/bank.json`: 566 audited questions; `data/checklist.json`: 310 checklist items
- `bank-src/`: Python source for the question bank. Numeric answers are computed in code. Run `python3 bank-src/build.py && python3 bank-src/verify.py` to rebuild and audit (coverage, duplicates, answer-length bias).
