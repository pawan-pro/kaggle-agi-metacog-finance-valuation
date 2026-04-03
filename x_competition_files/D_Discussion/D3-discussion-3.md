Nicholas Kang · Posted 12 days ago (as of 30th March 2026)
·
Kaggle Staff
Kaggle Benchmarks FAQ
Hi all,

I'm the Product Manager for Benchmarks! Here's some FAQs below. I'll be updating with more info as the weeks go by and as i see your questions:)

Getting started
How do I get started with Kaggle Benchmarks?
Visit kaggle.com/benchmarks and click "Create Task." This opens a notebook pre-loaded with the kaggle_benchmarks SDK. Define your evaluation logic using the @kbench.task() decorator, run the notebook, and save it. For more details, see:

👉 Kaggle Benchmarks guide

👉 Getting started notebook

👉 YouTube tutorial

👉 Kaggle-benchmarks open source GitHub Repo & DeepWiki

👉 Benchmarks cookbook: Guide to advanced features and use cases

👉 Example tasks: Get inspired with a variety of pre-built tasks

I can't import or use kaggle_benchmarks.
The library is only available in notebooks designated as benchmark task notebooks. You must initiate the notebook via the "Create Task" button on the benchmarks page at kaggle.com/benchmarks > “+ Create”.

What's the relationship between a task notebook, a task, and a benchmark?
Think of it as three layers:

Task Notebook — A Kaggle notebook where you write your evaluation code using the kaggle_benchmarks SDK. This is where you define how to test a model (your prompt, scoring logic, etc.). Each task notebook produces exactly one task.
Task — The evaluation itself. When your task notebook runs successfully, it creates (or updates) a task — a reusable test that any model can be scored against. A task has its own leaderboard showing how different models perform. For example, "Count the letter E in a word" is a task. You can see tasks at kaggle.com/benchmarks.
Benchmark — A collection of tasks grouped together by you to evaluate models across multiple dimensions. For example, a "Code Quality" benchmark might include separate tasks for correctness, efficiency, and readability. Each task can belong to one benchmark.
In short: you write a notebook → it produces a task → tasks are grouped into a benchmark

Here’s an example of a Kaggle’s Task Tuesday benchmark. In it, you see 13 different tasks. Each task has an associated task notebook.

For this hackathon, you will need to submit a benchmark that comprises 1 or more tasks.

Task execution
Can I run multiple models in one notebook?
Yes, you can run multiple models for comparison, though it is preferred to use the task page to run additional models.

Can I create multiple tasks in one notebook?
No. Currently, one notebook equals one task. To evaluate multiple dimensions, create separate notebooks and group them into a benchmark.

Model compatibility
What models do I have access to and need to run on?
Currently, users have access to Anthropic, Google (Gemini and Gemma), Deepseek, Qwen, and Z.ai models. For the full list of models, head to a task you’ve created > “+ Add Models”.

We are currently in the process of getting access to OpenAI models and will inform you once we have it.

As part of the submission, you will just need to run your models on at least 5 different models. We don’t dictate what models you run on, but it is recommended that you run it on different model providers and model sizes so that you can produce more interesting insights.

How much quota do I have?
All hackathon participants are automatically provisioned $50/day and $500/month in AI model quota that can be used with Kaggle Benchmarks. If you need more quota, please reach out to kaggle-benchmarks-agi-hackathon@google.com

The quota is temporary for the duration of the hackathon. After it ends, the quota will default back to $10/day and $100/month.

What input / output modalities do you support?
All models: We currently only support image and text inputs, and text outputs. We may expand modalities over the course of the hackathon and will notify you if we do

Specific model exclusions

Gemma 3 models do not support structured outputs (schemas)
Gemma 3, Qwen3, GLM-5, and DeepSeek models do not support image inputs
Troubleshooting
"My notebook ran but no task was created"
Ensure your notebook executes the task (e.g., my_task.run(…)). It must generate a *.run.json output file for the backend to create the task.

Metrics & Output
Can I return structured or multi-metric results?
Currently, leaderboards support a single numerical value per task. For multiple metrics, create a separate task for each. Multi-metric support is planned for the future.


5
3 Comments
Hotness
 
Comment here. Be patient, be friendly, and focus on ideas. We're all here to learn and improve!
This comment will be made public once posted.


Post Comment
hmhmhm
Posted 3 days ago

Thanks for your patience with this newbie question: can you clarify the relationship between a 'task' and an item? Let's say I've got a bank of 25 items that are all measuring the same construct (which is one small aspect of an overall bucket like metacognition or executive functioning). Should each item be a task, or is the task the item set? Need some help figuring out the item > subtest > battery vs task > benchmark relationship.


Reply

React
Abhishek Dalvi
Posted 4 days ago

Hi team,

I have a question about the submission workflow regarding the benchmark visibility transition.

The rules state that tasks and benchmarks should be kept private, and that after the submission deadline they are published publicly.

However, I'm not clear on how this automatic conversion actually happens in practice.

When creating a benchmark via kaggle.com/benchmarks > "+ Create", there doesn't appear to be any direct link or connection between the benchmark and this competition page. So how does Kaggle know which benchmarks belong to this competition in order to make them public at the deadline?

Is it tied through the writeup attachment link, or is there a separate mechanism at play or should the contestants switch them to public after the submission?

Any clarification on the process would be very helpful!


