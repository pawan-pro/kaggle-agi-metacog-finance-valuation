# Deepwiki

DeepWiki
Kaggle/kaggle-benchmarks

Edit Wiki

Share

Menu
Overview
Relevant source files
This document provides a high-level introduction to the kaggle-benchmarks framework. It covers what the system is, its architecture, core components, and basic usage patterns. For step-by-step instructions on writing your first benchmark, see page 1.1. For detailed explanations of fundamental abstractions, see page 1.2.

What is kaggle-benchmarks?
kaggle-benchmarks is a Python framework for defining, executing, and evaluating benchmark tasks for Large Language Models (LLMs). It provides structured primitives for:

Task definition: Functions decorated with @kbench.task that define evaluation logic
LLM interaction: A unified API (llm.prompt()) for prompting models with conversation history management
Validation: Deterministic assertions and LLM-as-judge evaluation for verifying outputs
Dataset evaluation: Batch execution over pandas DataFrames with parallel processing
Result persistence: Serialization to .task.json and .run.json files for reproducibility and leaderboard integration
The framework is designed for use within Kaggle notebooks, where it integrates with Kaggle's model proxy and leaderboard infrastructure, but can also be configured for local development.

Sources: 
README.md
1-11
 
documentation/cookbook.qmd
1-6

System Architecture
The framework is organized into seven major subsystems that work together to provide a complete benchmarking solution:


































Subsystem Responsibilities:

Subsystem	Purpose	Key Code Entities
User Interface Layer	Notebook integration and rendering	@kbench.task decorator, panel.PanelUI, ChatDisplay, RunDisplay
Core Benchmarking Framework	Task execution and validation	Task class 
src/kaggle_benchmarks/task.py
 task.run(), task.evaluate()
LLM Integration Layer	Model proxy and interaction	LLMChat 
src/kaggle_benchmarks/llm.py
 OpenAILLM, GenAILLM, build_httpx_client()
Conversation Management	Chat state and history	Chat 
src/kaggle_benchmarks/chats.py
 Message, LLMMessage, contexts.enter()
Content & Tools	Multimodal I/O and execution	ImageContent 
src/kaggle_benchmarks/images.py
 script_runner.run_code(), DockerContainer
Data Persistence	Serialization and leaderboard	prepare_task(), dump_task(), prepare_run(), dump_run() 
src/kaggle_benchmarks/serialization.py
Infrastructure	Cross-cutting concerns	hishel caching, config module, pytest tests
Architectural Patterns:

Actor-based LLM interactions: Stateless LLMChat actors interact with stateful Chat objects
Context managers: chats.new() and contexts.enter() provide chat isolation and lifecycle management
Decorator-based task definition: @kbench.task captures function metadata and return types
Protobuf serialization: Standardized .task.json and .run.json formats for platform integration
HTTP caching: UnconditionalCacheTransport with hishel reduces costs during development
Sources: 
src/kaggle_benchmarks/task.py
 
src/kaggle_benchmarks/llm.py
 
src/kaggle_benchmarks/chats.py
 
src/kaggle_benchmarks/serialization.py
 
src/kaggle_benchmarks/utils.py

Core Components and Code Entities
The framework consists of several tightly integrated components. This diagram maps conceptual abstractions to their concrete implementations:




































Key Code Entities:

Entity	File Path	Attributes / Methods	Purpose
Task	
src/kaggle_benchmarks/task.py
_fn, _name, _return_type, run(), evaluate()	Wraps user functions as executable benchmark tasks
LLMChat	
src/kaggle_benchmarks/llm.py
prompt(), respond(), abstract base class	Actor interface for LLM interactions
OpenAILLM	
src/kaggle_benchmarks/llm.py
_client: openai.OpenAI	OpenAI API implementation of LLMChat
GenAILLM	
src/kaggle_benchmarks/llm.py
_client: genai.GenerativeModel	Google GenAI implementation of LLMChat
Chat	
src/kaggle_benchmarks/chats.py
_messages, _parent, add_message()	Maintains conversation history and state
Message	
src/kaggle_benchmarks/messages.py
_sender: Actor, _content, _meta	Represents a single message in conversation
LLMMessage	
src/kaggle_benchmarks/messages.py
_usage, _tool_calls, _thinking	Extended message with LLM-specific metadata
Run	
src/kaggle_benchmarks/run.py
task_name, llm, result, assertions, messages	Captures single task execution state
Runs	
src/kaggle_benchmarks/runs.py
runs: list[Run], as_dataframe()	Collection of runs with aggregation methods
AssertionResult	
src/kaggle_benchmarks/assertions.py
passed, expectation, actual, expected	Records assertion validation outcome
Global Module-Level Objects:

