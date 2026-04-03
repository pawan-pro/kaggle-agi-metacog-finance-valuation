# youtube video

Kaggle’s “Introducing Community Benchmarks” video explains how anyone can define, run, and share custom AI evaluations on Kaggle using tasks, benchmarks, and a growing catalog of models. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

## High-level summary

Kaggle Community Benchmarks let you evaluate AI models against custom tasks you define in Python, with no API keys or model billing needed. You group tasks into benchmarks, run them across supported models, and get public, shareable leaderboards that track performance on capabilities you care about (reasoning, code, multimodal, tools, etc.). [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

## Core concepts (for LLM context)

- **Task**: A Python-based evaluation unit that specifies:
  - The problem/prompt given to models.
  - How outputs are judged (e.g., LLM-as-judge, assertions). [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)
  In the example, a task asks a model to generate an ASCII-art horse and uses an LLM judge to decide if the output looks like a horse; initial model runs fail this check, which is visible in the notebook outputs. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- **Benchmark**: A named collection of one or more tasks plus a set of models to evaluate. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)
  You can:
  - Add your own tasks or community tasks.
  - Attach currently supported models (list changes over time).
  - Re-run models on specific tasks as needed and compare results in real time. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- **Model comparison**: Benchmarks produce podium and table views that show top models and per-task performance. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)
  In the example, most models pass one task while Claude Haiku fails to identify a horse image where others succeed; the leaderboard shows some models at 75% vs Claude at 50% on the task set. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- **Sharing & reuse**:
  - Tasks can be saved, re-run on other models, and made public so benchmarks can attach them. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)
  - Benchmarks can be made public so other users can run them, fork them, and reuse your evaluations. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- **Platform properties**:
  - No-cost access to leading AI models within quota limits. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)
  - Reproducible, auditable evaluations with saved runs.
  - Support for multimodal inputs, multi-turn conversations, and tool use.
  - Automatically generated and shareable leaderboards. [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

## Useful links mentioned (put directly into your markdown file)

- Docs: creating tasks  
  https://www.kaggle.com/docs/benchmarks [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- SDK cookbook  
  https://github.com/Kaggle/kaggle-benchmarks/blob/ci/cookbook.md [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- Example tasks  
  https://github.com/Kaggle/kaggle-benchmarks/tree/ci/documentation/examples [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- Community benchmarks gallery / entry point  
  https://www.kaggle.com/benchmarks?type=community [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)

- General “Get Started” for benchmarks  
  https://www.kaggle.com/benchmarks?type=community [youtube](https://www.youtube.com/watch?v=VBlyJJ7PTD8)
