# JME — Final Frozen MVP Evidence

**Status: PASS — 6/6 requested deliverables generated and independently checked.**

This package records an **offline software replay** of the official JME MVP. It uses public synthetic scenarios and a synthetic host fixture. It is not evidence of live hardware, real radio, vehicle/UAV/robot control, an operating Bittensor subnet, real chain emissions, PCM audio, or a running music model.

## 1. Authoritative identity

| Field | Value |
|---|---|
| Repository | `https://github.com/Dropineth/jme` |
| Requested branch | `main` |
| Checkout state | detached HEAD |
| Commit | `1215c44b5ea8dec04b68338c6370d2729e4fc65f` |
| Tree | `1399a2bd6f917426a829abf4c2049288425d9690` |
| Release | `0.2-candidate` |
| Active wire/scoring contract | `0.1.0` |
| Public scenario seed | `42` |
| Fixed scenario | `s-ae8492171d53434bb88139b9` |
| Python used | `3.12.12` |
| Platform used | `Linux-6.18.62-x86_64-with-glibc2.36` |

The frozen score is unchanged:

```text
S_i = 0.40 P_i + 0.25 F_i + 0.20 A_i + 0.15 E_i
```

All official figures in this package come from that commit. No result from Mouchili's independent SwarmBench v0.2/v0.2.1 work is substituted for an official MVP result. The suite name `v0.2-public` inside official JSON is the upstream repository's own label at this commit.

## 2. Offline replay — no internet required

From the extracted evidence directory:

```bash
cd JME_Final_MVP_Evidence
python restore_offline.py
sha256sum -c SHA256SUMS

cd offline/dist
sha256sum -c SHA256SUMS
cd ../dist-team
sha256sum -c SHA256SUMS
```

To view the generated demonstration, use a loopback-only local server rather than `file://`:

```bash
cd JME_Final_MVP_Evidence/offline/dist
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/index.html`. Stop the server with Ctrl+C. The page and its JSON inputs are contained in `offline/dist/`; no internet service is needed.

Two reference screenshots of the verified offline replay are distributed with Mouchili's final submission ZIP. They are omitted from this GitHub text-only evidence mirror to avoid binary-transfer corruption. All executable offline assets are preserved in `offline_assets.tar.gz.base64` and restored by `restore_offline.py`, which verifies the archive and both nested checksum manifests. Generated JSON, logs, and textual evidence are included directly. The root `SHA256SUMS` was regenerated specifically for this mirror.

Browser verification covered the generated scenario/policy controls, all 72 public scenarios, the three policies, and recorded zero console errors. External requests were blocked during the check.

## 3. Full reproduction from the authoritative source

The normal reproduction path is Lee's detached-checkout procedure:

```bash
git clone https://github.com/Dropineth/jme.git
cd jme
git checkout --detach 1215c44b5ea8dec04b68338c6370d2729e4fc65f
git rev-parse HEAD

python -m unittest discover -s tests -v
python -m swarmbench.team_smoke --out dist-team
python -m swarmbench.release --out dist

cd dist-team
sha256sum -c SHA256SUMS
cd ..
```

`git rev-parse HEAD` must print exactly:

```text
1215c44b5ea8dec04b68338c6370d2729e4fc65f
```

Regenerate the six evidence groups without changing the repository:

```bash
python /path/to/JME_Final_MVP_Evidence/reproduce.py \
  --repo "$PWD" \
  --out /path/to/regenerated-evidence
```

The script refuses to run if the HEAD or tree differs. It selects the first shuffled public case returned by `swarmbench.v2.build(42)`, not a case selected by score. It also checks the selected request against official `dist/example_request.json`, checks release provenance, and calls the official policy, music, incentive, and rejection implementations.

For deterministic comparisons, ignore only host measurements such as `host_round_ms`, latency, and traced memory. Do not ignore scenario, prediction, score, allocation, command ID, or rejection differences.

### Music bridge regeneration and official consumer check

Run from the frozen repository root:

```bash
EVIDENCE=/path/to/JME_Final_MVP_Evidence

python -m swarmbench.music_bridge prepare \
  "$EVIDENCE/fixed_public_scenario.json" \
  "$EVIDENCE/music_bridge_cues.json" \
  --now-ms 5000

python -m swarmbench.music_bridge verify \
  "$EVIDENCE/music_bridge_context.json" \
  "$EVIDENCE/music_bridge_mock_receipt.json" \
  --now-ms 5000
```

The prepare command regenerates the delivered command, including command ID `ff0281dcc38c1303a2e4ea4f6bd839c66a42ec385f6c8ac9bf42cdad72348865`. Verification returns `INTERFACE_PASS`, `applied_policy=DUCK`, and `engine_evidence=MOCK_ONLY`.

## 4. Deliverable map

| Requested deliverable | Files | Status |
|---|---|---|
| 1. Fixed public scenario | `fixed_public_scenario.json`, `scenario_provenance.json` | PASS |
| 2. Local-only versus collaborative | `local_vs_collaborative.json` | PASS |
| 3. Normalized music context | `music_bridge_context.json`, `music_bridge_cues.json`, `music_bridge_mock_receipt.json`, `music_bridge_verification.json` | PASS — interface/mock only |
| 4. Official Validator leaderboard | `validator_leaderboard.json`, full rows in `offline/dist/results.json` | PASS |
| 5. Incentive and invalid rejection | `incentive_and_rejection.json` | PASS — offline fixture only |
| 6. Offline backup | `offline/`, `logs/`, screenshots, `reproduce.py`, `SHA256SUMS` | PASS |

