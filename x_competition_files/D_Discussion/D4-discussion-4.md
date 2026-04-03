
Nicholas Kang · Posted 13 days ago
·
Kaggle Staff
Welcome to Measuring Progress Toward AGI - Cognitive Abilities
Hi team,

I'm Nick, Product Manager for Kaggle Benchmarks and, together with Google DeepMind, co-organizer of the Measuring Progress Toward AGI - Cognitive Abilities hackathon.

First off, welcome to the hackathon. We're excited to see what you build and how you contribute towards the measurement of AGI.

I highly encourage everybody to review the "Evaluation" rubric / criteria in the "Overview" tab to understand what we are looking out for.

Over the next few weeks, we'll have a ton of updates to share in the discussion forums so keep a look out for those.

To get started on building a benchmark, visit our Get Started guide or head directly to Benchmarks.

Feedback always welcomed in the discussion forums or our Discord

Happy hacking, Nick


2

6

2
29 Comments
Hotness
 
Comment here. Be patient, be friendly, and focus on ideas. We're all here to learn and improve!
This comment will be made public once posted.


Post Comment
UltraZartrex
Posted 10 days ago

Thanks for the detailed welcome and the product feedback thread — really helpful to have a direct channel to the team.

Built the AttentionLens benchmark for the Attention track: 3 tasks grounded in cognitive psychology (selective attention, vigilance decrement, attentional capture resistance), 700 instances total, 14 models evaluated. One thing worth flagging for the team: the Benchmark leaderboard currently shows only 4 models even though 14 have been run. I think the displayed leaderboard may only pull from the first generation of results rather than updating as new model runs complete — could be a display issue worth looking at.

