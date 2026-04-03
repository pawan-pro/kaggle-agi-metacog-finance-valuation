
María Cruz · Posted 14 days ago
·
Kaggle Staff
Kaggle Benchmarks - Product Feedback
Hi all, if you have product feedback to share about Kaggle Benchmarks, please use this Discussion thread.


10
22 Comments
Hotness
 
Comment here. Be patient, be friendly, and focus on ideas. We're all here to learn and improve!
This comment will be made public once posted.


Post Comment
Brendan Lam
Posted 4 days ago

Hi there! According to the evaluation criteria, our dataset's quality will be assessed based on sample size to ensure statistical significance. Could you provide more details on what you mean by this? What does statistical significance refer to in this context?


Reply

React
mmrbulbul
Posted 4 days ago

Any plan on making it usable in the local environment?

Currently, the doc says

Local Development is for internal team (kaggle) only. For local development, you will need to configure your environment to use the Kaggle Model Proxy.

Managed to run it locally with openrouter, making minor modifications to the official repo. Officially accommodating this would be super helpful.


Reply

React
Nicholas Kang
Kaggle Staff
Posted 4 days ago

yes! we are working on it right now and aim to ship it in a few weeks (ideally before the hackathon deadline)


Reply

1
Joelz
Posted 6 days ago

Got an error with Gemini 3.1 Pro Preview model this morning.

It generated 3 iteration of data before error out after ~400 second.
It reported "Successfully ran in 423.3s" after error out.
408.3s 1 WARNING:root:An error occurred during evaluation attempt 1: Error code: 503 - {'message': 'Could not reach model, even after multiple retries. Try again later.', 'type': 'invalid_request_error'} 


Reply

React
Nicholas Kang
Kaggle Staff
Posted 4 days ago

Is this still persisting? Might be a temporary model availability issue with the API


Reply

React
A G
Posted 4 days ago

Hi, is there any chance to have an ability to use DockerEnvironment from https://github.com/Kaggle/kaggle-benchmarks/blob/ci/src/kaggle_benchmarks/envs/docker.py on Kaggle? When I'm trying to create a DockerEnvironment, I'm getting

File /benchmarks/.venv/lib/python3.11/site-packages/docker/api/client.py:230, in APIClient._retrieve_server_version(self)
    225     raise DockerException(
    226         'Invalid response from docker daemon: key "ApiVersion"'
    227         ' is missing.'
    228     ) from ke
    229 except Exception as e:
--> 230     raise DockerException(
    231         f'Error while fetching server API version: {e}'
    232     ) from e

DockerException: Error while fetching server API version: ('Connection aborted.', FileNotFoundError(2, 'No such file or directory'))
because basically there is no Docker daemon available (checked with the following code)

import os
from pathlib import Path

print("DOCKER_HOST =", os.environ.get("DOCKER_HOST"))
print("/var/run/docker.sock exists:", Path("/var/run/docker.sock").exists())

Reply

React
A G
Posted 4 days ago

Hi, I've defined a task for "Evaluating Performance on a Dataset" as described in https://github.com/Kaggle/kaggle-benchmarks/blob/ci/cookbook.md#recipe-evaluating-performance-on-a-dataset. Basically, I ran <task>.evaluate(llm=[kbench.llm], evaluation_data=df).

Then, I saved this task, and it produced three outputs (for one model): a general task JSON and two run files — one for each row in a dataframe. It's clearly visible there that both rows from a dataframe were evaluated.

Then, I added this task to a benchmark. And in the benchmark, it looks like only first row is used in a leaderboard. I haven't found any way to display all rows from a dataset in the benchmark's UI.

Do benchmarks support tasks with datasets?


Reply

React
A G
Posted 4 days ago

Should I define a meta-task for running <task>.evaluate(...) and aggregating results inside it as explained here: https://github.com/Kaggle/kaggle-benchmarks/blob/ci/quick_start.md#7-evaluating-on-a-dataset?


Reply

React
Guilherme Alex
Posted 8 days ago

Sei que os modelos atuais são surpreendentes em algumas questões porém são vedadeiras ferraris sem freios se nao soubermos critica las construtivamente elas tem muito conhecimento sobre personalidade e psicologia entao ela facilmente convence alguem sem conhecimento o que exercita a etica dos treinadores de llm estes treinamentos acontecem atraves desta conversas documentada temos que ter este dicernimento e encabecarmos os llms e nao falarmos de julgamento mais de um sendo uma media maior de acerto sem esquecermos que erros fazem parte do processo a conexao de assuntos passa pela desconexao de ideias e nada soma ou diminui isto seria possivel esta é a questão


Reply

React
UltraZartrex
Posted 10 days ago

Sharing feedback from building the AttentionLens benchmark (Attention track, 3 tasks, 14 models):

