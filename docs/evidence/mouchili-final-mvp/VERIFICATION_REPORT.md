# JME — Final Verification Report

## Verdict

**PASS — all six requested deliverables are present, generated from the frozen official MVP, and independently cross-checked.**

- Repository: `https://github.com/Dropineth/jme`
- Requested branch: `main`; execution state: detached HEAD
- Commit: `1215c44b5ea8dec04b68338c6370d2729e4fc65f`
- Tree: `1399a2bd6f917426a829abf4c2049288425d9690`
- Contract: `0.1.0`; release: `0.2-candidate`
- Public seed: `42`; fixed scenario: `s-ae8492171d53434bb88139b9`
- Environment: Python `3.12.12`, `Linux-6.18.62-x86_64-with-glibc2.36`

The independent read-only audit recomputed the scenario selection, live policy outputs, leaderboard summaries, weight intent, invalid rejection, and music command/receipt. It returned **PASS 6/6** with no mandatory correction. Its three documentation concerns are addressed below: detached-HEAD provenance is explicit, canonical report hashing is explained, and initial failed logs are separated from authoritative final logs.

## 1. Commands and actual exit status

Executed from the verified frozen checkout:

```bash
git rev-parse HEAD
python -m unittest discover -s tests -v
python -m swarmbench.team_smoke --out dist-team
python -m swarmbench.release --out dist
cd dist-team && sha256sum -c SHA256SUMS
```

| Command / control | Result | Exit |
|---|---|---:|
| `git rev-parse HEAD` | exact authoritative SHA | 0 |
| Full unit test discovery | **Ran 63 tests — OK** | 0 |
| `team_smoke` | **6/6**, UDP **13/13**, Validator 72 cases | 0 |
| `release` | **144 public cases**, **432 policy evaluations** | 0 |
| `dist-team/SHA256SUMS` | all files OK | 0 |
| Final `reproduce.py` | `status=PASS` | 0 |
| Root source checksum verification | all OK | 0 |
| Tracked worktree diff | no tracked difference | 0 |
| Tracked index diff | no tracked difference | 0 |

Authoritative records:

- `logs/verified_git_exit_codes.txt`
- `logs/tests_verified_git.txt`
- `logs/team_smoke_verified_git.txt`
- `logs/release_verified_git.txt`
- `logs/team_checksums_verified_git.txt`
- `logs/reproduction_check.txt`
- `logs/reproduction_exit.txt`
- `logs/source_integrity_exit_codes.txt`

The release reports `reproducible_P_F_A_and_rows=true`. Runtime and traced memory remain host-specific.

## 2. Six requested deliverables

| # | Deliverable | Status | Verification |
|---|---|---|---|
| 1 | Fixed public scenario | **PASS** | `build(42)[0]` and official `dist/example_request.json` match `fixed_public_scenario.json`; scenario ID and all request fields match. |
| 2 | Local-only versus collaborative | **PASS** | Live official `step()` outputs match the corresponding official Validator rows for all three policies. |
| 3 | Normalized music JSON | **PASS — interface/mock scope** | Official `validate_command` passes; deterministic regeneration matches; official `verify_receipt` returns `INTERFACE_PASS` / `DUCK` / `MOCK_ONLY`. |
| 4 | Validator leaderboard | **PASS** | Every summary field, score, component, domain aggregate, and row count matches official `dist/results.json`. |
| 5 | Incentive and invalid rejection | **PASS** | Official `prepare(report, SHA)` recomputes the allocation; official expired fixture rejects `obs-0` for `freshness`. |
| 6 | Offline backup and reproduction | **PASS** | Offline `dist` and `dist-team` checksums pass; local browser replay works with external requests blocked; logs, source identity, commands, and a mirror-specific final manifest are included. The two screenshots remain in the final submission ZIP. |

## 3. Official measured results

### Fixed case

| Policy | p_blocked | Uncertainty | Audio | Accepted peers | Brier |
|---|---:|---:|---|---:|---:|
| `local_only` | 0.4552 | 0.9104 | DUCK | 0 | 0.29680703999999997 |
| `basic_fusion` | 0.757225 | 0.48555 | DUCK | 3 | 0.05893970062499998 |
| `uncertainty_fusion` | 0.97157391 | 0.05685218 | DUCK | 3 | 0.0008080425926880977 |

The local baseline has no peer observations; fusion policies receive the same eligible peers. All three policies output `DUCK` on this case. The improvement claim is limited to this public synthetic case and its measured prediction/Brier outputs.

### Leaderboard — seed 42, 72 cases

| Policy | Score | P | F | A | E |
|---|---:|---:|---:|---:|---:|
| `local_only` | 0.631393517 | 0.8215393480555555 | 0 | 0.7638888888888888 | 1.0 |
| `basic_fusion` | 0.7592649377542761 | 0.8784589989500848 | 0.2870809082525241 | 0.9305555555555556 | 1.0 |
| `uncertainty_fusion` | 0.8202047351143091 | 0.9168221839015789 | 0.4805701128813772 | 0.9166666666666666 | 1.0 |

### Incentive

