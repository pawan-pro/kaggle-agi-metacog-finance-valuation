# kaggle-benchmarks-sdk

Skip to content
Kaggle
kaggle-benchmarks
Repository navigation
Code
Issues
4
 (4)
Pull requests
19
 (19)
Actions
Security
Insights
Important update
On April 24 we'll start using GitHub Copilot interaction data for AI model training unless you opt out. Review this update and manage your preferences in your GitHub account settings.
Kaggle Benchmarks Python library

www.kaggle.com/benchmarks
License
 Apache-2.0 license
Contributing
 Contributing
 111 stars
 29 forks
 0 watching
 26 Branches
 2 Tags
 Activity
 Custom properties
Public repository
Kaggle/kaggle-benchmarks
Name		
kaggle-agent
kaggle-agent
Add asset sharing instructions to bug report template (#97)
e373a44
 · 
3 days ago
.devcontainer
build(deps): Downgrade protobuf and update devcontainer dependencies (#…
last month
.github/ISSUE_TEMPLATE
Add asset sharing instructions to bug report template (#97)
3 days ago
.vscode
refactor(tests): add config fixture to simplify test setup (#81)
2 weeks ago
cicd
Update community benchmarks layer image to v2 (#70)
3 weeks ago
documentation
docs: reuse root markdown files (#83)
2 weeks ago
golden_tests
feat(tests): add reporting for golden tests (#86)
last week
protos
Write latency metadata when available to run files (#63)
last month
skills/kaggle-standardized-agent-exam
Add skill (#91)
5 days ago
src
release: Prepare release 0.3.0 (#94)
4 days ago
tests
feat(kaggle-cli): Add helper functions for Kaggle client (#80)
last week
Repository files navigation
README
Contributing
Apache-2.0 license
Kaggle Benchmarks
Ask DeepWiki

kaggle-benchmarks is a Python library designed to help you rigorously evaluate AI models on tasks that matter to you. It provides a structured framework for defining tasks, interacting with models, and asserting the correctness of their outputs.

This is especially useful for:

Reproducibility: Capture the exact inputs, outputs, and model interactions for later review.

Complex Evaluations: Go beyond simple string matching to test for code execution, tool use, and multi-turn conversational capabilities.

Rapid Prototyping: Quickly test a model’s capabilities on a new, creative task you’ve designed.

Features

Getting Started

On Kaggle
Local Development
Usage

Supported Models

Contributing

License

Features
Define Custom Tasks: Easily define evaluation tasks using a simple @kbench.task decorator.
Interact with Multiple LLMs: Programmatically interact with and compare various large language models.
Structured & Multimodal I/O: Go beyond plain text. Get structured dataclass or pydantic objects from models and provide image inputs.
Tool Use: Empower models with tools, including a built-in Python interpreter to execute code.
Robust Assertions: Use a rich set of built-in assertions or create your own to validate model outputs.
Dataset Evaluation: Run benchmarks over entire datasets (e.g., pandas DataFrames) to get aggregate performance metrics.
Getting Started
On Kaggle
The easiest way to use kaggle-benchmarks is directly within a Kaggle notebook.

Prerequisites: A Kaggle account.

Installation: No installation is needed! For early access, simply navigate to https://www.kaggle.com/benchmarks/tasks/new. This will create a new Kaggle notebook with the library and its dependencies pre-installed and ready to use.

Data Usage and Leaderboard Generation: When running in Kaggle notebook, each benchmark task outputs a task file and associated run files. These files are used to build the benchmark entity and display its results on a Kaggle leaderboard. An example can be seen on the ICML 2025 Experts Leaderboard.

Usage
Here is a simple example of a benchmark that asks a model a riddle and checks its answer.

import kaggle_benchmarks as kbench

@kbench.task(name="simple_riddle")
def solve_riddle(llm, riddle: str, answer: str):
    """Asks a riddle and checks for a keyword in the answer."""
    response = llm.prompt(riddle)

    # Assert that the model's response contains the answer, ignoring case.
    kbench.assertions.assert_contains_regex(
        f"(?i){answer}", response, expectation="LLM should give the right answer."
    )

# Execute the task
solve_riddle.run(
    llm=kbench.llm, # Uses the default LLM
    riddle="What gets wetter as it dries?",
    answer="Towel",
)
For a detailed walkthrough of the library's features, check out our documentation:

Quick Start Guide
User Guide
Cookbook
Supported Models
This library supports a wide range of models available through Kaggle's backend. The exact models available to you depend on your environment (Kaggle Notebook vs. local proxy token).

Contributing
Contributions are welcome! Please refer to our Contribution Guidelines for more details.

License
This project is licensed under the Apache License 2.0. See the LICENSE file for details.

Releases 2
release v0.3.0
Latest
4 days ago
+ 1 release
Packages
No packages published
Contributors
12
@dolaameng
@s-alexey
@dependabot[bot]
@andrewmwang
@psbang
@develra
@kaggle-agent
@yyl
@kaggleteam
@neshdev
@Ayesha-Imr
@nicholaskang-us
Languages
Python
99.4%
 
Other
0.6%
