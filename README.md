# COMP30760 exam notes

Searchable open-book notes for COMP30760 Data Science in Python: a jump table from exam wording to recipes, pandas, plotting, modelling, text mining, a worked sample exam and an errors lookup.

**Live site:** https://keelanmurphy11.github.io/DataScienceInPythonNotes/

Unofficial student notes written from the lecture slides and lab notebooks. If anything here disagrees with the course material or the exam instructions, the course material wins.

## Edit and rebuild

The page is generated from `notes.md`.

```bash
pip install markdown pygments
python src/build.py      # rewrites index.html
```

Then commit and push; GitHub Pages republishes `index.html` from `main`.

## Files

- `notes.md`: the notes (Markdown)
- `src/build.py`: Markdown to a single self-contained `index.html`
- `src/style.css`, `src/app.js`: styling, search, contents rail
- `index.html`: the built site
