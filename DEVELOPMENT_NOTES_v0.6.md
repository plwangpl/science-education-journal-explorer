# v0.6 change log / 2026-12-25

- Original 15 IDs maintained; 20 new IDs added. Catalog counts: 12 core, 8 disciplinary, 4 STEM/math, 4 environment, 3 informal, 3 technology, 1 teacher.
- Chinese default, compact overview, new discipline category, Scopus filter, print/electronic ISSNs, category labels and searchable cross-field tags.
- Retained C&E primary ISSN 0360-1315, fallback 1873-782X. Existing successfully synchronized datasets are deliberately excluded from the patch.
- Separate public-source links for JIF, JCR rank, CiteScore, CiteScore rank, SCImago and indexing. 2025 values only, missing data shown as unverified.
- Prior v0.5.1 records were retained where not superseded. Some publicly reported values are secondary-source observations rather than official database verification. Empty JCR fields are not evidence of non-indexing. Direct official JCR/Scopus account access was not available.
- New journals do not display demo statistics while awaiting synchronization. Ten-year comparisons require sufficient real data.
- Workflow allows optional journal ID, times out after 150 minutes, static catalog count changed to 35, retains touch .nojekyll fix. Failed queries do not replace old file; fallback and severe-loss checks added.
- 8 updater unit tests, catalog/ISSN/source/seed checks, Node syntax and VM-based catalog/detail logic checks passed. Actual browser render and live Crossref/GitHub integration need verification; Chromium binary was missing in the development environment.