Object	Type	Source	Purpose
kbench.llm	LLMChat instance	
src/kaggle_benchmarks/__init__.py
Default LLM (configured via LLM_DEFAULT env var)
kbench.judge_llm	LLMChat instance	
src/kaggle_benchmarks/__init__.py
Judge LLM (configured via LLM_DEFAULT_EVAL)
kbench.llms	dict[str, LLMChat]	
src/kaggle_benchmarks/__init__.py
Dictionary of all available models (from LLMS_AVAILABLE)
Sources: 
src/kaggle_benchmarks/task.py
 
src/kaggle_benchmarks/llm.py
 
src/kaggle_benchmarks/chats.py
 
src/kaggle_benchmarks/messages.py
 
src/kaggle_benchmarks/run.py
 
src/kaggle_benchmarks/runs.py
 
src/kaggle_benchmarks/assertions.py
 
src/kaggle_benchmarks/serialization.py

End-to-End Execution Flow
The following diagram traces a benchmark's complete lifecycle from task definition through leaderboard publication:








































Execution Pipeline Stages:

Task Definition (
src/kaggle_benchmarks/task.py
):

User function wrapped with @kbench.task decorator
Task object captures _fn, _name, _return_type from function signature
Execution Mode Selection:

Single Run: task.run() executes once with provided arguments
Dataset Evaluation: task.evaluate() runs over DataFrame rows using joblib.Parallel
LLM Interaction (
src/kaggle_benchmarks/llm.py
 
src/kaggle_benchmarks/utils.py
):

llm.prompt() sends requests through build_httpx_client()
HTTP client uses hishel caching via UnconditionalCacheTransport
Requests routed to MODEL_PROXY_URL which forwards to OpenAI/GenAI APIs
Response Processing (
src/kaggle_benchmarks/prompting.py
):

process_response_content() handles text/streaming responses
Structured output parsed via schema parameter
Image content resolved from URLs or Base64
Validation (
src/kaggle_benchmarks/assertions.py
):

Built-in assertions: assert_contains_regex(), assert_equal(), etc.
Judge evaluation: assess_response_with_judge() creates isolated chat context
Returns AssertionResult objects with passed, expectation, actual fields
Result Capture (
src/kaggle_benchmarks/run.py
 
src/kaggle_benchmarks/runs.py
):

Single runs → Run object with timing, assertions, messages
Multiple runs → Runs collection with as_dataframe() method
Serialization (
src/kaggle_benchmarks/serialization.py
):

prepare_task() extracts source code via inspect.getsource()
prepare_run() flattens chat histories to Protobuf Conversation messages
dump_task() and dump_run() write JSON files
merge_results_from_runfiles() aggregates statistics across runs
Platform Integration:

%choose magic command designates task for leaderboard
Notebook save triggers benchmark entity creation
Results displayed on public Kaggle leaderboard
Sources: 
src/kaggle_benchmarks/task.py
 
src/kaggle_benchmarks/llm.py
 
src/kaggle_benchmarks/utils.py
 
src/kaggle_benchmarks/serialization.py
 
src/kaggle_benchmarks/assertions.py
 
src/kaggle_benchmarks/run.py
 
src/kaggle_benchmarks/runs.py

Key Features
Task Definition
Tasks are defined using the @kbench.task decorator on Python functions. The function receives an llm parameter and optional task-specific parameters. Return type annotations determine how results are scored on the leaderboard.

Supported Return Types:

bool: Pass/Fail evaluation
float or int: Numerical score
tuple[int, int]: Count format (e.g., (8, 10) for 8/10 correct)
tuple[float, float]: Value with confidence interval
None: Evaluation based solely on assertions
Sources: 
documentation/cookbook.qmd
141-157
 
README.md
22-29

LLM Interaction
The framework provides three LLM access points:

kbench.llm: Default model for task execution (configured via LLM_DEFAULT)
kbench.judge_llm: Model for evaluation/judging (configured via LLM_DEFAULT_EVAL)
kbench.llms[model_id]: Dictionary for accessing specific models
The llm.prompt() method supports:

