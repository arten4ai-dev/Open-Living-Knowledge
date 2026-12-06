# Phase 01 — prototype status

8 KU are drafts; AI-led mathematical review and external source excerpt checks are recorded in [phase01-academic-review.md](phase01-academic-review.md). Independent human review remains pending. No status promotion. Preview builds include drafts with conspicuous labels. Production builds exclude all unapproved KU. Pages deployment is manual from main only; enable GitHub Pages Actions source before running.

Local commands (Python 3.12):

```sh
pip install -r requirements.txt
python -m pytest -q
python scripts/build_knowledge.py --preview
python scripts/search_index.py --preview
sphinx-build -W --keep-going -b html site site/_build/preview
python -m http.server 8000 --directory site/_build/preview
```

CI preview artifact is intended for inspection. Maintainer reported no problems after viewing the revised browser preview on 2026-12-06; detailed test cases and the post-academic-review build remain to be checked. External link and claim verification remain manual. Direct dependency pins are provisional; transitive lock not yet created. Phase 01 is not complete until verification, user review and approved deployment succeed.

## Maintainer feedback: beginner accessibility

All eight drafts revised to introduce technical terms in plain Japanese and expose concrete substitutions in worked examples. Editorial policy and four templates updated. Human review of revised text and independent claim verification remain pending.

## Academic review

All 8 KU mathematically checked by AI with external references, with conditions clarified; original candidate books remain unverified. Source_check and editorial_review remain pending under the independent-review boundary. New numerical regression tests added; CI evidence must be checked. No publication promotion.