Additional handoff and audit documents:

- `TEAM_HANDOFF.md`: demo sequence and exact notes for Lee, Jiajia, and Yanru.
- `VERIFICATION_REPORT.md`: commands, exit codes, six-deliverable status, and all 15 checks.
- `checkout_provenance.json`: source-acquisition and Git-integrity record.

## 5. Official results to present

### Fixed public case — seed 42

The selected vehicle case has `local_visible=false`, an available peer link, three synthetic peer observations, target region `ahead`, and timestamp `5000` ms. Public synthetic truth is `blocked=1`, `audio_policy=DUCK`.

| Policy | p_blocked | Uncertainty | Audio | Accepted peers | Brier |
|---|---:|---:|---:|---:|---:|
| `local_only` | 0.4552 | 0.9104 | DUCK | 0 | 0.29680703999999997 |
| `basic_fusion` | 0.757225 | 0.48555 | DUCK | 3 | 0.05893970062499998 |
| `uncertainty_fusion` | 0.97157391 | 0.05685218 | DUCK | 3 | 0.0008080425926880977 |

The isolated baseline receives no peers, matching the official Validator. Fusion policies receive the same eligible peers. All three outputs are `DUCK` on this case; the demonstrated change is probability and uncertainty, not an audio-label change. This case does not establish universal superiority or physical safety improvement.

### Validator leaderboard — 72 public cases, seed 42

| Policy | Score | Brier | P | F | A | E |
|---|---:|---:|---:|---:|---:|---:|
| `local_only` | 0.631393517 | 0.17846065194444444 | 0.8215393480555555 | 0 | 0.7638888888888888 | 1.0 |
| `basic_fusion` | 0.7592649377542761 | 0.12154100104991511 | 0.8784589989500848 | 0.2870809082525241 | 0.9305555555555556 | 1.0 |
| `uncertainty_fusion` | 0.8202047351143091 | 0.08317781609842109 | 0.9168221839015789 | 0.4805701128813772 | 0.9166666666666666 | 1.0 |

Latency and traced memory are host-specific Python measurements, not physical edge-device benchmarks.

### Candidate incentive and invalid observation

Official `weight_intent.prepare` returns:

- status `DRY_RUN_POSITIVE`;
- reference `basic_fusion`;
- only positive candidate `uncertainty_fusion`;
- raw improvement `0.060939797360032966`;
- fixture UID `103`, normalized candidate weight `1.0`;
- `submit=false`, `chain_admission=BLOCKED`, mode `OFFLINE_FIXTURE_ONLY`.

This is not chain emission. The `report_sha256` inside weight intent is the official **canonical-JSON** report hash (`511116…`), not the raw byte SHA-256 of `dist/results.json` (`73efc1…`).

The executed invalid fixture is `swarmbench.swarm_bench.fixture('vehicle', 'expired')`. Observation `obs-0` has `valid_until_ms=5000`, equal to scenario timestamp `5000`, so it is not fresh. Official exchange reports `freshness: 1` and removes that event. One other eligible peer remains; this is observation-level rejection, not whole-evaluation disqualification.

## 6. Execution summary

| Check | Actual result |
|---|---|
| Full unit test discovery | 63 tests, OK, exit 0 |
| Team smoke | 6/6 integration cases, UDP loopback 13/13, Validator 72 cases, exit 0 |
| Release | 144 public cases across seeds 42 and 137; 432 policy evaluations; exit 0 |
| Release reproducibility | `reproducible_P_F_A_and_rows=true` |
| `dist-team` checksums | all OK, exit 0 |
| Offline `dist` and `dist-team` checksums | all OK |
| Final evidence regeneration | PASS |
| Browser console | 0 errors, 0 warnings |
| Tracked source diff / index diff | no difference, exit 0 |

The authoritative final logs are `logs/*_verified_git.txt`, `logs/reproduction_check.txt`, and the offline/browser logs. Earlier unsuffixed logs preserve the initial archive-only failure transparently: the GitHub archive had no `.git`, so `team_smoke` could not call `git rev-parse HEAD`, and that unversioned release was discarded. Those initial failures are not final MVP results.

## 7. Checkout provenance and integrity

Two normal clone attempts failed during TLS handshake. The fallback used the exact public codeload archive, public commit metadata, and local reconstruction of Git metadata required by `team_smoke`. The rebuilt tree and commit object match the official identifiers exactly. No tracked source file was changed. See `checkout_provenance.json` and `logs/source_*` for the integrity record.

Generated `dist/` and `dist-team/` directories are expected untracked outputs. No merge, push, publication, chain, wallet, staking, transfer, hardware, radio, or physical-control action was performed.

## 8. Claims that remain blocked or unverified

- Real music model adapter: **BLOCKED**.
- PCM generation and audible output: **not executed / not generated**.
- Physical board and audio: **BLOCKED**.
- Live Testnet/chain submission and token emissions: **BLOCKED / not connected**.
- Real vehicle, robot, UAV, CAN, radio, safety, localization, and physical operation: **not admitted / not tested**.
- Private holdout evidence: **none in this official proof**.
- CI status reported by Lee: leader-reported context only; local execution above is independently recorded software evidence.

The valid claim is narrower and reproducible: **public synthetic observation → collaborative prediction → official Validator scoring → offline candidate allocation → deterministic JSON command → official mock-receipt verification.**
