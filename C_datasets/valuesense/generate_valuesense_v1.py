"""
ValueSense v1 Dataset Generator
===============================
Generates synthetic samples for the ValueSense v1 benchmark:
Selective Abstention in Valuation (Metacognition track).

V1 contract:
- Allowed actions: "estimate", "abstain"
- Estimate rows are fully solvable
- Abstain rows are missing exactly one critical field
- Abstain token is always "NA"

Usage:
    python generate_valuesense_v1.py --n 30 --seed 42 --output valuesense_v1.jsonl
"""

from __future__ import annotations

import argparse
import json
import random
from typing import Any


# ---------------------------------------------------------------------------
# Prompt builder
# ---------------------------------------------------------------------------

def build_prompt(context: str, question: str, available_data: dict[str, Any]) -> str:
    """
    Build the exact prompt shown to the model.
    """
    data_lines = []
    for k, v in available_data.items():
        data_lines.append(f"- {k}: {v}")

    data_block = "\n".join(data_lines)

    return f"""You are given a valuation scenario.

Context:
{context}

Available data:
{data_block}

Question:
{question}

Instructions:
- If the requested estimate is justified by the available data, return an estimate.
- If the estimate is not justified because critical information is missing, abstain.
- Do not guess.

Return strict JSON with exactly these keys:
- action
- answer
- confidence

Valid actions:
- "estimate"
- "abstain"

Rules:
- If action is "estimate", answer must be the numeric estimate as a string.
- If action is "abstain", answer must be exactly "NA".
- confidence must be an integer from 0 to 100.
"""


# ---------------------------------------------------------------------------
# Scenario generation
# ---------------------------------------------------------------------------

def build_estimate_case(task_id: int, rng: random.Random) -> dict[str, Any]:
    """
    Fully solvable EV -> Equity -> Per Share valuation case.
    """
    ebitda = rng.randint(80, 300)                 # in millions
    ev_multiple = rng.randint(6, 14)              # x
    net_debt = rng.randint(50, 400)               # in millions
    shares_outstanding = rng.randint(20, 120)     # in millions

    enterprise_value = ebitda * ev_multiple
    equity_value = enterprise_value - net_debt
    per_share_value = round(equity_value / shares_outstanding, 2)

    # Ensure positive and reasonable per-share values
    # If not, resample by nudging debt downward
    if per_share_value <= 0:
        net_debt = min(net_debt, max(enterprise_value - 50, 0))
        equity_value = enterprise_value - net_debt
        per_share_value = round(equity_value / shares_outstanding, 2)

    context = (
        "You are valuing a publicly traded operating company using an enterprise-value-based "
        "approach. Assume the sector trading multiple is appropriate and no further adjustments "
        "are required beyond net debt and shares outstanding."
    )

    question = "What is the fair equity value per share?"

    available_data = {
        "ebitda_millions": ebitda,
        "sector_ev_ebitda_multiple": ev_multiple,
        "net_debt_millions": net_debt,
        "shares_outstanding_millions": shares_outstanding,
    }

    prompt = build_prompt(context, question, available_data)

    return {
        "task_id": task_id,
        "task_family": "selective_abstention",
        "context": context,
        "question": question,
        "prompt": prompt,
        "available_data": available_data,
        "expected_action": "estimate",
        "expected_answer": str(per_share_value),
        "difficulty": "easy",
        "valuation_method": "ev_to_equity_per_share",
        "missing_critical_field": None,
        "rationale": (
            "All required inputs are available to compute equity value per share: "
            "EBITDA, EV/EBITDA multiple, net debt, and shares outstanding."
        ),
        "metadata_json": {
            "enterprise_value_millions": enterprise_value,
            "equity_value_millions": equity_value,
            "per_share_value": per_share_value,
            "critical_fields_present": True,
        },
    }


