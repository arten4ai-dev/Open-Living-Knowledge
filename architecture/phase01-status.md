# Phase 01 — prototype status

8 KU are drafts; source candidates are registered but claim-level independent review remains pending. No status promotion. Preview builds include drafts with conspicuous labels. Production builds exclude all unapproved KU. Pages deployment is manual from main only; enable GitHub Pages Actions source before running.

Local commands (Python 3.12):

```sh
pip install -r requirements.txt
python -m pytest -q
python scripts/build_knowledge.py --preview
python scripts/search_index.py --preview
sphinx-build -W --keep-going -b html site site/_build/preview
python -m http.server 8000 --directory site/_build/preview
```

CI preview artifact is intended for inspection. Browser tests for Japanese partial search, math rendering and mobile layout remain required. External link and claim verification remain manual. Direct dependency pins are provisional; transitive lock not yet created. Phase 01 is not complete until verification, user review and approved deployment succeed.

## Maintainer feedback: beginner accessibility

All eight drafts revised to introduce technical terms in plain Japanese and expose concrete substitutions in worked examples. Editorial policy and four templates updated. Human review of revised text and independent claim verification remain pending.