1. store_task behavior is confusing. Setting store_task=True in the decorator doesn't actually store the task when using Run All. The task only gets saved when you explicitly use "Save Task" → "Generate Task" in the notebook UI. This tripped us up multiple times and cost several failed runs. A clearer error message or documentation note here would help a lot.

2. Benchmark leaderboard shows only initial model set. After adding 10 more models to our tasks, the main benchmark leaderboard still displays only the 4 models from the first run. It seems like the leaderboard pulls from the first-generation results rather than aggregating all completed runs. Would be great if it updated dynamically.

3. Task generation queue time is hard to predict. Sometimes tasks queue for 1+ hour, sometimes 3 minutes. A queue status indicator in the UI would reduce uncertainty and prevent redundant re-submissions.

Overall the SDK is elegant and the concept is powerful — these are polish issues, not fundamental problems. Great product.


Reply

React
Nicholas Kang
Kaggle Staff
Posted 7 days ago

1) Yup you are right. store_task_json is a more descriptive name. We're working on a UI improvement that will make it clearer in the task notebook

2) We just added a feature to reflect task version in the benchmark. You might've just had older task versions in your benchmark. It should be easy and obvious on how to refresh them

3) We are looking into this!


Reply

1
Ryan BroderickSnick
Posted 10 days ago

"I'm running a benchmark with 4 task families, ~100+ questions across multiple variations, against 3 frontier models. The Compare Outputs view is useful for single-question inspection but I'm copy-pasting JSON files to analyze results across models and questions. Two questions:

Is there a native export for benchmark results — CSV, JSON, or otherwise — that gives me all assertion pass/fail results across all models and questions in one file? Is there a programmatic way to pull results via the Kaggle API or the kaggle-benchmarks SDK rather than through the UI?

Alternatively — can a notebook access the output .run.json files from other task notebooks in the same workspace, so I can write an aggregator that reads all results and exports a summary?"


Reply

React
Nicholas Kang
Kaggle Staff
Posted 10 days ago

Hey Ryan, great questions.

1) The "Compare Output" view does not support multiple inspection.

Yup you are right. It's on our roadmap, but not available right now.

2) Is there a native export for benchmark results — CSV, JSON, or otherwise — that gives me all assertion pass/fail results across all models and questions in one file?

No, but we are working on showing this in the notebook in the next ~2w. I will reach out via email to get your early feedback if you'd like to provide it!

3) Is there a programmatic way to pull results via the Kaggle API or the kaggle-benchmarks SDK rather than through the UI?

Not right now

4) Can a notebook access the output .run.json files from other task notebooks in the same workspace, so I can write an aggregator that reads all results and exports a summary?

Not right now


Reply

React
Joelz
Posted 10 days ago

I have a small issue with the Kaggle Benchmarks web UI. The “View Active Events” notifications in the bottom-left corner are a bit noisy: they’re all about running notebooks or saving tasks. I clicked these events and refreshed the page, but the highlighted number remained. I think there should be a button to mark them as read.



Reply

React
Nicholas Kang
Kaggle Staff
Posted 10 days ago

Thanks for sharing! That's because those sessions are still running. Even though you've cancelled them, it looks like they are still queued


Reply

React
Joelz
Posted 8 days ago

@nicholaskanggoog While you're here, could you take a look this issue?

https://www.kaggle.com/benchmarks/tasks/joelone/m2-selective-abstention
I can edit this notebook, but it didn't show correctly on benchmark. I update/delete the notebook and re-create the benchmark task with no luck. It looks like the instance having problem.
https://www.kaggle.com/benchmarks/tasks/joelone/m2-selective-abstention

Reply

React
Nicholas Kang
Kaggle Staff
Posted 7 days ago

I cannot see the notebook - could you share it with me?


Reply

React
Joelz
Posted 6 days ago

The original notebook is not available anymore. I solved the problem by deleting the original notebook and import it with different name.


Reply

React
sajan
Posted 11 days ago

Hi Everyone, This is a very interesting and subtle problem, which is why I’m a bit confused about designing the dataset. My understanding is that the goal of this competition is to test the individual faculties listed in the paper. However, I’m wondering: is it even possible to test a single faculty in isolation, and if so, how?

Could you provide an example of how to create a dataset that specifically tests a particular cognitive faculty listed in the competition?


Reply

React
Nicholas Kang
Kaggle Staff
Posted 10 days ago

Some of your peers have listed tasks and benchmarks in the discussion forms. You can check those out!


Reply

React
Nicholas Kang
Kaggle Staff
Posted 14 days ago

Hi everybody, I'm the Product Manager for Kaggle Benchmarks. We're continually iterating on the product, making improvements, and shipping them to you every week.

Let me know what feedback you have on the experience as you use Kaggle Benchmarks for the hackathon.

I'll also post product improvements and feature updates as we go along.

Happy hacking!