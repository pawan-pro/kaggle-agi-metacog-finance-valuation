 # Kaggle’s Benchmarks

Introducing Community Benchmarks
Hello Kagglers,

Today, we’re incredibly excited to launch Community Benchmarks, a new product that lets you – the Kaggle community – build, run, and share your own custom benchmarks for evaluating AI models at no cost.

Create a task

What you can do with Community Benchmarks
Powered by the kaggle-benchmarks SDK, you can now create your own AI evaluations (“tasks”) and put them together into a collection (“benchmark”).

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
The SDK is designed for flexibility with many rich features:

Model interaction & multi-turn conversations

Unified LLM interface: Free access (within quota limits) to a wide range of frontier models (including Gemini, Claude, Qwen, and DeepSeek) using a consistent API.
Multi-turn conversations: The SDK handles conversation state, allowing you to append multiple messages (text or multimodal) before prompting the model.
Multimodal capabilities: Send images and other media to supported multimodal models to evaluate their vision and reasoning capabilities. We currently support text & image inputs, and text & Python objects as outputs.
Advanced evaluation framework

Robust Assertions: Use a rich set of built-in assertions to validate model outputs or write custom Python-based assertions to enforce specific logic.
LLM-as-a-Judge: For subjective or complex tasks (like creative writing or code explanation), you can use a secondary "Judge" LLM to evaluate the candidate model's output against a set of criteria or a schema.
Dataset evaluation: Scale evaluations from single prompts to entire datasets. Use the .evaluate() method to run a task across a pandas DataFrame and aggregate performance metrics automatically.
Structured Output Enforcement: Define Pydantic-like schemas to force models to return data in specific JSON formats, ensuring reliability for downstream processing.
Agentic features & tool use

Custom tool use: Equip models with custom tools and functions, allowing you to interact with external APIs or perform specific actions.
Built-in Python interpreter: Enable models to execute code in a sandboxed environment.
Interactive game loops: Implement complex evaluation patterns like "Game Loops" where models compete against each other or an environment in real-time.
Kaggle integration & sharing

Seamless dataset access: Easily pull data from Kaggle Datasets using kagglehub for immediate benchmarking.
Publishing benchmarks: Add multiple tasks into a benchmark and publish it directly on Kaggle. You can also add a citation to formally credit and reference your benchmark in academic papers.
Here’s what others in the community have created already:

Lemonasso benchmark: Evaluate LLMs on artistic drawing tasks
Medical & cross-disciplinary benchmark: Evaluate capabilities and safety in a medical context
Indonesian social intelligence benchmark: Test LLMs’ cross-cultural competence
Cryptanalysis benchmark: Evaluate programmatic reasoning and decoding capabilities
Wastewater treatment plant engineering benchmark: Evaluates LLMs on real-world wastewater treatment plant engineering
Why we launched Community Benchmarks
As many developers have discovered, evaluations are hard. As Andrej Karpathy (founding member of OpenAI & ex-Director of AI at Tesla) famously noted:

“Good evals are very difficult to build - at Tesla I probably spent 1/3 of my time on data, 1/3 on evals, and 1/3 on everything else. They have to be comprehensive, representative, of high quality, and measure gradient signal”

We launched Kaggle Benchmarks last year with a goal to democratize access to the world's top research evaluations. By partnering with leading AI labs, we made it possible for anyone to reproduce evaluations like Meta’s MultiLoKo and Google’s FACTS.

But AI is evolving faster than ever. Models today don’t just answer questions - they reason, create, collaborate and even surprise us. Measuring their intelligence requires more than a few research labs alone; it requires imagination, curiosity and the creativity of the global community.

That’s why we’re extending Kaggle Benchmarks to you – our Kaggle community – and naming it Community Benchmarks.

Feature roadmap
This launch is just the beginning. We have a rich feature roadmap planned out for Community Benchmarks, including support for more AI models (e.g., we don’t currently support OpenAI), Task & Benchmark versioning, multiple task runs (pass@k), and more.

If you have more feedback, we’d love to hear it on our Product Feedback forum.

Get started today
Ready to build? Try it out for yourself at kaggle.com/benchmarks. We’ll select a few community benchmarks to feature on Kaggle and our social media every week!

For more helpful resources, see:

Kaggle Benchmarks guide
Getting started notebook
YouTube tutorial for Community Benchmarks
Kaggle-benchmarks open source GitHub Repo
Benchmarks cookbook: Guide to advanced features and use cases
Example tasks: Get inspired with a variety of pre-built tasks
Kaggle Community Benchmarks NotebookLM
Nick, on behalf of the Kaggle team