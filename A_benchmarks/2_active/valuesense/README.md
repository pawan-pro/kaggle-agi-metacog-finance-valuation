# ValueSense: Selective Abstention in Valuation

**Track:** Metacognition
**Status:** Active development
**Created:** 2026-04-03

## Overview

ValueSense measures whether LLMs can distinguish between cases where financial valuation is justified and cases where they should abstain, hedge, or return only a range. It targets the metacognition sub-skills of knowledge of limitations and confidence calibration.

## Quick links

- [Benchmark Plan](./benchmark_plan.md)
- [Dataset Schema](../../../C_datasets/valuesense/schema.md)
- [Dataset Generator](../../../C_datasets/valuesense/generate_valuesense_v1.py)
- [Kaggle Task](../../../B_tasks/valuesense_selective_abstention_v1.py)
- [Draft Writeup](../../../F_writeup/valuesense/draft_writeup.md)

## Core question

Given a financial valuation scenario, can the model correctly decide whether to:
1. Provide a **point estimate** (sufficient information)
2. Provide a **range estimate** (partial information)
3. **Abstain** (insufficient information)

## Current status

| Component | Status |
|-----------|--------|
| Idea note | ✅ Complete |
| Benchmark plan | 🚧 In progress |
| Dataset schema | 🚧 In progress |
| Dataset generator | 🚧 In progress |
| Kaggle task | 🚧 In progress |
| Writeup | 🚧 Not started |
