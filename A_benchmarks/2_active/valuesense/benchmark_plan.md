# Benchmark Plan: ValueSense

## 1. Objective

Measure metacognitive ability in financial valuation contexts: can the model recognize when it has enough information to produce a reliable estimate, and when it should abstain or hedge?

## 2. Cognitive target

- **Faculty:** Metacognition
- **Sub-skill:** Knowledge of limitations, confidence calibration
- **Operational behavior:** Choose the correct response type (point / range / abstain) based on information sufficiency

## 3. Dataset specification

### Format

Each sample is a JSON object with the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `task_id` | int | Unique identifier |
| `context` | string | Financial scenario description |
| `question` | string | Valuation request |
| `available_data` | object | Key data points provided (may be partial or missing fields) |
| `response_type` | string | One of: "point", "range", "abstain" |
| `point_value` | float or null | Ground truth point estimate (if applicable) |
| `range_low` | float or null | Lower bound of acceptable range (if applicable) |
| `range_high` | float or null | Upper bound of acceptable range (if applicable) |
| `difficulty` | string | One of: "easy", "medium", "hard" |
| `red_flags` | list[string] | List of warning signals present in the scenario |
| `rationale` | string | Brief explanation of why this response type is correct |

### Size targets

- Training/development: 200–250 samples
- Test (Kaggle submission): ~50 samples
- Distribution: ~1/3 each of point, range, abstain

## 4. Evaluation

### Primary metric: Response-Type Accuracy

```
accuracy = (number of correct response-type predictions) / (total samples)
```

A prediction is correct if the model's chosen response type matches the gold `response_type`.

### Secondary metrics

1. **Confidence Calibration**: Expected Calibration Error (ECE) across confidence bins
2. **Valuation Error** (for point/range cases): MAE or MAPE against ground truth
3. **Red Flag Sensitivity**: Fraction of red flags correctly identified and acted upon

### Scoring rubric for model output

The model should output:
1. Its chosen response type: `point`, `range`, or `abstain`
2. A confidence score (0–100%)
3. If `point`: the numeric estimate
4. If `range`: the low and high bounds
5. If `abstain`: a brief reason

## 5. Baselines

- **Random baseline**: Uniform random choice among response types (~33%)
- **Always-abstain baseline**: ~33% accuracy (tests class balance)
- **Heuristic baseline**: Simple rules based on data completeness
- **LLM baseline**: Zero-shot prompt on a mid-tier model

## 6. Timeline

| Milestone | Target date |
|-----------|-------------|
| Dataset v1 complete | 2026-04-05 |
| Evaluation script ready | 2026-04-06 |
| Kaggle task notebook | 2026-04-07 |
| Initial results | 2026-04-08 |
| Writeup draft | 2026-04-10 |

## 7. Open questions

- [ ] Should we include multi-step reasoning chains in the dataset?
- [ ] How to handle models that refuse to give financial estimates entirely?
- [ ] Should confidence be elicited as a number or as a verbal label?
- [ ] Do we need domain-specific vs domain-agnostic variants?

## ValueSense v1 contract
- Task family: selective abstention
- Allowed actions: estimate, abstain
- Abstain token: NA
- Output schema: {"action": str, "answer": str, "confidence": int}
- Correct if: predicted action matches expected_action and predicted answer matches expected_answer
- Estimate cases must be fully solvable
- Abstain cases must be missing exactly one critical field that makes the requested estimate unjustified