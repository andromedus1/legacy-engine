---
id: bug-pulp-4-api-migration
created: 2026-12-22
updated: 2026-12-22
tags: [advisory, sideboard, infra]
---

# Sideboard ILP uses PuLP APIs removed in PuLP 4

CI on Python 3.13 installed PuLP 4 (the dependency was unpinned at `pulp>=2.8`) and 28
sideboard ILP tests failed: `LpVariable.__init__() got an unexpected keyword argument 'name'`
and `module 'pulp' has no attribute 'PULP_CBC_CMD'` (`src/legacy_engine/advisory/sideboard.py`,
around line 2467). Found 2026-12-22 on PR #94, which changed no solver code.

The dependency is now capped at `pulp<4` so CI and installs stay on the API the code uses.
Migrate `sideboard.py` to the PuLP 4 API, remove the cap, and drop the PuLP deprecation
filters in `pyproject.toml`'s pytest configuration.
