# GitHub evidence mirror

This branch adds Mouchili's final evidence under `docs/evidence/mouchili-final-mvp/` without changing any MVP source, contract, scoring, or release file.

The mirror is based exactly on commit `1215c44b5ea8dec04b68338c6370d2729e4fc65f` and targets the `release/ideathon-20261213` branch, not the advancing `main` branch.

All textual artifacts are preserved directly. The executable offline assets are stored as `offline_assets.tar.gz.base64`; run `python restore_offline.py` to verify and restore them. The two PNG screenshots are intentionally omitted because the available GitHub text-write channel cannot guarantee binary integrity. They remain in Mouchili's final submission ZIP. The root `SHA256SUMS` is regenerated for this mirror and covers every directly stored file except the manifest itself. Restored offline files are verified by their own nested manifests.

No evidence values, scoring results, scenario outputs, incentive outputs, music commands, or rejection results are changed.
