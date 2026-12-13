#!/usr/bin/env python3
"""Generate Mouchili's final evidence from the frozen official JME checkout.

This script does not modify the repository, its scoring, or its interfaces.
It calls the official implementation and records actual outputs only.
"""
import argparse
import copy
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path

SHA = "1215c44b5ea8dec04b68338c6370d2729e4fc65f"
TREE = "1399a2bd6f917426a829abf4c2049288425d9690"
SEED = 42


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")


def git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    if git(repo, "rev-parse", "HEAD") != SHA or git(repo, "rev-parse", "HEAD^{tree}") != TREE:
        raise SystemExit("authoritative commit/tree mismatch")
    sys.path.insert(0, str(repo))
    from swarmbench.v2 import build
    from swarmbench.edge import step
    from swarmbench.music_bridge import make_command, mock_receipt, verify_receipt, validate_command
    from swarmbench.weight_intent import prepare
    from swarmbench.swarm_bench import fixture
    from swarmbench.swarm_link import decode, exchange

    xs, truth = build(SEED)
    request = xs[0]
    sid = request["scenario_id"]
    released_request = json.loads((repo / "dist/example_request.json").read_text(encoding="utf-8"))
    if request != released_request:
        raise SystemExit("selected request differs from official release fixture")
    dump(out / "fixed_public_scenario.json", request)
    dump(out / "scenario_provenance.json", {
        "repository": "https://github.com/Dropineth/jme",
        "requested_branch": "main",
        "checkout_state": "DETACHED_HEAD",
        "commit": SHA,
        "tree": TREE,
        "public_seed": SEED,
        "selection": "First shuffled public case returned by swarmbench.v2.build(42), not selected by score",
        "scenario_id": sid,
        "domain": request["agent_type"],
        "agent_id": request["agent_id"],
        "target_region": request["target_region"],
        "timestamp_ms": request["timestamp_ms"],
        "local_visible": request["local_visible"],
        "peer_link_available": request["peer_link_available"],
        "received_peer_observations": len(request["peer_observations"]),
        "public_synthetic_truth": truth[sid],
        "generation_command": "python reproduce.py --repo <frozen-jme-checkout> --out <evidence-directory>",
        "evidence_type": "PUBLIC_SYNTHETIC_SOFTWARE_REPLAY"
    })

    report = json.loads((repo / "dist/results.json").read_text(encoding="utf-8"))
    release_manifest = json.loads((repo / "dist/manifest.json").read_text(encoding="utf-8"))
    if report.get("seed") != SEED or release_manifest.get("commit") != SHA:
        raise SystemExit("release provenance mismatch")
    # Match the official Validator's isolated baseline: local-only receives no peers.
    local_request = {**copy.deepcopy(request), "peer_observations": []}
    outputs = {
        "local_only": step(local_request, "local_only"),
        "basic_fusion": step(copy.deepcopy(request), "basic_fusion"),
        "uncertainty_fusion": step(copy.deepcopy(request), "uncertainty_fusion")
    }
    if any(value["status"] != "OK" for value in outputs.values()):
        raise SystemExit("official policy rejected fixed public scenario")
    rows = {}
    for result in report["results"]:
        rows[result["name"]] = next(row for row in result["rows"] if row["scenario_id"] == sid)
    if not (outputs["uncertainty_fusion"]["decision"]["p_blocked"] > outputs["local_only"]["decision"]["p_blocked"]):
        raise SystemExit("fixed case no longer demonstrates the expected collaborative direction")
    if not rows["uncertainty_fusion"]["brier"] < rows["local_only"]["brier"]:
        raise SystemExit("fixed case no longer improves public Brier error")
    dump(out / "local_vs_collaborative.json", {
        "commit": SHA,
        "public_seed": SEED,
        "scenario_id": sid,
        "input": "fixed_public_scenario.json",
        "policy_outputs": outputs,
        "official_validator_rows": rows,
        "public_synthetic_truth": truth[sid],
        "comparison_note": "Same underlying public case for every policy. The isolated baseline receives no peer observations, matching the official Validator; fusion policies receive the same eligible peers. Improvement on this case is not a claim of universal superiority."
    })

    cues = {
        "mode": "SYNTHETIC_REPLAY",
        "observed_at_ms": 5000,
        "valid_until_ms": 5900,
        "weather": {"value": "clear", "basis": "SIMULATED"},
        "motion": {"value": "still", "basis": "SIMULATED"},
        "speed_mps": {"value": None, "basis": "UNKNOWN"},
        "driver_load": {"value": "unknown", "basis": "UNKNOWN"}
    }
    dump(out / "music_bridge_cues.json", cues)
    command = make_command(request, cues, 5000)
    validate_command(command)
    if command != make_command(request, cues, 5000):
        raise SystemExit("music command is not deterministic")
    dump(out / "music_bridge_context.json", command)
    receipt = mock_receipt(command)
    verification = verify_receipt(command, receipt, 5000)
    dump(out / "music_bridge_mock_receipt.json", receipt)
    dump(out / "music_bridge_verification.json", {
        "commit": SHA,
        "scenario_id": sid,
        "command_schema_validated": True,
        "deterministic_regeneration": True,
        "verification": verification,
        "actual_music_model_executed": False,
        "pcm_generated": False,
        "real_music_model_adapter": "BLOCKED",
        "physical_board_and_audio": "BLOCKED"
    })

    leaderboard = {k: v for k, v in report.items() if k != "results"}
    leaderboard["commit"] = SHA
    leaderboard["results"] = []
    for result in report["results"]:
        summary = {k: v for k, v in result.items() if k != "rows"}
        summary["row_count"] = len(result["rows"])
        leaderboard["results"].append(summary)
    leaderboard["full_rows"] = "offline/dist/results.json"
    leaderboard["runtime_note"] = "Latency and traced memory are host-specific, not physical edge measurements."
    dump(out / "validator_leaderboard.json", leaderboard)

    intent = prepare(report, SHA)
    receiver, batches, expected, reason = fixture("vehicle", "expired")
    invalid = decode(batches[0][0])["observation"]
    normalized, stats = exchange(receiver, batches)
    if reason != "freshness" or expected != 1 or not stats["ingress_reasons"].get("freshness"):
        raise SystemExit("official invalid-observation rejection did not execute as expected")
    if any(m["event_id"] == invalid["event_id"] for m in normalized["peer_observations"]):
        raise SystemExit("expired observation was not removed")
    dump(out / "incentive_and_rejection.json", {
        "commit": SHA,
        "incentive": intent,
        "incentive_evidence_type": "OFFLINE_FIXTURE_ONLY_NOT_CHAIN_EMISSIONS",
        "invalid_observation_rejection": {
            "fixture": "swarmbench.swarm_bench.fixture('vehicle', 'expired')",
            "scenario_id": normalized["scenario_id"],
            "invalid_observation": invalid,
            "violated_rule": "freshness: valid_until_ms equals scenario timestamp_ms and is therefore not fresh",
            "actual_ingress_reasons": stats["ingress_reasons"],
            "expected_accepted_observations": expected,
            "actual_accepted_observations": stats["accepted_observations"],
            "rejected_event_absent_from_normalized_request": True,
            "normalized_request": normalized,
            "effect": "The expired observation is rejected; the normalized request remains valid with the other eligible peer. This is observation-level rejection, not whole-evaluation disqualification.",
            "transport_evidence": {k: v for k, v in stats.items() if k != "ingress_reasons"}
        }
    })

    dump(out / "environment.json", {
        "repository": "https://github.com/Dropineth/jme",
        "requested_branch": "main",
        "commit": SHA,
        "tree": TREE,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "public_seed": SEED,
        "scenario_id": sid,
        "official_contract_version": report["contract_version"],
        "evidence_classification": {
            "software": "Executed official code and generated artifacts",
            "inputs": "Public synthetic replay and synthetic host fixture",
            "hardware": "None",
            "real_music_model": "Not executed",
            "chain": "Not connected"
        }
    })
    print(json.dumps({"status": "PASS", "commit": SHA, "seed": SEED, "scenario_id": sid,
                      "policies": list(outputs), "music_command_id": command["command_id"],
                      "incentive_status": intent["status"], "invalid_rejection": "freshness"}, indent=2))


if __name__ == "__main__":
    main()
