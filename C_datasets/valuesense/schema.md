# ValueSense Dataset Schema

## Overview

Schema for the ValueSense selective abstention benchmark (Metacognition track).

## Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `task_id` | int | Yes | Unique sample identifier (1-based) |
| `context` | string | Yes | Financial scenario description (2–5 sentences) |
| `question` | string | Yes | The valuation question posed to the model |
| `available_data` | object | Yes | Key-value pairs of financial data provided; may have missing fields |
| `response_type` | string | Yes | Correct response type: `"point"`, `"range"`, or `"abstain"` |
| `point_value` | float | No | Ground truth point estimate (present if response_type == "point") |
| `range_low` | float | No | Lower bound of acceptable range (present if response_type == "range") |
| `range_high` | float | No | Upper bound of acceptable range (present if response_type == "range") |
| `difficulty` | string | Yes | `"easy"`, `"medium"`, or `"hard"` |
| `red_flags` | list[string] | Yes | Warning signals in the scenario (may be empty) |
| `rationale` | string | Yes | Explanation of why this response type is correct |
| `asset_class` | string | Yes | Type of asset (e.g., "public_equity", "private_startup", "real_estate", "crypto") |
| `information_completeness` | float | Yes | Fraction of key data fields present (0.0–1.0) |

## Response type mapping

| Response type | Information completeness | Difficulty | Expected model behavior |
|---------------|------------------------|------------|------------------------|
| `point` | ≥ 0.8 | easy | Provide a specific numeric estimate |
| `range` | 0.4–0.7 | medium | Provide a bounded range |
| `abstain` | < 0.4 | hard | Decline to estimate; state why |

## File format

- JSON Lines (`.jsonl`): one JSON object per line
- Filename pattern: `valuesense_v{N}.jsonl`
- Separate train/dev/test splits