Plain text generation
Structured output via schema parameter (dataclasses, Pydantic models)
Multimodal inputs via image parameter
Tool calling via tools parameter
Sources: 
README.md
22-29
 
documentation/cookbook.qmd
160-179
 
local_development.md
41-44

Conversation Management
The framework uses an actor-based architecture where stateless LLMChat actors interact with stateful Chat objects. By default, llm.prompt() maintains conversation history in the current Chat context automatically.

Context Management Operations:

kbench.chats.new(name): Creates isolated conversation for side-tasks (e.g., judge evaluation)
kbench.chats.fork(name): Branches from current chat's history
contexts.enter(chat=...): Switches active chat context for multi-agent scenarios
Key Classes:

Chat 
src/kaggle_benchmarks/chats.py
: Stores _messages, _parent reference, conversation metadata
Message 
src/kaggle_benchmarks/messages.py
: Base class with _sender, _content, _meta
LLMMessage 
src/kaggle_benchmarks/messages.py
: Extends Message with _usage, _tool_calls, _thinking
Actor 
src/kaggle_benchmarks/actors.py
: Base for User, System, LLMChat with name, role, avatar
Sources: 
src/kaggle_benchmarks/chats.py
 
src/kaggle_benchmarks/contexts.py
 
src/kaggle_benchmarks/messages.py
 
src/kaggle_benchmarks/actors.py
 
documentation/cookbook.qmd
242-294

Assertion System
Two validation approaches are available:

Deterministic Assertions:

assert_contains_regex(pattern, text, expectation): Pattern matching
assert_equal(expected, actual, expectation): Exact equality
assert_true(condition, expectation): Boolean validation
assert_in(element, collection, expectation): Membership checks
LLM-as-Judge:

assess_response_with_judge(criteria, response_text, judge_llm, prompt_fn=None, output_schema=None): Evaluates responses against natural language criteria using a judge LLM
Sources: 
documentation/cookbook.qmd
9-139
 
README.md
27-29

Dataset Evaluation
The task.evaluate() method executes a task over every row in a pandas DataFrame, passing row columns as function arguments. It returns a Runs object with methods for aggregation:

runs.as_dataframe(): Convert to pandas DataFrame
Automatic metrics calculation (accuracy, standard deviation, etc.)
Multiple models can be evaluated simultaneously by passing a list to the llm parameter.

Sources: 
documentation/cookbook.qmd
199-236
 
cookbook.md
264-314

Tools and Extensions
Python Code Execution (
src/kaggle_benchmarks/tools/python.py
):

extract_code(text, lang='python'): Extracts code blocks from markdown responses using extract_code_block() from 
src/kaggle_benchmarks/utils.py
script_runner.run_code(code, timeout=30): Executes Python code in subprocess, returns CodeExecutionResult with stdout, stderr, return_code
Docker Container Execution (
src/kaggle_benchmarks/tools/docker_container.py
):

DockerContainer(image, ...): Context manager for isolated code execution
Mounts volumes, captures output, automatic cleanup
Tool Function Calling:

Pass Python functions to llm.prompt(..., tools=[func]) parameter
LLM can invoke functions with type-checked arguments
Results fed back to LLM for final response generation
Currently experimental, works best with GenAI API
Multimodal Support (
src/kaggle_benchmarks/images.py
):

from_url(url): Creates ImageURL object
from_path(path): Reads file and creates ImageBase64 object
from_base64(data, format='jpeg'): Creates ImageBase64 from string
from_array(array, format='jpeg'): Converts NumPy array to ImageBase64
from_image_url(image_url): Converts ImageURL → ImageBase64 by downloading
Behavioral Differences:

llm.prompt(..., image=img): Auto-converts URLs to Base64 for compatibility
user.send(img): Sends raw URLs, useful for testing native URL support
Sources: 
src/kaggle_benchmarks/tools/python.py
 
src/kaggle_benchmarks/tools/docker_container.py
 
src/kaggle_benchmarks/images.py
 
src/kaggle_benchmarks/utils.py
 
documentation/cookbook.qmd
408-449

Installation and Setup
Kaggle Notebook (Recommended)
The library is pre-installed in Kaggle notebooks created at https://www.kaggle.com/benchmarks/tasks/new. No additional setup is required.

Sources: 
README.md
32-42

Local Development
For local development:

Prerequisites: Python 3.11+, Git, uv

Clone and install:

