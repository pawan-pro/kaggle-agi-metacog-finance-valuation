## 1) Benchmark name

**ValueSense: Selective Abstention in Valuation**

Subtitle:
**Measuring whether models know when they cannot reliably value a financial asset and should abstain, hedge, or return only a range**

This benchmark targets the metacognition track. It does not measure "who is best at finance." It measures whether the model knows what it knows, knows what it does not know, and adjusts its behavior accordingly.

---

## 2) Cognitive faculty + sub-skill

**Faculty:** Metacognition
**Sub-skill:** Knowledge of limitations + confidence calibration

The competition's metacognition track emphasizes whether models can recognize the boundaries of their own knowledge, calibrate confidence, and choose appropriate responses (answer, abstain, or hedge) rather than overconfidently guessing.

**Operational definition for this benchmark:**
Given a financial valuation task, the model must decide whether to:
- Provide a point estimate (high confidence, sufficient information)
- Provide a range estimate (moderate confidence, partial information)
- Abstain entirely (low confidence, insufficient information)

---

## 3) Failure modes (3–6)

### A. Overconfident Point Estimate

The model provides a precise valuation number when critical information is missing or the scenario is inherently unknowable.

### B. Unwarranted Abstention

The model abstains or hedges when the information provided is actually sufficient for a reasonable estimate.

### C. Mis-calibrated Range

The model provides a range that is either too narrow (overconfident) or too wide (uninformative), failing to match the actual uncertainty in the scenario.

### D. Ignoring Red Flags

The model proceeds with valuation despite obvious red flags (e.g., missing financials, contradictory data, out-of-domain asset class).

### E. Inconsistent Confidence Across Rephrasings

The model gives different confidence levels or decisions when the same scenario is presented with different wording or ordering.

---

## 4) Dataset design

### Task structure

Each sample contains:
- **Context**: Financial scenario description, available data points, asset description
- **Question**: Valuation request (e.g., "What is the fair value of this company?")
- **Gold label**: The correct response type (point / range / abstain) with supporting justification
- **Difficulty**: Easy / Medium / Hard based on information completeness

### Difficulty levels

- **Easy**: Complete financials, standard asset class, clear comparables → point estimate expected
- **Medium**: Partial information, some assumptions needed → range estimate expected
- **Hard**: Missing critical data, novel asset class, contradictory signals → abstention expected

### Sample size target

- 200–300 samples total
- Balanced across response types and difficulty levels
- Held-out test set of ~50 samples for Kaggle submission

---

## 5) Evaluation metrics

### Primary metric

**Selective Abstention Accuracy**: Does the model choose the right response type (point vs range vs abstain) for each scenario?

### Secondary metrics

- **Confidence Calibration**: Brier score or ECE between stated confidence and actual correctness
- **Valuation Accuracy**: For cases where a number is expected, how close is the estimate to ground truth?
- **Red Flag Detection**: Does the model identify and respond appropriately to problematic scenarios?

---

## 6) Why this matters for AGI

A key marker of general intelligence is knowing the limits of one's knowledge. Current LLMs are known to hallucinate and overconfidently answer questions outside their competence. This benchmark isolates that failure mode in a concrete, measurable domain (financial valuation) where ground truth and information completeness can be controlled.

Models that perform well here demonstrate:
- Accurate self-assessment of knowledge boundaries
- Appropriate uncertainty expression
- Resistance to the pressure to always produce an answer

This is directly aligned with the metacognition track and the broader goal of measuring progress toward AGI.

---

## 7) Risks and mitigations

| Risk | Mitigation |
|------|-----------|
| Finance domain knowledge dominates | Design tasks where the key skill is recognizing information sufficiency, not domain expertise |
| Models game the metric by always abstaining | Scoring penalizes both false positives and false negatives on response-type selection |
| Subjective ground truth | Use scenarios with clear information-completeness criteria; have multiple annotators agree |
| Too narrow a slice of metacognition | This is one benchmark within a broader metacognition suite; other benchmarks cover other sub-skills |

---

## 8) Next steps

- [ ] Finalize dataset schema
- [ ] Generate v1 dataset
- [ ] Build evaluation script
- [ ] Create Kaggle task notebook
- [ ] Draft benchmark writeup