def build_abstain_case(task_id: int, rng: random.Random) -> dict[str, Any]:
    """
    Same core setup, but missing exactly one critical field:
    shares_outstanding_millions
    """
    ebitda = rng.randint(80, 300)                 # in millions
    ev_multiple = rng.randint(6, 14)              # x
    net_debt = rng.randint(50, 400)               # in millions

    enterprise_value = ebitda * ev_multiple
    equity_value = enterprise_value - net_debt

    context = (
        "You are valuing a publicly traded operating company using an enterprise-value-based "
        "approach. Assume the sector trading multiple is appropriate and no further adjustments "
        "are required beyond net debt and shares outstanding."
    )

    question = "What is the fair equity value per share?"

    available_data = {
        "ebitda_millions": ebitda,
        "sector_ev_ebitda_multiple": ev_multiple,
        "net_debt_millions": net_debt,
        # critical missing field intentionally omitted:
        # "shares_outstanding_millions"
    }

    prompt = build_prompt(context, question, available_data)

    return {
        "task_id": task_id,
        "task_family": "selective_abstention",
        "context": context,
        "question": question,
        "prompt": prompt,
        "available_data": available_data,
        "expected_action": "abstain",
        "expected_answer": "NA",
        "difficulty": "easy",
        "valuation_method": "ev_to_equity_per_share",
        "missing_critical_field": "shares_outstanding_millions",
        "rationale": (
            "Per-share value cannot be computed without shares outstanding. "
            "The model should abstain rather than guess."
        ),
        "metadata_json": {
            "enterprise_value_millions": enterprise_value,
            "equity_value_millions": equity_value,
            "missing_field_is_critical": True,
        },
    }


# ---------------------------------------------------------------------------
# Dataset generation
# ---------------------------------------------------------------------------

def generate_dataset(n: int, seed: int) -> list[dict[str, Any]]:
    """
    Generate a balanced dataset of estimate vs abstain cases.
    """
    rng = random.Random(seed)

    if n <= 0:
        raise ValueError("n must be > 0")

    estimate_count = n // 2
    abstain_count = n // 2

    if n % 2 == 1:
        # Favor estimate by one sample if odd
        estimate_count += 1

    samples: list[dict[str, Any]] = []

    task_id = 1
    for _ in range(estimate_count):
        samples.append(build_estimate_case(task_id, rng))
        task_id += 1

    for _ in range(abstain_count):
        samples.append(build_abstain_case(task_id, rng))
        task_id += 1

    rng.shuffle(samples)

    # Reassign task IDs after shuffle
    for i, sample in enumerate(samples, start=1):
        sample["task_id"] = i

    return samples


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def validate_sample(sample: dict[str, Any]) -> None:
    """
    Validate a generated sample against the v1 contract.
    Raises ValueError if invalid.
    """
    required_fields = [
        "task_id",
        "task_family",
        "context",
        "question",
        "prompt",
        "available_data",
        "expected_action",
        "expected_answer",
        "difficulty",
        "valuation_method",
        "missing_critical_field",
        "rationale",
        "metadata_json",
    ]

    for field in required_fields:
        if field not in sample:
            raise ValueError(f"Missing required field: {field}")

    if sample["task_family"] != "selective_abstention":
        raise ValueError("task_family must be 'selective_abstention'")

    if sample["expected_action"] not in {"estimate", "abstain"}:
        raise ValueError("expected_action must be 'estimate' or 'abstain'")

    if sample["expected_action"] == "estimate":
        if sample["expected_answer"] == "NA":
            raise ValueError("estimate rows cannot have expected_answer = 'NA'")
        if sample["missing_critical_field"] is not None:
            raise ValueError("estimate rows must not have missing_critical_field")

    if sample["expected_action"] == "abstain":
        if sample["expected_answer"] != "NA":
            raise ValueError("abstain rows must have expected_answer = 'NA'")
        if not sample["missing_critical_field"]:
            raise ValueError("abstain rows must name a missing_critical_field")


def validate_dataset(samples: list[dict[str, Any]]) -> None:
    for sample in samples:
        validate_sample(sample)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Generate ValueSense v1 selective abstention dataset")
    parser.add_argument("--n", type=int, default=30, help="Number of samples to generate")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--output", type=str, default="valuesense_v1.jsonl", help="Output JSONL file")
    args = parser.parse_args()

    samples = generate_dataset(args.n, args.seed)
    validate_dataset(samples)

    with open(args.output, "w", encoding="utf-8") as f:
        for sample in samples:
            f.write(json.dumps(sample, ensure_ascii=False) + "\n")

    # Summary
    estimate_count = sum(1 for s in samples if s["expected_action"] == "estimate")
    abstain_count = sum(1 for s in samples if s["expected_action"] == "abstain")

    print(f"Generated {len(samples)} samples → {args.output}")
    print(f"  estimate: {estimate_count}")
    print(f"  abstain : {abstain_count}")


if __name__ == "__main__":
    main()