# JME — Team Handoff for the Final Frozen MVP

**Source lock:** `main@1215c44b5ea8dec04b68338c6370d2729e4fc65f`  
**Tree:** `1399a2bd6f917426a829abf4c2049288425d9690`  
**Public seed / scenario:** `42` / `s-ae8492171d53434bb88139b9`  
**Evidence label:** offline software replay with public synthetic inputs; no live hardware or chain claim.

## 1. What each teammate should use

| Teammate | Use these files | Required action / message |
|---|---|---|
| **Lee** | `validator_leaderboard.json`, `incentive_and_rejection.json`, `VERIFICATION_REPORT.md` | Present the official 40/25/20/15 evaluation, freshness rejection, and candidate allocation. State `submit=false`, `chain_admission=BLOCKED`, and `OFFLINE_FIXTURE_ONLY`. |
| **Jiajia** | `music_bridge_context.json`, `music_bridge_cues.json`, `music_bridge_mock_receipt.json`, `music_bridge_verification.json` | Consume the exact `jme-music-command-0.1` JSON through the official bridge. The delivered receipt proves the interface/mock path only, not a real model or PCM. |
| **Yanru** | `offline/dist/index.html`, `offline/dist/results.json`, the tables below, and both screenshots in the final submission ZIP | Use only these official figures. Label all visuals as synthetic/offline replay. Do not substitute independent v0.2/v0.2.1 or illustrative proposal numbers. |
| **Mouchili** | `fixed_public_scenario.json`, `local_vs_collaborative.json`, `reproduce.py`, `README.md` | Present the fixed case, Validator evidence, rejection, allocation, and deterministic handoff; preserve the source and claim boundaries. |

Offline demo launch:

```bash
cd JME_Final_MVP_Evidence
python restore_offline.py
cd offline/dist
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/index.html`. No internet is required.

Jiajia's exact official bridge commands, from the frozen repository root:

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

Expected verification status: `INTERFACE_PASS`, policy `DUCK`, engine evidence `MOCK_ONLY`.

## 2. Mouchili segment — 25–50 seconds

### Visual sequence

1. **Show the public case constraint.** Node A is `vehicle-ego`; `local_visible=false`, target region is `ahead`, and the peer link is available. These are synthetic scenario fields, not physical sensor telemetry.
2. **Show the additional evidence.** The public request contains three peer observations. Do not describe them as authenticated physical messages.
3. **Show local and collaborative outputs side by side.** Use the exact values below.
4. **Show the deterministic application handoff.** Open `music_bridge_context.json`, identify schema `jme-music-command-0.1`, scenario ID, policy `DUCK`, and command ID.

| Policy | p_blocked | Uncertainty | Accepted peers | Audio |
|---|---:|---:|---:|---|
| Local only | 0.4552 | 0.9104 | 0 | DUCK |
| Basic fusion | 0.757225 | 0.48555 | 3 | DUCK |
| Uncertainty fusion | 0.97157391 | 0.05685218 | 3 | DUCK |

Public synthetic truth for evaluation is `blocked=1`; Brier error falls from `0.29680704` locally to `0.0008080426` with uncertainty fusion on this fixed case.

**Important:** all three policies produce `DUCK` here. Say that collaboration changes the predicted probability and uncertainty on this case; do not claim that it changes the audio label.

### Suggested narration

> Node A cannot directly observe this local region in the public synthetic case. Three peer observations provide additional evidence under the same frozen task constraints. On the identical case, the official local-only prediction is 0.4552, while uncertainty fusion produces 0.9716 with lower uncertainty. The validated context is then handed to Journey Music as deterministic local JSON. This is an offline software replay, not live vehicle or radio telemetry.

French version if needed:

> Dans ce scénario public synthétique, le nœud A ne peut pas observer directement la région locale. Trois observations de pairs apportent une information supplémentaire, sous les mêmes contraintes figées. Sur le même cas, la prédiction officielle passe de 0,4552 en local à 0,9716 avec la fusion d’incertitude, tandis que l’incertitude diminue. Le contexte validé est ensuite transmis à Journey Music par un JSON local déterministe. Il s’agit d’un rejeu logiciel hors ligne, pas de données réelles de véhicule ou de radio.