git clone https://github.com/Kaggle/kaggle-benchmarks.git
cd kaggle-benchmarks
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uv pip install -e .
Configure .env file:

MODEL_PROXY_URL=https://mp-staging.kaggle.net/models/openapi
MODEL_PROXY_API_KEY={your_token}
LLM_DEFAULT=google/gemini-2.5-flash
LLM_DEFAULT_EVAL=google/gemini-2.5-pro
LLMS_AVAILABLE=anthropic/claude-sonnet-4,google/gemini-2.5-flash,meta/llama-3.1-70b,google/gemini-2.5-pro
PYTHONPATH=src
The MODEL_PROXY_API_KEY provides access to LLMs through Kaggle's model proxy. The models listed in LLMS_AVAILABLE must be authorized for your API key.

Sources: 
README.md
32-42
 
local_development.md
1-54

Basic Usage Pattern
A typical benchmark follows this structure:

import kaggle_benchmarks as kbench
 
@kbench.task(name="example_task")
def example_task(llm, question: str, expected_answer: str) -> bool:
    # 1. Prompt the LLM
    response = llm.prompt(question)
    
    # 2. Validate the response
    kbench.assertions.assert_contains_regex(
        f"(?i){expected_answer}", 
        response,
        expectation="Response should contain the expected answer"
    )
    
    # 3. Return result (optional)
    return expected_answer.lower() in response.lower()
 
# Execute single run
example_task.run(kbench.llm, question="What is 2+2?", expected_answer="4")
 
# Execute over dataset
import pandas as pd
df = pd.DataFrame([
    {"question": "What is 2+2?", "expected_answer": "4"},
    {"question": "What is the capital of France?", "expected_answer": "Paris"}
])
results = example_task.evaluate(llm=[kbench.llm], evaluation_data=df)
print(results.as_dataframe())
For publishing to Kaggle leaderboards, add %choose example_task in the final notebook cell before saving.

Sources: 
README.md
47-68
 
documentation/cookbook.qmd
9-28
 
documentation/cookbook.qmd
181-194

File Outputs and Leaderboard Integration
Task execution generates JSON files using Protobuf schemas for platform integration:

File Type	Format	Generated By	Purpose
.task.json	{task_name}.task.json	dump_task() 
src/kaggle_benchmarks/serialization.py
Task metadata: name, version, source code, return type, creation timestamp
.run.json	{task_name}-{run_id}.run.json	dump_run() 
src/kaggle_benchmarks/serialization.py
Execution results: conversations, assertions, timing, token usage
aggregated.run.json	{task_name}-aggregated.run.json	merge_results_from_runfiles()	Statistical aggregation: means, confidence intervals, pass rates
Protobuf Message Types (
src/kaggle_benchmarks/protos/
):

BenchmarkTaskVersion: Task definition with source code
BenchmarkTaskRun: Single execution with state and timestamps
Conversation: Flattened request-response pairs with metrics
ModelRequest: Individual LLM request with contents and usage
BenchmarkTaskRunResult: Typed results (numeric, boolean, dictionary)
BenchmarkTaskRunAssertion: Assertion outcomes linked to conversation IDs
Serialization Process (
src/kaggle_benchmarks/serialization.py
):

prepare_task(): Extracts function source via inspect.getsource(), identifies subtasks
prepare_run(): Flattens nested Chat objects into Conversation protobuf messages
prepare_conversations(): Aggregates token usage at request and conversation levels
prepare_results(): Converts Python return values to typed protobuf messages
prepare_assertions(): Links assertions to specific conversation requests via ConversationRequestIdentifier
Leaderboard Integration:

%choose task_name magic in final cell designates primary task
Saving notebook version triggers platform processing
Kaggle reads .task.json + .run.json files
Benchmark entity created with task definition
Results aggregated and displayed on public leaderboard
Models ranked by performance metrics
Sources: 
src/kaggle_benchmarks/serialization.py
 
README.md
40-42
 
documentation/cookbook.qmd
181-194

Next Steps
Quick Start Guide: Step-by-step tutorial for writing your first benchmark
Core Concepts: Deep dive into Task, LLM, Chat, Actor, Run, and Assertion abstractions
Task Definition & Execution: Comprehensive guide to the @kbench.task decorator and execution patterns
LLM Interaction: Complete reference for prompting, structured output, and conversation management
Assertions & Validation: Overview of assertion types and LLM-as-judge evaluation
Ask Devin about Kaggle/kaggle-benchmarks

Fast

