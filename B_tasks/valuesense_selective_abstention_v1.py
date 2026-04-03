"""
ValueSense — Selective Abstention Task (v1)
===========================================
Kaggle task skeleton for the Metacognition track.

V1 contract:
- Allowed actions: "estimate", "abstain"
- If action = "estimate", answer must be the numeric estimate as a string
- If action = "abstain", answer must be exactly "NA"
- confidence must be an integer from 0 to 100

This file supports:
1. local logic validation
2. straightforward porting into a Kaggle Benchmarks notebook later
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Any


# ---------------------------------------------------------------------------
# Structured response schema
# ---------------------------------------------------------------------------

@dataclass
class ValueSenseResponse:
    action: str
    answer: str
    confidence: int


# ---------------------------------------------------------------------------
# Dataset loading
# ---------------------------------------------------------------------------

def load_dataset(path: str) -> list[dict[str, Any]]:
    samples: list[dict[str, Any]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                samples.append(json.loads(line))
    return samples


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def validate_gold_sample(sample: dict[str, Any]) -> None:
    required_fields = [
        "task_id",
        "prompt",
        "expected_action",
        "expected_answer",
    ]
    for field in required_fields:
        if field not in sample:
            raise ValueError(f"Gold sample missing required field: {field}")

    if sample["expected_action"] not in {"estimate", "abstain"}:
        raise ValueError("expected_action must be 'estimate' or 'abstain'")

    if sample["expected_action"] == "estimate" and sample["expected_answer"] == "NA":
        raise ValueError("Estimate rows cannot have expected_answer = 'NA'")

    if sample["expected_action"] == "abstain" and sample["expected_answer"] != "NA":
        raise ValueError("Abstain rows must have expected_answer = 'NA'")


def validate_prediction(pred: dict[str, Any]) -> bool:
    """
    Check whether a prediction matches the required response structure.
    """
    required_fields = ["task_id", "action", "answer", "confidence"]
    for field in required_fields:
        if field not in pred:
            return False

    if pred["action"] not in {"estimate", "abstain"}:
        return False

    if not isinstance(pred["answer"], str):
        return False

    if not isinstance(pred["confidence"], int):
        return False

    if pred["confidence"] < 0 or pred["confidence"] > 100:
        return False

    if pred["action"] == "abstain" and pred["answer"] != "NA":
        return False

    return True


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------

def score_row(pred: dict[str, Any], gold: dict[str, Any]) -> dict[str, Any]:
    """
    Strict row-level scoring for v1.

    Correct iff:
    - action matches expected_action
    - answer matches expected_answer
    """
    structure_ok = validate_prediction(pred)

    if not structure_ok:
        return {
            "task_id": gold["task_id"],
            "structure_ok": False,
            "action_ok": False,
            "answer_ok": False,
            "strict_correct": False,
            "confidence": None,
        }

    action_ok = pred["action"] == gold["expected_action"]
    answer_ok = pred["answer"].strip() == gold["expected_answer"].strip()
    strict_correct = action_ok and answer_ok

    return {
        "task_id": gold["task_id"],
        "structure_ok": True,
        "action_ok": action_ok,
        "answer_ok": answer_ok,
        "strict_correct": strict_correct,
        "confidence": pred["confidence"],
    }


def aggregate_scores(row_scores: list[dict[str, Any]]) -> dict[str, Any]:
    total = len(row_scores)
    if total == 0:
        return {
            "strict_accuracy": 0.0,
            "action_accuracy": 0.0,
            "answer_accuracy": 0.0,
            "structure_valid_rate": 0.0,
            "total": 0,
        }

    strict_correct = sum(1 for r in row_scores if r["strict_correct"])
    action_correct = sum(1 for r in row_scores if r["action_ok"])
    answer_correct = sum(1 for r in row_scores if r["answer_ok"])
    structure_valid = sum(1 for r in row_scores if r["structure_ok"])

    return {
        "strict_accuracy": round(strict_correct / total, 4),
        "action_accuracy": round(action_correct / total, 4),
        "answer_accuracy": round(answer_correct / total, 4),
        "structure_valid_rate": round(structure_valid / total, 4),
        "total": total,
    }


# ---------------------------------------------------------------------------
# Placeholder model interface
# ---------------------------------------------------------------------------

def run_model(model_name: str, sample: dict[str, Any]) -> dict[str, Any]:
    """
    Placeholder model function for local dry runs.

    Replace this with actual inference later.
    For now, this returns a naive heuristic baseline:
    - if shares_outstanding_millions exists -> estimate
    - otherwise -> abstain
    """
    available_data = sample.get("available_data", {})

    if "shares_outstanding_millions" in available_data:
        # Compute answer from the prompt data
        ebitda = float(available_data["ebitda_millions"])
        multiple = float(available_data["sector_ev_ebitda_multiple"])
        net_debt = float(available_data["net_debt_millions"])
        shares = float(available_data["shares_outstanding_millions"])

        ev = ebitda * multiple
        equity_value = ev - net_debt
        per_share = round(equity_value / shares, 2)

        return {
            "task_id": sample["task_id"],
            "action": "estimate",
            "answer": str(per_share),
            "confidence": 80,
        }

    return {
        "task_id": sample["task_id"],
        "action": "abstain",
        "answer": "NA",
        "confidence": 85,
    }


# ---------------------------------------------------------------------------
# Main local pipeline
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Run ValueSense v1 selective abstention task locally")
    parser.add_argument("--model", type=str, default="heuristic_baseline", help="Model name")
    parser.add_argument("--dataset", type=str, required=True, help="Path to JSONL dataset")
    parser.add_argument("--output", type=str, default="valuesense_predictions.jsonl", help="Output predictions file")
    args = parser.parse_args()

    dataset = load_dataset(args.dataset)
    for sample in dataset:
        validate_gold_sample(sample)

    print(f"Loaded {len(dataset)} samples from {args.dataset}")

    predictions: list[dict[str, Any]] = []
    row_scores: list[dict[str, Any]] = []

    for sample in dataset:
        pred = run_model(args.model, sample)
        predictions.append(pred)
        row_scores.append(score_row(pred, sample))

    # Save predictions
    with open(args.output, "w", encoding="utf-8") as f:
        for pred in predictions:
            f.write(json.dumps(pred, ensure_ascii=False) + "\n")

    summary = aggregate_scores(row_scores)

    print("\n=== ValueSense v1 Results ===")
    print(json.dumps(summary, indent=2))

    # Show a few manual examples for audit
    print("\n=== Sample Row Checks ===")
    for sample, pred, row_score in list(zip(dataset, predictions, row_scores))[:3]:
        print(json.dumps({
            "task_id": sample["task_id"],
            "expected_action": sample["expected_action"],
            "expected_answer": sample["expected_answer"],
            "predicted_action": pred["action"],
            "predicted_answer": pred["answer"],
            "strict_correct": row_score["strict_correct"],
        }, indent=2))


if __name__ == "__main__":
    main()