- `status=DRY_RUN_POSITIVE`
- `reference=basic_fusion`
- positive candidate: `uncertainty_fusion`
- raw reward: `0.060939797360032966`
- fixture UID: `103`; normalized weight: `1.0`
- `submit=false`; `chain_admission=BLOCKED`; `mode=OFFLINE_FIXTURE_ONLY`

`report_sha256=511116…` is the official canonical-JSON hash used by `weight_intent.py`. It is not the raw byte SHA-256 of `offline/dist/results.json`, which is `73efc122d5f091d59792cc14887f5cdc83eda77041897e91ebb715c127ad5359`.

### Invalid observation

The executed fixture is `fixture('vehicle', 'expired')`. For `obs-0`, `valid_until_ms=5000` equals scenario `timestamp_ms=5000`; the observation is therefore not fresh. Official exchange records `ingress_reasons={'candidate': 1, 'freshness': 1}`, accepts one of two observations, and omits `obs-0` from the normalized request. This is observation-level rejection, not whole-run disqualification.

## 4. Fifteen-point verification protocol

| # | Check | Status | Evidence / note |
|---|---|---|---|
| 1 | Commit check | **PASS** | HEAD, tree, release manifest, generated artifacts, and weight intent bind to the authoritative SHA. |
| 2 | Repository-instruction check | **PASS** | Frozen `AGENTS.md`, README, contract, interface, release, team-closure, and implementation files were read before artifact generation. |
| 3 | Test check | **PASS** | 63 tests discovered and passed; complete output retained. |
| 4 | Smoke check | **PASS** | 6/6 integration cases; smoke evidence retained in `offline/dist-team/`. |
| 5 | Checksum check | **PASS** | Official `dist-team/SHA256SUMS` and both offline checksum manifests pass. |
| 6 | Scenario reproducibility | **PASS** | First `build(42)` case regenerates with identical deterministic fields and matches official example request. |
| 7 | Policy fairness | **PASS** | Same underlying case; isolated policy has no peers exactly as in the official Validator; fusion policies share eligible peers. |
| 8 | JSON compatibility | **PASS** | Official schema validation and official mock consumer executed; real model/PCM explicitly not claimed. |
| 9 | Leaderboard provenance | **PASS** | Generated from frozen `dist/results.json`; 72 cases, seed 42, full rows retained offline. |
| 10 | Incentive consistency | **PASS** | Official `weight_intent.prepare` recomputation matches delivered allocation. |
| 11 | Invalid rejection | **PASS** | Actual expired fixture, actual `freshness` reason, actual removal from normalized request. |
| 12 | Offline operation | **PASS** | Loopback-only replay, external requests blocked, 72 scenarios and three policies checked, zero console errors; two screenshots retained in the final submission ZIP and omitted from this text-only mirror. |
| 13 | Version hygiene | **PASS** | No independent v0.2/v0.2.1 metric substituted. Official suite label `v0.2-public` is upstream terminology at the frozen commit. |
| 14 | Evidence hygiene | **PASS** | Software execution, synthetic inputs, leader-reported CI, mock interface, and blocked hardware/chain scopes are explicitly separated. |
| 15 | Final integrity | **PASS** | Root `SHA256SUMS` covers the final package files and passes `sha256sum -c`; tracked source diffs are empty. |

## 5. Offline and source-integrity evidence

Offline manifests:

```bash
cd offline/dist && sha256sum -c SHA256SUMS
cd ../dist-team && sha256sum -c SHA256SUMS
```

Both passed. Offline `dist/results.json` is byte-identical to the verified checkout's official `dist/results.json`.

The browser was served from `127.0.0.1`; `file://` was not used because browser fetch restrictions block that path. This is a serving constraint, not a demo defect. Network routing permitted only local/embedded browser resources and aborted external requests. `logs/browser_console.txt` records zero errors and zero warnings.

Two normal Git clone attempts failed during TLS handshake. The fallback downloaded the exact public codeload archive and public commit metadata, then reconstructed the Git object metadata needed by `team_smoke`. Rebuilt tree and commit IDs match exactly. No tracked source was modified. Details and archive hash are in `checkout_provenance.json`.

## 6. Negative result and retained history

The initial archive-only run did **not** produce valid final release provenance:

- `team_smoke` failed because the source archive had no `.git`, so `git rev-parse HEAD` could not run.
- Its release output was labelled `unversioned`.
- Its checksum command could not find the expected smoke manifest.

Those unsuffixed logs remain for transparency. They are not used for any final metric or claim. All final claims come from the successful verified-Git rerun and final evidence regeneration.

## 7. Remaining limitations

- Real music model adapter: **BLOCKED**; actual model execution: **false**.
- PCM generated: **false**; physical board/audio: **BLOCKED**.
- Live chain/Testnet/emissions: **BLOCKED / not connected**.
- Physical vehicle/UAV/robot operation: **NOT_ADMITTED**; no hardware results.
- Real radio, localization, RF robustness, physical safety, production readiness: **unverified**.
- No private holdout is included in this official evidence.
- CI success is leader-reported unless independently queried; this report relies on recorded local execution instead.

## 8. Handoff

Use `TEAM_HANDOFF.md` for the 25–50 second and 70–90 second demo scripts. Use `README.md` for offline replay and full reproduction. Use `SHA256SUMS` to verify the final package before submission.
