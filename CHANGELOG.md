# Changelog

All notable changes to this project are documented here.

## [0.2.0] — 2026-05-28

### Data validation and correction
- Comprehensive question-by-question audit of survey coding against the source form
- **Fixed** two categorical-coding errors in the survey schema:
  - `predictability` (Q5.2): corrected option codes (تا حدی 4→3, تقریباً خوب added as 4)
  - `work_type` (Q1.4): corrected conceptual mapping (part-time classification) and a key-spacing bug
- All three models re-estimated on the corrected data (primary n = 444)
- Results reproduced in Python and R with four-decimal agreement (M1, M2, M3)
- Honest three-level reporting: perceived justice significant in broad/strict samples, marginal (p=0.057) in primary
- See `docs/schema_fix_changelog.md` for the full record

### Verification status
- All 422 unit tests pass
- Three-engine triangulation: max spread 0.0007
- Python vs R: exact match on M2 (binary), four-decimal match on M1/M3 (ordered)

## [0.1.0] — earlier

Initial release: Article 1 replication package.

---

## Upcoming
### [0.3.0] — Planned
- Agent-based model code (Article 2)
- Policy simulation outputs