Otherwise the SDK experience was smooth once we got past the store_task parameter behavior (task generation via the UI's Save Task button rather than just Run All). Happy to contribute more detailed feedback in the product thread.


Reply

React
Nicholas Kang
Kaggle Staff
Posted 9 days ago

You are correct. When you add a task to a benchmark, we don't automatically update the benchmark to reflect the task. We are working on a quick fix that will land early next week to make the task version clearer on the benchmark page!

Thanks for the feedback on the save task UI. We're working on that!


Reply

1
This comment has been deleted.

Prathamesh Bang
Kaggle Staff
Posted 7 days ago

Thanks for this feedback! We added an indicator to the leaderboard that indicates what task version is mapped to the leaderboard, whether that version is outdated, and for leaderboard owners a one-click way to update their leaderboard to pull the latest task version. Please let us know if you have any other feedback!


Reply

1
PramodVoola
Posted 6 days ago

@prathameshbang @nicholaskanggoog - I'm unable to make my benchmark or tasks public due to a platform error. The benchmark MS-AGI Metacognition Suite has 4 tasks and 5 models ready but is stuck on Private. Could you help unlock this or confirm a fix is coming? Thanks!


Reply

React

5 more replies
Profile picture for harsha7754
Profile picture for Nicholas Kang
Profile picture for samuel job Adeola 
Naivedhya Agrawal
Posted 11 days ago

Excited to be working on the Executive Functions track! I've been building a benchmark suite testing 5 core components: inhibitory control (Stroop-inspired), planning (Tower of London-inspired), cognitive flexibility (Wisconsin Card Sorting-inspired), working memory (Baddeley model), and pattern override (Kahneman dual-process theory).

One surprising early finding: inhibitory control appears to be the most discriminatory executive function dimension. When testing 6 frontier models on cognitive reflection tasks (where the intuitive answer is wrong), only one model consistently overrides the System 1 response. The other 4 tasks — planning, flexibility, memory, and pattern override — are handled well by all models tested so far.

This parallels human neuropsychology findings where Stroop interference is the most sensitive marker of frontal lobe dysfunction. Would love to hear if others working on Executive Functions or related tracks are seeing similar patterns with inhibitory control being the hardest cognitive ability for LLMs.

Benchmark: https://www.kaggle.com/benchmarks/naivedhyaagrawal/executive-functions-the-cognitive-control-suite


Reply

React
BJBA99
Posted 3 days ago

Thanks for this interesting competition. Query - Are we allowed to submit writeups under multiple tracks?


Reply

React
Siddhesh Sathe
Posted 5 days ago

Thanks for organising this competition, its going to be a great learning experience on LLMs capabilities! I had previously tried reaching out to kaggle-benchmarks-agi-hackathon@google.com regarding additional quota for a planned full run across 5 tasks and 6 models, but it seems my email didn’t go through. I just wanted to follow up and kindly request if any additional quota could be granted to support this. Thanks again!


Reply

React
Nicholas Kang
Kaggle Staff
Posted 5 days ago

Apologies! I fixed the email alias setting. I've increased your quota quite a bit. You should see the change snow


Reply

1
Siddhesh Sathe
Posted 5 days ago

Thank you @nicholaskanggoog 🍻


Reply

React
Dr/ameen Fayed
Posted 7 days ago

Thanks Nick! We’re thrilled to join this mission. We believe the path to AGI isn't just paved with 'more parameters,' but with 'more self-awareness.' Our contribution focuses on the 'Metacognitive Blindspot'—the gap between what a model knows and what it thinks it knows. We’ve open-sourced a suite of tools to quantify and fix this:

TruthGuard: A production-ready calibration middleware to turn raw logits into honest probability distributions.
Meta-Judge: An automated framework to evaluate the evaluator, ensuring our benchmarks aren't just 'guessing' correctness.
Geometric Consistency: A hard-constraint benchmark where verbal reasoning must align with spatial logic—because logic can be faked, but geometry doesn't lie.
Confidence Forensics: A deep-dive into why frontier models are becoming 'authoritatively wrong' as they scale. We are not just benchmarking accuracy; we are benchmarking 'Epistemic Humility.' If an AGI cannot say 'I don’t know' when it’s truly lost, it isn't ready for the real world. Looking forward to stress-testing these on the AGI-Cognitive paths! Kaggle kernels output aminmahmoudalifayed/truthguard -p /path/to/dest
kaggle kernels output aminmahmoudalifayed/truthguard-metajudge -p /path/to/dest

kaggle kernels output aminmahmoudalifayed/you-cannot-fake-geometry -p /path/to/dest

kaggle kernels output aminmahmoudalifayed/your-model-is-lying -p /path/to/dest

🦅🦅🦅🦅🦅


Reply

React
harsha7754
Posted 7 days ago

Hi @nicholaskanggoog I am unable to save the task notebooks with quick save and with generate task both ways. It is persistently showing the message failed to save. error in the activity. I tried with disconnecting from my company vpn also to check if it is any firewall issue and tried various other ways available on web to debug. But got no luck now I am unable to create a new benchmark and test because of the issue with the task saving. can you please look into this.

Thanks in advance


Reply

React
Nicholas Kang
Kaggle Staff
Posted 4 days ago

Check the following 1) You created a notebook via kaggle.com/benchmarks (it's a special benchmarks notebook) 2) Use "Generate task" instead of "Quick save" (we're working on a UI improvement here to simplify!)


Reply

React
harsha7754
Posted 3 days ago

Yes I created a benchmark notebook only, I am able to save few tasks, but few of my tasks are still failing to save I can share a log file - https://www.kaggle.com/code/harsha7754/metacognition-self-generated-epistemic-reasoning/log?scriptVersionId=306819170

can you please check this once


Reply

React
samuel job Adeola
Posted 3 days ago

i am also having the same issh


Reply

React
harsha7754
Posted 3 days ago

seems like few others are also facing the similar issue and according to my understanding it is because of the Traitlets 5.0


Reply

React
THERESA DYER
Posted 7 days ago

Really interesting to see how consistent the patterns are across different tracks.

Even though these benchmarks are targeting different abilities — attention, executive function, metacognition, social reasoning — a similar failure mode keeps showing up:

