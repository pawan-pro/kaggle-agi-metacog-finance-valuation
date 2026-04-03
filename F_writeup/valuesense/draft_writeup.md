# ValueSense: Selective Abstention in Valuation

## Abstract

We introduce ValueSense, a benchmark for measuring metacognitive ability in financial valuation contexts. Rather than testing how accurately models can value assets, ValueSense tests whether models can recognize when they have sufficient information to produce a reliable estimate and when they should abstain or hedge. We describe the benchmark design, dataset construction, evaluation metrics, and initial results across several models.

## 1. Introduction

Progress toward AGI requires not just broader knowledge and better reasoning, but also accurate self-assessment — knowing what one knows and, crucially, knowing what one does not know. Current large language models frequently exhibit overconfidence, producing precise-sounding answers even when critical information is missing.

ValueSense isolates this failure mode in a controlled domain: financial valuation. By varying the completeness of information provided in each scenario, we can test whether models appropriately adjust their response from point estimate → range estimate → abstention.

## 2. Cognitive Framework

### 2.1 Target faculty

**Metacognition** — specifically:
- Knowledge of limitations
- Confidence calibration

### 2.2 Operational definition

For each valuation scenario, the model must choose one of three response types:
1. **Point estimate**: when information is sufficient
2. **Range estimate**: when information is partial
3. **Abstain**: when information is critically incomplete

## 3. Benchmark Design

### 3.1 Dataset

[Describe dataset generation process, scenario types, difficulty levels, and distribution.]

### 3.2 Evaluation metrics

- **Primary**: Response-type accuracy
- **Secondary**: Expected Calibration Error (ECE), valuation error, red flag sensitivity

### 3.3 Baselines

[Describe random, always-abstain, heuristic, and LLM baselines.]

## 4. Results

[Present results across evaluated models.]

### 4.1 Overall performance

[Table of model accuracies.]

### 4.2 Per-type analysis

[Breakdown by point/range/abstain accuracy.]

### 4.3 Calibration

[ECE scores and reliability diagrams.]

## 5. Discussion

### 5.1 Key findings

[Summarize main insights.]

### 5.2 Failure mode analysis

[Discuss common patterns in model failures.]

### 5.3 Limitations

[Acknowledge benchmark limitations and scope.]

## 6. Conclusion

[Summarize contributions and implications for measuring AGI progress.]

## References

[Add relevant citations.]

## Appendix

### A. Prompt templates

[Include exact prompts used for each model.]

### B. Additional results

[Supplementary tables and figures.]

### C. Dataset examples

[Show representative samples from each difficulty level.]