## 3. Lee + Mouchili segment — 70–90 seconds

### Visual sequence

1. **Reject invalid evidence first.** Show `obs-0` in `incentive_and_rejection.json`: `valid_until_ms=5000` equals scenario timestamp `5000`, so the event is stale under the official freshness rule. Official ingress reports `freshness: 1`; the event is absent from the normalized request. One other eligible peer remains.
2. **Show the official leaderboard.** All policies are evaluated on the same 72 public cases, seed 42, under `S = 0.40P + 0.25F + 0.20A + 0.15E`.
3. **Show the candidate allocation.** Only eligible positive improvement over `basic_fusion` receives candidate weight.

| Policy | Official score | Raw candidate reward | Normalized candidate weight |
|---|---:|---:|---:|
| `local_only` | 0.631393517 | 0 | 0 |
| `basic_fusion` — reference | 0.7592649377542761 | 0 | 0 |
| `uncertainty_fusion` | 0.8202047351143091 | 0.060939797360032966 | 1.0 |

Fixture mapping: `uncertainty_fusion → UID 103`. Status: `DRY_RUN_POSITIVE`. This is a reproducible software incentive simulation, not actual emissions.

### Suggested narration

> The Validator first rejects invalid evidence: this observation is expired under the official freshness rule and is removed from the normalized request. It then evaluates every policy under the same frozen 40/25/20/15 contract. Only eligible positive improvement over basic fusion receives candidate allocation, so uncertainty fusion receives the full normalized fixture weight in this run. This is an offline incentive simulation, not live chain emissions.

French version if needed:

> Le Validator rejette d’abord les preuves invalides : cette observation est expirée selon la règle officielle de fraîcheur et disparaît de la requête normalisée. Il évalue ensuite chaque politique avec le même contrat figé 40/25/20/15. Seule l’amélioration positive et éligible par rapport à basic fusion reçoit une allocation candidate ; uncertainty fusion obtient donc tout le poids normalisé de cette fixture. C’est une simulation logiciel hors ligne, pas une émission réelle sur la chaîne.

## 4. Exact handoff boundaries

### What is proven

- 63 official unit tests passed.
- Team smoke passed 6/6 integration cases; host UDP loopback delivered 13/13 datagrams.
- Official release evaluated 144 public cases and 432 policy evaluations across seeds 42 and 137.
- P/F/A and row reproduction check passed.
- Fixed scenario and policy outputs match the official release rows.
- Music command passes official schema validation and deterministic regeneration.
- Official mock receipt returns `INTERFACE_PASS` and `DUCK`.
- Invalid observation is actually rejected for `freshness`.
- Candidate weight intent is recomputed by the official implementation.
- Offline `dist` and `dist-team` checksums pass; browser replay records zero console errors.

### What must not be claimed

- No real music model was executed; no PCM or audible output was generated.
- No physical board, audio device, vehicle, UAV, robot, CAN, radio, localization, or safety behavior was tested.
- No real miner sandbox, private holdout, live metagraph, Testnet, chain submission, token transfer, or emission was used.
- The single fixed case does not prove universal collaborative superiority.
- Host Python latency/memory is not a physical edge-device benchmark.
- The proposal's illustrative numbers and independent v0.2/v0.2.1 results are not official MVP measurements.

## 5. Final slide / submission caption

> **JME frozen MVP — reproducible offline software evidence.** Commit `1215c44b5ea8dec04b68338c6370d2729e4fc65f`, public seed `42`, scenario `s-ae8492171d53434bb88139b9`. Synthetic observations are evaluated under the official 40/25/20/15 Validator contract, invalid evidence is rejected, positive improvement produces a non-submitted candidate allocation, and the resulting context is handed to the official music interface as deterministic JSON. Music-engine evidence is mock-only; hardware and chain admission remain blocked.

For reproduction and integrity details, use `README.md`, `VERIFICATION_REPORT.md`, and `SHA256SUMS` in this package.