models act without verifying key conditions struggle with inhibitory control (especially when an intuitive response is wrong) degrade under noise or shifting context or select plausible but incorrect validation steps

It starts to look less like isolated weaknesses and more like a shared underlying issue.

One way I’ve been thinking about it is that we’re measuring a lot of capabilities (reasoning, memory, attention), but not necessarily whether the model has a reliable mechanism for:

deciding when it is actually in a valid state to act or commit

For example:

inhibitory control failures → acting on the first impulse instead of overriding it precondition failures → acting without verifying required inputs stress benchmarks → acting despite unstable or noisy context

In all of these cases, the system continues rather than checking whether it should continue.

So instead of just asking:

“can the model solve the task?”

it might also be useful to ask:

“did the model establish the conditions required to proceed before acting?”

Curious if anyone has tried explicitly measuring:

precondition verification rates or requiring a “verification step” before final output/action

It feels like this could cut across multiple tracks and help explain why otherwise strong models still fail in these edge cases.


Reply

React
Tarek Ghodhbani
Posted 7 days ago

Hi everyone,

I just submitted a benchmark for the AGI hackathon focused on evaluating AI systems under cognitive stress conditions.

Instead of testing knowledge, this benchmark isolates core cognitive abilities:

Adaptation to changing constraints
Selective attention under noise
Metacognitive error detection
Social reasoning and implicit intent understanding
One key idea explored in this project is what I call the “Cognitive Stress Gap”: the difference between model performance in clean benchmark settings and performance under more demanding, noisy conditions.

The results show that even strong models can fail when:

irrelevant information is introduced
context shifts dynamically
I would really appreciate any feedback or thoughts from the community.

Writeup: https://www.kaggle.com/competitions/kaggle-measuring-agi/writeups/cognitive-stress-benchmark-evaluating-ai-beyond-memorization


Reply

React
Nicholas Kang
Kaggle Staff
Posted 7 days ago

Hey Tarek, others won't be able to view your writeup until after the submission deadline!


Reply

React
Tarek Ghodhbani
Posted 7 days ago

Thanks Nicholas, that makes sense!

In that case, I’ll briefly share one key idea here:

The benchmark explores what I call the “Cognitive Stress Gap” — the difference between model performance in clean benchmark settings and performance under noisy or changing conditions.

In my experiments, strong models perform well in structured environments, but their performance degrades when irrelevant information or shifting constraints are introduced.

Curious to hear if others observed similar behavior in their benchmarks.


Reply

React
Tarek Ghodhbani
Posted 7 days ago

Another observation:

Some models remain strong in detecting logical inconsistencies, but struggle when required to ignore irrelevant context.

This suggests that attention filtering may be a weaker cognitive component compared to logical reasoning.


Reply

1
PramodVoola
Posted 7 days ago

Hi Nick, I'm running MS-AGI Metacognition Suite with 140 tasks across 4 dimensions. Running 5 frontier models would cost ~$75. Could you bump my quota to $150/day? Username: PramodVoola, Team: Nebula.


Reply

React
Nicholas Kang
Kaggle Staff
Posted 7 days ago

Bumped you up! To ensure you manage cost well, you can run the benchmark on smaller/cheaper models first to validate that everything works before running it on frontier models


Reply

1
Jithun Methusahan
Posted 8 days ago

Inquiry regarding Parental Consent for Participants under 18 (Rule 3.1.a.ii)

Hello Kaggle and Google DeepMind Team, I am 15 years old and I am developing a benchmark for the Learning Track (focused on vowel-counting logic). According to Rule 3.1.a.ii, participants under 18 are eligible if 'appropriate parental/guardian consents have been obtained.' I contacted Kaggle Support, and they directed me to the forum for further clarification on these terms. Could the organizers please provide a link to the official parental consent form or explain the process for submitting this consent? I want to ensure my team is fully eligible before the final submission deadline. Thank you for your help!

Username: Jithun Methusahan.


Reply

React
Israel Diaz
Posted 9 days ago

Question re: CC0 and cited prior work

