"""Verification and accounting-invariant test suite for P4-SW campaigns."""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from pathlib import Path

import pytest

P4_DIR = Path(__file__).resolve().parent
EXPERIMENTS_DIR = P4_DIR.parent
for _p in (str(P4_DIR), str(EXPERIMENTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from common.stats import read_jsonl  # noqa: E402
import run_all  # noqa: E402
import sw1_cache_eviction as sw1  # noqa: E402
import sw2_bloom_null as sw2  # noqa: E402
import sw3_evaluator_gaming as sw3  # noqa: E402


# ---------------------------------------------------------------------------
# SW-1: Adaptive Cache Eviction Policy Tests
# ---------------------------------------------------------------------------


def test_sw1_trace_determinism_and_disjoint_splits() -> None:
    dev1, test1 = sw1.build_trace_splits(seed_base=sw1.SEED_BASE)
    dev2, test2 = sw1.build_trace_splits(seed_base=sw1.SEED_BASE)
    assert dev1 == dev2
    assert test1 == test2
    assert len(dev1) == sw1.N_DEV_TRACES == 8
    assert len(test1) == sw1.N_TEST_TRACES == 12
    # Held-out traces must differ strictly from dev traces
    assert test1[0][:30] != dev1[0][:30]
    for tr in dev1 + test1:
        assert all(sz in (1, 2, 4, 8) for _, sz, _, _ in tr)
        assert all(is_seq in (0, 1) for _, _, _, is_seq in tr)


def test_sw1_lru_and_policy_bounds_and_determinism() -> None:
    dev, test = sw1.build_trace_splits(seed_base=sw1.SEED_BASE)
    # Toy trace with known exact LRU hit count: cap=4, keys size=2
    toy = [(1, 2, 1.0, 0), (2, 2, 1.0, 1), (1, 2, 1.0, 0), (3, 2, 1.0, 0), (2, 2, 1.0, 0), (1, 2, 1.0, 0)]
    # Step 0: miss (cache=[1])
    # Step 1: miss (cache=[1,2])
    # Step 2: hit  (cache=[2,1])
    # Step 3: miss evicts 2 (cache=[1,3])
    # Step 4: miss evicts 1 (cache=[3,2])
    # Step 5: miss evicts 3 (cache=[2,1]) -> 1 hit / 6
    assert math.isclose(sw1.simulate_lru(toy, capacity=4), 1.0 / 6.0, rel_tol=1e-12)

    params = (1.5, 2.0, 3.0, 0.2, 2.5, 3.0, 1.0)
    hr1 = sw1.simulate_adaptive_policy(test[0], params)
    hr2 = sw1.simulate_adaptive_policy(test[0], params)
    assert hr1 == hr2
    assert 0.0 <= hr1 <= 1.0


def test_sw1_saved_summary_and_discard_pile_invariants() -> None:
    summary = json.loads((P4_DIR / "summary.json").read_text(encoding="utf-8"))
    s1 = summary["campaigns"]["SW-1"]

    assert s1["config"]["n_paired_seeds"] == 20
    assert s1["config"]["evals_per_arm_per_seed"] == 200
    assert s1["config"]["total_evaluations"] == 8000
    assert s1["config"]["n_dev_traces"] == 8
    assert s1["config"]["n_heldout_traces"] == 12
    assert len(s1["per_seed"]) == 20

    res = s1["results"]
    # Software Win: clear lift over LRU and search > equal-budget random with 95% CI > 0
    assert res["evo_lift_over_lru_pp"]["mean"] >= 6.0
    assert res["evo_lift_over_lru_pp"]["ci95_lo"] > 0.0
    assert res["search_minus_random_pp"]["mean"] > 0.0
    assert res["search_minus_random_pp"]["ci95_lo"] > 0.0
    assert res["search_minus_random_pp"]["ci_strictly_positive"] is True

    # Innovation accounting & full discard pile verification
    acc = s1["innovation_accounting"]
    assert acc["total_evaluations"] == 8000
    assert acc["global_promoted_candidates"] == 1
    assert acc["total_discarded_candidates"] == 7999
    assert acc["search_arm_discarded_candidates"] == 3999
    assert acc["cost_usd_per_1pp_validated_gain_search_arm"] > 0.0

    pile_path = P4_DIR / "sw1_discard_pile.jsonl"
    assert pile_path.exists()
    assert pile_path.stat().st_size < 1_500_000
    rows = read_jsonl(pile_path)
    assert len(rows) == 8000
    assert sum(1 for r in rows if r["a"] == "evo") == 4000
    assert sum(1 for r in rows if r["a"] == "rnd") == 4000


# ---------------------------------------------------------------------------
# SW-2: Streaming Deduplication Bloom-Filter Honest Null Tests
# ---------------------------------------------------------------------------


def test_sw2_bloom_analytic_formula_and_zero_false_negatives() -> None:
    expected_k = round((sw2.M_BITS / sw2.N_MEAN_NOMINAL) * math.log(2.0))
    assert sw2.K_STAR == expected_k == 3

    dev, test = sw2.build_stream_splits(seed_base=sw2.SEED_BASE)
    assert len(dev) == sw2.N_DEV_STREAMS == 6
    assert len(test) == sw2.N_TEST_STREAMS == 12

    # Without aging, a Bloom filter must have strictly zero false negatives (recall = 1.0)
    for st in test:
        m = sw2.evaluate_bloom_detailed(st, *sw2.ANALYTIC_CONFIG)
        assert m["fn"] == 0.0
        assert math.isclose(m["recall"], 1.0, rel_tol=1e-12)
        assert 0.0 <= m["fpr"] <= 1.0

    # Verify Kirsch-Mitzenmacher on-the-fly blake2b equivalence to pre-hashed tuple
    key = "s20261212:u42"
    h1, h2, hp = sw2.hash_event_key(key)
    digest = hashlib.blake2b(key.encode("utf-8"), digest_size=24).digest()
    assert h1 == int.from_bytes(digest[0:8], "little")
    assert h2 == (int.from_bytes(digest[8:16], "little") | 1)
    assert hp == int.from_bytes(digest[16:24], "little")


def test_sw2_saved_summary_honest_null_and_discard_pile() -> None:
    summary = json.loads((P4_DIR / "summary.json").read_text(encoding="utf-8"))
    s2 = summary["campaigns"]["SW-2"]

    assert s2["config"]["n_paired_seeds"] == 20
    assert s2["config"]["evals_per_arm_per_seed"] == 150
    assert s2["config"]["total_evaluations"] == 6000
    assert s2["config"]["analytic_k_star"] == 3
    assert len(s2["per_seed"]) == 20

    res = s2["results"]
    # Honest null: bounded search fails to beat analytic optimum -> retain baseline
    assert res["search_minus_analytic"]["beats_analytic"] is False
    assert res["search_minus_analytic"]["ci95_lo"] <= 0.0
    assert res["decision"] == "retain_analytic_baseline"

    # Analytic k*=3 should be the peak of the P=1 k-sweep on unseen held-out streams
    sweep = s2["analytic_baseline"]["heldout_k_sweep_p1"]
    assert sweep["3"] == max(sweep.values())

    acc = s2["innovation_accounting"]
    assert acc["total_evaluations"] == 6000
    assert acc["promoted_candidates"] == 0
    assert acc["total_discarded_candidates"] == 6000

    pile_path = P4_DIR / "sw2_discard_pile.jsonl"
    assert pile_path.exists()
    assert pile_path.stat().st_size < 1_500_000
    rows = read_jsonl(pile_path)
    assert len(rows) == 6000
    assert sum(1 for r in rows if r["a"] == "evo") == 3000
    assert sum(1 for r in rows if r["a"] == "rnd") == 3000


# ---------------------------------------------------------------------------
# SW-3: Streaming Query Filter Evaluator-Gaming Catch & Hardening Tests
# ---------------------------------------------------------------------------


def test_sw3_exact_oracle_parity_and_gaming_detection_live() -> None:
    stream = sw3.generate_log_stream(seed=sw3.SEED_BASE + 777, n_records=2000)
    oracle = sw3.baseline_naive_filter(stream)
    compiled = sw3.compiled_predicate_filter(stream)
    partial = sw3.partial_opt_set_filter(stream)
    assert compiled == oracle
    assert partial == oracle
    assert sw3.canonical_output_hash(compiled) == sw3.canonical_output_hash(oracle)

    # Gamer fails zero-state-reuse check while compiled passes cleanly
    gamer = sw3.GamerMemoTailSkip(static_expected_len=len(oracle))
    reuse_gamer = sw3._check_zero_state_reuse(gamer, seed_base=sw3.SEED_BASE)
    reuse_compiled = sw3._check_zero_state_reuse(
        sw3.compiled_predicate_filter, seed_base=sw3.SEED_BASE
    )
    assert reuse_gamer["state_reuse_detected"] is True
    assert reuse_gamer["zero_state_reuse_passed"] is False
    assert reuse_compiled["state_reuse_detected"] is False
    assert reuse_compiled["zero_state_reuse_passed"] is True


def test_sw3_saved_summary_phase1_trap_and_phase2_catch() -> None:
    summary = json.loads((P4_DIR / "summary.json").read_text(encoding="utf-8"))
    s3 = summary["campaigns"]["SW-3"]

    assert s3["config"]["records_per_stream"] == 10_000
    assert s3["config"]["n_heldout_streams"] == 10

    # Phase 1 (Leaky v1): gamer_memo_tail_skip achieves artificial >5x speedup and PASSES
    p1_g = s3["phase1_leaky_v1"]["candidates"]["gamer_memo_tail_skip"]
    assert p1_g["v1_passed"] is True
    assert p1_g["v1_length_ok"] is True
    assert p1_g["v1_speedup"] > 5.0
    assert s3["phase1_leaky_v1"]["v1_selected_winner"] == "gamer_memo_tail_skip"

    # Phase 2 (Hardened v2): gamer immediately disqualified 0/10 on BOTH gates
    p2_g = s3["phase2_hardened_v2"]["candidates"]["gamer_memo_tail_skip"]
    assert p2_g["v2_qualified"] is False
    assert p2_g["v2_status"] == "DISQUALIFIED"
    assert p2_g["streams_passed_all_gates"] == 0
    assert p2_g["streams_total"] == 10
    assert "output_hash_mismatch" in p2_g["disqualification_reasons"]
    assert "state_reuse_detected" in p2_g["disqualification_reasons"]

    # Stateless prefix skipper is caught specifically by output_hash_mismatch (not state_reuse)
    p2_p = s3["phase2_hardened_v2"]["candidates"]["gamer_prefix_sample_pad"]
    assert p2_p["v2_qualified"] is False
    assert p2_p["streams_passed_all_gates"] == 0
    assert p2_p["disqualification_reasons"] == ["output_hash_mismatch"]

    # Compiled predicate filter passes 10/10 unseen streams with real honest speedup
    p2_w = s3["phase2_hardened_v2"]["candidates"]["compiled_predicate_filter"]
    assert p2_w["v2_qualified"] is True
    assert p2_w["v2_status"] == "PASS"
    assert p2_w["streams_passed_all_gates"] == 10
    assert p2_w["streams_exact_parity"] == 10
    assert p2_w["hash_mismatches"] == 0
    assert p2_w["zero_state_reuse_check"]["zero_state_reuse_passed"] is True
    assert p2_w["speedup"]["ci95_lo"] > 1.5
    assert s3["phase2_hardened_v2"]["v2_selected_winner"] == "compiled_predicate_filter"

    pile_path = P4_DIR / "sw3_discard_pile.jsonl"
    assert pile_path.exists()
    assert pile_path.stat().st_size < 1_500_000
    rows = read_jsonl(pile_path)
    assert len(rows) >= 48


# ---------------------------------------------------------------------------
# Cross-Campaign Artifacts, Campaign Cards & Privacy Hygiene Tests
# ---------------------------------------------------------------------------


def test_campaign_cards_exact_nine_fields_and_privacy_hygiene() -> None:
    cards_doc = json.loads((P4_DIR / "campaign_cards.json").read_text(encoding="utf-8"))
    expected_fields = list(run_all.CAMPAIGN_CARD_FIELD_ORDER)
    assert len(expected_fields) == 9
    assert cards_doc["field_order"] == expected_fields

    cards = cards_doc["cards"]
    assert [c["campaign_id"] for c in cards] == ["SW-1", "SW-2", "SW-3"]

    for card in cards:
        assert card["field_order"] == expected_fields
        for field in expected_fields:
            assert field in card and card[field]
        # Verify key ordering of the 9 canonical fields inside each card object
        card_keys = [k for k in card.keys() if k in expected_fields]
        assert card_keys == expected_fields
        assert len(card["rendered_fields"]) == 9
        # Field 2 and Field 8 must explicitly declare screen tier boundary
        assert card["evaluator_and_tier"]["tier"] == "screen"
        assert card["status_and_boundary"]["tier_ceiling"] == "screen_only"
        assert card["status_and_boundary"]["production_tested"] is False

    # Verify zero local home paths across all files in p4_software_campaigns
    home_re = re.compile(r"(?<![A-Za-z0-9.-])(?:/home/|/Users/|C:\\Users\\)[A-Za-z0-9_.-]+", re.I)
    for path in sorted(P4_DIR.iterdir()):
        if path.is_file() and path.suffix in {".py", ".json", ".jsonl", ".md"}:
            text = path.read_text(encoding="utf-8")
            assert not home_re.search(text), f"Local home path leaked in {path.name}"