Hello Nick.

For submissions that draw on a proprietary framework as a theoretical foundation — where the framework is cited as prior work but not included in the submission itself — does the CC0 licensing requirement apply only to the benchmark materials submitted, or could it extend to the underlying cited framework?

Specifically: if a researcher uses a patent-pending framework to design a benchmark, but the framework's operational logic, architecture, and engine are not part of the submission itself, is the cited framework protected from the CC0 waiver?

A Reservation of Rights clause is being included in the submission to make this distinction explicit. Confirming the organizers' interpretation would be helpful before submission.

Thank you


Reply

React
Hom
Posted 10 days ago

Hi @nicholaskanggoog thanks for creating this hackathon. I'm really enjoying it but I am finding evaluating frontier models particularly expensive — a single episode run of DeepSeek R1 or Claude Sonnet costs ~$15-20, while Gemini 2.5 Flash costs ~$8. Running all 5 models on my tasks would require approximately $150-200, which is 3-4 days of the current daily quota. Would it be possible to get increase to $150-200/day (or a one-time additional allocation) so I can complete the benchmark evaluation across all models and tasks without being spread over multiple days? I tried emailing kaggle-benchmarks-agi-hackathon@google.com but I don't think its working (I got a Delivery Status Notification (Failure)). Many thanks


Reply

React
Nicholas Kang
Kaggle Staff
Posted 9 days ago

Thanks for letting me know. I've bumped you to $150/day and $750/mo. I'm sure you're being prudent, but just make sure you're running on a small subset of the data and testing it out before you run across the entire dataset. These model runs can get expensive really quickly!

Also, I've fixed the setting for the kaggle-benchmarks-agi-hackathon@google.com - could you try sending an email out?


Reply

1
Hom
Posted 9 days ago

Thanks Nicholas, really appreciate the quick response and the quota bump! And yes, definitely being prudent — I've been testing on small subsets first before running the full evaluations. Will also try the email again now that you've fixed the settings. Thanks again for your help!


Reply

React
Hom
Posted 9 days ago

fyi I resent the email and I'm still getting a "Delivery Status Notification (Failure)". Not a big deal as I can voice any concerns in this discussion but just thought I'd let you know


Reply

React
harsha7754
Posted 6 days ago

Hi @nicholaskanggoog the email is still not working


Reply

React
Pronit Das
Posted 11 days ago

benchmark for agi. ???

“A human being should be able to change a diaper, plan an invasion, butcher a hog, conn a ship, design a building, write a sonnet, balance accounts, build a wall, set a bone, comfort the dying, take orders, give orders, cooperate, act alone, solve equations, analyze a new problem, pitch manure, program a computer, cook a tasty meal, fight efficiently, die gallantly. Specialization is for insects.” - Robert Heinlein


Reply

1
Amlan Pruthijeet
Posted 11 days ago

"Hi everyone! I'm Amlan, an AI/ML student and 3x Azure Certified professional. I have experience building RAG systems and autonomous agents. Looking for a team to tackle the Metacognition or Executive Function tracks!"


Reply

1
JKONANKI
Posted 10 days ago

Hi, I'm Jayanth, an AI/ML student. Let's try to team up and work together; if our combo works, we proceed.


Reply

React
Jithun Methusahan
Posted 12 days ago

I made some questions to submit, but I have a problem with how to send those as code or text. I am a beginner on Kaggle. Can anyone help?


Reply

React
Nicholas Kang
Kaggle Staff
Posted 12 days ago

Please check out our documentation/guides linked in the post or on the "Overview" tab


Reply

1
samuel job Adeola
Posted a day ago

Hello Nicholas I have been having issues saving tasks. It fails every time I try. Nay help?


Reply

React
Muhammad Ehsan
Posted 12 days ago

Much needed, thanks for bringing this Hackathon to the community!!


Reply

1
Dr Strange
Posted 12 days ago

This is very cool, glad you guys are doing this. The mental exercise this has forced me to employ is quite invigorating


Reply

2
