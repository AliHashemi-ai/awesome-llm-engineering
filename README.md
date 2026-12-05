<div align="center">

# 📚 Awesome LLM Engineering

**A curated list of resources for engineering LLMs, covering data, training, evaluation, inference and systems.**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![Website](https://img.shields.io/badge/Website-alihashemi--ai.github.io-blue)](https://alihashemi-ai.github.io)

</div>

- [Reading list](#reading-list)
- [My notes](#my-notes)
- [Resources](#resources)
- [About and contributions](#about-and-contributions)
- [License and attribution](#license-and-attribution)

## Reading list

**190 resources · 12 topics · 50 videos · 13 playlists**

[Interactive explorer in docs/index.html](https://github.com/AliHashemi-ai/awesome-llm-engineering/blob/main/docs/index.html) provides search, topic filters and card or list views. Prepared for local preview; GitHub Pages publication is pending.

Selected talks, papers, courses, books, documentation and tools, grouped by topic. Each entry shows one icon for its type, the title and a short note. Full lecture series link to their YouTube playlist. Within each subsection, free resources come first and paid ones are marked (paid). Titles follow the source pages; some are shortened for readability. All credit belongs to the original authors.

<table>
<tr>
<td width="33%"><a href="#courses-and-lectures"><strong>Courses and Lectures</strong></a><br><sub>30 resources</sub></td>
<td width="33%"><a href="#foundations-and-pretraining"><strong>Foundations and Pretraining</strong></a><br><sub>10 resources</sub></td>
<td width="33%"><a href="#data-and-synthetic-data"><strong>Data and Synthetic Data</strong></a><br><sub>7 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#evaluation-and-benchmarking"><strong>Evaluation and Benchmarking</strong></a><br><sub>28 resources</sub></td>
<td width="33%"><a href="#distributed-training-and-systems"><strong>Distributed Training and Systems</strong></a><br><sub>17 resources</sub></td>
<td width="33%"><a href="#post-training-sft-rlhf-rl"><strong>Post-training (SFT, RLHF, RL)</strong></a><br><sub>11 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#inference-and-serving"><strong>Inference and Serving</strong></a><br><sub>20 resources</sub></td>
<td width="33%"><a href="#compression-quantization-and-distillation"><strong>Compression, Quantization and Distillation</strong></a><br><sub>19 resources</sub></td>
<td width="33%"><a href="#agents"><strong>Agents</strong></a><br><sub>13 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#books"><strong>Books</strong></a><br><sub>11 resources</sub></td>
<td width="33%"><a href="#tools-and-libraries"><strong>Tools and Libraries</strong></a><br><sub>21 resources</sub></td>
<td width="33%"><a href="#channels-and-newsletters"><strong>Channels and Newsletters</strong></a><br><sub>3 resources</sub></td>
</tr>
</table>

### Courses and Lectures

#### LLM foundations

- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Stanford CS336: Language Modeling from Scratch](https://cs336.stanford.edu/)**: Course site with the schedule and materials for the Spring 2026 offering.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Stanford CS336: Language Modeling from Scratch (Spring 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)**: Full Spring 2026 lecture series, from tokenization to mid-training and post-training.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Stanford CME295: Transformers and Large Language Models (Autumn 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLakGfbKCei80)**: Full Autumn 2026 lecture series, from the Transformer to AI agents.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Stanford CS229: Building Large Language Models](https://www.youtube.com/watch?v=9vM4p9NN0Ts)**: Lecture on building ChatGPT-style models: pretraining, SFT and RLHF.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Neural Networks: Zero to Hero](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)**: Lecture series coding neural networks from scratch, including a decoder-only GPT step by step.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[LLM Course](https://github.com/mlabonne/llm-course)**: Roadmaps and Colab notebooks for LLM fundamentals, fine-tuning and applications.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Pretraining LLMs](https://www.deeplearning.ai/courses/pretraining-llms)**: Short course on data preparation, model configuration and evaluating a pretrained base model.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[How Transformer LLMs Work](https://www.deeplearning.ai/courses/how-transformer-llms-work)**: Short course on the transformer architecture behind LLMs, about 1 hour 44 minutes.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[CS25: Transformers United V6](https://web.stanford.edu/class/cs25/)**: Seminar on Transformer research with guest talks, including LLM reasoning and world models. Also: [recordings](https://web.stanford.edu/class/cs25/recordings/), [playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM).

#### Post-training and RL

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The Post-Training Course (with Nathan Lambert's RLHF Book)](https://www.youtube.com/playlist?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y)**: Free 21-video course on RLHF: reward models, PPO, DPO, RLVR, preference data and evals. Also: [course page](https://rlhfbook.com/course).
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Reinforcement Learning From Human Feedback](https://www.deeplearning.ai/courses/reinforcement-learning-from-human-feedback)**: Short course on tuning an LLM with RLHF using a reward model.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[LLMs from Scratch: Practical Engineering from Base Model to PPO RLHF](https://www.youtube.com/watch?v=p3sij8QzONQ)**: Long video that builds a language model and takes it through PPO-based RLHF.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Post-training of LLMs](https://www.deeplearning.ai/courses/post-training-of-llms)**: Short course on SFT, DPO and online RL; videos are free, labs need Pro.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)**: Five modules on SFT, RLHF, reward modeling, PPO, GRPO, LoRA and production pipelines.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Reinforcement Fine-Tuning LLMs With GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo)**: Reward functions, LLM judges for subjective tasks, reward hacking and the GRPO loss.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Stanford CS329H: Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/)**: Graduate course on learning from human preferences, including RLHF. Also: [Autumn 2024 lecture playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNm525zyAObP4al43WAifZz).
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Reinforcement Learning for LLMs](https://www.youtube.com/playlist?list=PLs8w1Cdi-zvbUan-KlgwKN2CycndyKXXS)**: Free playlist on RLHF, PPO, DPO, GRPO and KL divergence.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Build A Reasoning Model (From Scratch)](https://www.youtube.com/playlist?list=PLfrHAQCRxtUs)**: Eight-video coding course: evaluation, verifiers, inference-time scaling, GRPO and distillation.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Adding New Knowledge to LLMs (paid)](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-26+V1)**: One-day course: data curation, evaluation, continued pretraining, SFT, DPO and compression.

#### Efficiency, inference and systems

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[EfficientML.ai Course (MIT 6.5940, Fall 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLH7PIPKvCm38)**: Full efficient ML course: quantization, pruning, knowledge distillation and systems.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[MS&E 319: Efficient Generative Language Models](https://web.stanford.edu/class/msande319/)**: Autumn 2026 course on efficient pretraining, quantization, speculative decoding and post-training.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[AI Training and Inference](https://www.youtube.com/playlist?list=PLXrQ2OzD3YKA)**: Short playlist on ZeRO, FSDP, parallelism, LoRA, speculative decoding, distillation and serving.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Fast & Efficient LLM Inference with vLLM](https://www.deeplearning.ai/courses/fast-and-efficient-llm-inference-with-vllm)**: Short course on quantization, vLLM serving and benchmarking.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[CS2680 Modern AI Systems: Agents and System Optimizations](https://cs2680.seas.harvard.edu)**: Follows one agent from the agent loop down to batching, KV cache and serving.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Model Parallelism: Building and Deploying Large Neural Networks (paid)](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-07+V1)**: Instructor-led workshop on data, tensor and pipeline parallelism for large models.

#### Agent courses

- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Stanford CS329A: Self-Improving AI Agents](https://cs329a.stanford.edu/)**: Course page and reading list on test-time compute, verifiers, tool use and agent evals.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Stanford CS329A: Self-Improving AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLangBM27OtEA)**: The nine official lectures, from test-time compute and verification to agent evals.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/)**: Fall 2026 course on RAG, tool use, agent loops, data, evaluation and DSPy.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Stanford CS329Z: Engineering AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLPRcF5HR02_U)**: Full Autumn 2026 lectures: tool use, MCP, frameworks, multi-agent systems, optimization and agent evaluation.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction)**: Free course on building and evaluating agents.

### Foundations and Pretraining

#### Training recipes and pipelines

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[The Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)**: Playbook for training small LLMs end to end.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Everything I Learned Training Frontier Small Models](https://www.youtube.com/watch?v=fLUtUkqYHnQ)**: Data and post-training choices behind training small frontier models.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 35 Minutes, I'll Make LLM Pre-training Click Forever](https://www.youtube.com/watch?v=qLEBXkHb_w4)**: Short, focused overview of LLM pretraining.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Mastering LLM Techniques: Training](https://developer.nvidia.com/blog/mastering-llm-techniques-training/)**: Transformer training building blocks: tokenization, self-attention, FlashAttention and grouped-query attention.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Techniques for Efficient and Reproducible Foundation Model Pre-Training](https://www.youtube.com/watch?v=vHCVNr0uX_k)**: A pretraining workflow: data curation, mixture and ordering, and architecture iteration.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Understanding the end-to-end LLM training and inference pipeline](https://www.youtube.com/watch?v=V2L6hufE2X4)**: End-to-end pipeline from pretraining, SFT and RLHF to deployment, cost and GPU choice.

#### Architecture and scaling laws

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 2 Hours, I'll Make LLM Architectures Click Forever](https://www.youtube.com/watch?v=CRHeytFA65g)**: How decoder-only Transformers are built: attention variants, embeddings and modern LLM blocks.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556)**: Classic scaling-laws paper on compute-optimal pretraining.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325)**: When looping Transformer layers helps, with loop-specific adapters and parallel decoding.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[NVIDIA NeMo Accelerates LLM Innovation with Hybrid State Space Model Support](https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/)**: Pretraining and fine-tuning hybrid state space models with NeMo and Megatron-Core.

### Data and Synthetic Data

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[The Synthetic Data Playbook: Generating Trillions of the Finest Tokens](https://huggingface.co/spaces/HuggingFaceFW/finephrase)**: Playbook for turning web text into synthetic pretraining data, with the FinePhrase mix.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[What Makes Good Synthetic Pretraining Data](https://www.youtube.com/watch?v=Nk2HpRb1Vl4)**: Interview on what makes synthetic pretraining data useful. Also: [How to Generate Synthetic Pretraining Data?](https://www.youtube.com/watch?v=bKdc0vpezw8).
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Building Synthetic Data Pipelines for Open Research and Scalable AI Development](https://www.youtube.com/watch?v=s_o0myJzh30)**: The case for designing synthetic data on purpose, introducing NeMo Data Designer.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[How to Curate Text Data for LLM Pretraining with NVIDIA NeMo Curator](https://www.youtube.com/watch?v=3N-z1FgWbxw)**: Tutorial on cleaning, filtering, de-duplicating and redacting pretraining text.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[How to Create an LLM Dataset: FineWeb Overview](https://www.youtube.com/watch?v=vB9pHTZKoGQ)**: How FineWeb was built and how to build a pretraining dataset.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Optimizing Pretraining Data Mixes with LLM-Estimated Utility](https://huggingface.co/blog/WillHeld/utilimax-and-medu)**: Balancing utility, diversity and scale in pretraining mixes using LLM-estimated source utility.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Data Mixing for Large Language Models Pretraining: A Survey and Outlook](https://arxiv.org/abs/2604.16380)**: Survey of static and dynamic domain-sampling strategies for pretraining.

### Evaluation and Benchmarking

#### Evaluation methodology and LLM-as-judge

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Stanford CME295: Transformers and Large Language Models (Autumn 2025 lecture playlist)](https://www.youtube.com/playlist?list=PLoROMvodv4rOCXd21gf0CF4xr35yINeOy)**: Full Autumn 2025 lecture series; Lecture 8 covers LLM evaluation, from human ratings to benchmarks. Also: [Lecture 8: LLM Evaluation](https://www.youtube.com/watch?v=8fNP4N46RRo), [syllabus](https://cme295.stanford.edu/syllabus/2025/), [slides](https://cme295.stanford.edu/slides/fall25-cme295-lecture8.pdf).
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)**: Shows strong LLM judges agree closely with humans, and measures their biases.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[LLM Evaluation Needs a Real Science](https://www.youtube.com/watch?v=Fk7ro8YtUNA)**: Making LLM evaluation more rigorous than leaderboards.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[How to Benchmark Frontier LLM?](https://www.youtube.com/watch?v=CGjuKIppZSs)**: Practitioner discussion of how to benchmark frontier models.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Why benchmarking is hard](https://epoch.ai/gradient-updates/why-benchmarking-is-hard)**: Why two scores on the same benchmark are hard to compare.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 45 Minutes, I'll Make LLM Evaluation Click Forever](https://www.youtube.com/watch?v=5NCmJA8VoAE)**: How LLM benchmarks evolved, Goodhart's law and how to read a model launch table.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Build your own LLM Workshop (playlist)](https://www.youtube.com/playlist?list=PLweJS2YZCfkeXXdfCKGaxAhm2w8p0u1z6)**: 26-video workshop series building a small LLM from scratch; part 20 covers evaluation.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)**: How safety evaluations are designed, run and reported in practice.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Scaling FineWeb to 1000+ languages, Step 1: finding signal in 100s of evaluation tasks](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks)**: Screening hundreds of multilingual tasks for evals with reliable signal in small ablations.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Detecting Data Contamination in LLMs via In-Context Learning (CoDeC)](https://arxiv.org/abs/2510.27055)**: Flags training-data contamination by how in-context examples change model confidence.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Building Closed-Loop Evals for a Multimodal Agent at Scale](https://www.youtube.com/watch?v=31GUkCBD-Uc)**: Closed-loop evaluations for a multimodal agent running in production.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Complete Beginner's Course on AI Evaluations in 50 Minutes](https://www.youtube.com/watch?v=TL527yTpxlk)**: Introductory walkthrough of AI evals practice in about 50 minutes.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Evaluating LLM-based Applications](https://www.youtube.com/watch?v=2CIIQ5KZWUM)**: Evaluating applications built on LLMs, not only the models themselves.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The essentials of evaluating LLM systems](https://www.youtube.com/watch?v=pu4Yc1BQu6o)**: How to evaluate LLM systems in practice.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Mitigating LLM Hallucinations with a Metrics-First Evaluation Framework](https://www.youtube.com/watch?v=u1pNrsR1txA)**: A metrics-first framework for spotting hallucinations and related failures.

#### Guides and courses

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/)**: Practical FAQ on designing and running AI evals.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Evaluation Guidebook](https://huggingface.co/spaces/OpenEvals/evaluation-guidebook)**: Structured guidebook for LLM evaluation practice.
- <img src="assets/reading-list/icons/course.svg" alt="Course" height="20"> **[AI Evals For Engineers & PMs (paid)](https://maven.com/parlance-labs/evals)**: Cohort course on designing and running AI evals.

#### Agent evaluation

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[From Vibes to Production: Evaluating and Shipping AI Agents That Work 101](https://www.youtube.com/watch?v=qZj7sqmidqA)**: Why a faithfulness evaluator that sees the agent's sources beats a plain correctness judge.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)**: Agent eval structure, grader types, capability versus regression tests and non-determinism.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Benchtalks #1: Alex Shaw (Terminal-Bench, Harbor): Building the benchmark factory](https://www.youtube.com/watch?v=UCn5gG0haCI)**: How the Terminal-Bench and Harbor benchmark factory was built.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The Art & Science of Benchmarking Agents](https://www.youtube.com/watch?v=iNkFlCiij0U)**: How to design agent benchmarks.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Agentic Evaluations Workshop](https://www.youtube.com/watch?v=UxMZfbWI3LY)**: Workshop on evaluating agents.

#### Benchmarks and leaderboards

- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Humanity's First Exam: Measuring the Reliability Floor of LLMs](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)**: Simple prompts that measure consistent success on easy variants, not only pass@1. Also: [leaderboard](https://www.kaggle.com/benchmarks/deepmind/hfe/tasks).
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Learnings from Auditing Public Evaluations](https://www.primeintellect.ai/blog/auditing-public-evaluations)**: Broken graders, reward hacking and saturated public evals, with open fixes.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Intelligence Benchmarking (methodology)](https://artificialanalysis.ai/methodology/intelligence-benchmarking)**: Methodology behind an independent model leaderboard.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Berkeley Function Calling Leaderboard (BFCL) V4](https://gorilla.cs.berkeley.edu/leaderboard.html)**: Leaderboard and harness for tool and function calling. Also: [Gorilla repository](https://github.com/ShishirPatil/gorilla).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Terminal-Bench 2](https://github.com/harbor-framework/terminal-bench-2)**: Second major version of the Terminal-Bench agent benchmark. Also: [Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1).

### Distributed Training and Systems

#### Distributed training

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook)**: Guide from 4,000+ scaling experiments: data, tensor, pipeline, context and expert parallelism, ZeRO, kernels. Also: [walkthrough](https://www.youtube.com/watch?v=og8Y6z2xC0I), [talk](https://www.youtube.com/watch?v=_Ig6_gAgFaQ), [PyTorch Foundation talk](https://www.youtube.com/watch?v=8XXfOj-IUdY), [GPU MODE lecture](https://www.youtube.com/watch?v=1E8GDR8QXKw), [Stanford CS25 talk, adds MoE](https://www.youtube.com/watch?v=I5BKi32IEa8).
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Distributed LLM Training Explained: Data, Tensor and Pipeline Parallelism](https://www.youtube.com/watch?v=dHAEc9dmsF4)**: Training a 70B model on 512 GPUs: ZeRO, FSDP and what fails on long runs.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 1 Hour, I'll Make LLM Training Engines Click Forever](https://www.youtube.com/watch?v=lrEL8y8oy7c)**: How large-scale training stacks are put together.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://www.youtube.com/watch?v=gHaNUcS1_O4)**: Talk on the Megatron-LM paper for training on GPU clusters.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473)**: The standard paper on data, tensor and pipeline parallelism for LLM pretraining.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053)**: The 2019 paper that introduced Megatron-style intra-layer model parallelism.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[PipeDream: Fast and Efficient Pipeline Parallel DNN Training](https://arxiv.org/abs/1806.03377)**: Pipeline-parallel training paper with the 1F1B schedule later used for large LLMs.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Sequence Parallelism: Long Sequence Training from System Perspective](https://aclanthology.org/2023.acl-long.134/)**: Sequence (ring) parallelism for long-context training.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Efficiently Scale LLM Training Across a Large GPU Cluster with Alpa and Ray](https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/)**: How Alpa plans parallelism and Ray runs it across a GPU cluster.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[How Do You Train One Model on 16,000 GPUs?](https://wrightfunctions.com/articles/training-on-16000-gpus/)**: Practitioner account of large-scale training failures and coordination.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Training Foundation Models on a Full-Stack AMD Platform: Compute, Networking, and System Design](https://arxiv.org/abs/2511.17127)**: Case study of large MoE pretraining on MI300X GPUs: collectives, sizing and operations.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The Engineering Behind Training a 2 Trillion Parameter LLM](https://www.youtube.com/watch?v=yn4GGAtZ7QE)**: The engineering of very large-scale LLM training.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[DeepSpeed: All the tricks to scale to gigantic models](https://www.youtube.com/watch?v=pDGI668pNg0)**: DeepSpeed's methods for scaling training, including ZeRO.

#### Mixture of Experts

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Mixture of Experts Explained](https://huggingface.co/blog/moe)**: Sparse expert routing, load balancing and Switch Transformers; read before the handbook below.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost)**: Training MoE models with Megatron-LM: routing, expert parallelism and communication. Also: [section 3.2, who selects](https://huggingface.co/spaces/huggingface/moe-blogpost#s-3-2-who-selects).

#### GPUs and hardware

- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[How To Scale Your Model](https://jax-ml.github.io/scaling-book/)**: Systems book on LLM training and inference: accelerators, rooflines, communication and parallelism.
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[How to Think About GPUs](https://jax-ml.github.io/scaling-book/gpus/)**: The GPU chapter: architecture, networking and collectives.

### Post-training (SFT, RLHF, RL)

#### Overviews and talks

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 42 Minutes, I'll Make LLM Post-Training Click Forever](https://www.youtube.com/watch?v=5l3l9aEwHlo)**: SFT, chat templates, RLHF, DPO, RLVR, GRPO, distillation and tool use in one overview.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Introduction to LLM Post Training](https://www.youtube.com/watch?v=1pmyTnGOevU)**: Compact survey of LLM post-training.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Today's Most Impactful Post-Training Research Directions](https://www.youtube.com/watch?v=Ud4sQz-5TOk)**: Open problems in post-training, from character training to agentic RL environments.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Post-Training Is Where Models Are Made Now](https://www.the-information-bottleneck.com/p/post-training-is-where-models-are-a6d484e3)**: Why post-training now shapes most of a model's useful behavior.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[LLM Post-Training: A Deep Dive into Reasoning Large Language Models](https://arxiv.org/abs/2502.21321)**: Survey of post-training methods for reasoning models.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Reinforcement Learning, Kernels, Reasoning, Quantization & Agents (Full Workshop)](https://www.youtube.com/watch?v=OkEGJ5G3foU)**: RL and reward design for LLMs, plus kernels and very low-bit quantization.

#### RLHF and preference learning

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Reinforcement Learning with Human Feedback (RLHF), Clearly Explained!!!](https://www.youtube.com/watch?v=qPN_XZcJf_s)**: First-principles explainer of RLHF.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Reinforcement Learning: Mathematics and algorithms from MDPs to RLHF, InstructGPT, and DeepSeek-R1, with Python](https://zenodo.org/records/23996511)**: Free open textbook from MDPs to RLHF and reasoning-model RL. Also: [code](https://github.com/dipeshgautam2012/rl-book-project).
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 12 Minutes, and DPO Will Click Forever](https://www.youtube.com/watch?v=y2aBgSgbsIk)**: Short explainer of Direct Preference Optimization.

#### Reasoning, RL and fine-tuning

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[DeepSeek's GRPO (Group Relative Policy Optimization)](https://www.youtube.com/watch?v=xT4jxQUl0X8)**: How GRPO works, the method behind much recent reasoning-model post-training.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)**: Carefully configured LoRA can match full fine-tuning on post-training workloads. Also: [TRL reproduction guide](https://huggingface.co/docs/trl/main/en/lora_without_regret).

### Inference and Serving

#### Fundamentals

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)**: Prefill and decode, KV cache, attention optimizations, batching, quantization and speculative decoding.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The Engineering Behind LLM Inference: Inside the GPU](https://www.youtube.com/watch?v=cbEhkd4ZeKs)**: Why the GPU often waits on memory during token generation.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The Engineering Behind LLM Inference: Speculative Decoding and Long Context](https://www.youtube.com/watch?v=jLDyJqAOrmQ)**: Speculative decoding and long-context inference.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4)**: Short tour of llama.cpp, vLLM, SGLang, TensorRT-LLM and TGI.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Give Me 1 Hour, I'll Make LLM Inference Engines Click Forever](https://www.youtube.com/watch?v=I2QhfZ0aVmk)**: Inference engines, from KV cache and continuous batching to PagedAttention and speculative decoding.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[LLM Inference Handbook](https://handbook.modular.com/)**: Handbook on the main ideas in LLM inference and serving.
- <img src="assets/reading-list/icons/documentation.svg" alt="Documentation" height="20"> **[An Open Field Guide to Inference Engineering](https://docs.modelplane.ai/guides/inference-guide/)**: Practical guide to designing and operating LLM inference systems.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[LLM Inference Benchmarking: Fundamental Concepts](https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/)**: First of three posts on latency and throughput metrics for LLM inference. Also: [GenAI-Perf and NIM](https://developer.nvidia.com/blog/llm-performance-benchmarking-measuring-nvidia-nim-performance-with-genai-perf/), [Performance Tuning with TensorRT-LLM](https://developer.nvidia.com/blog/llm-inference-benchmarking-performance-tuning-with-tensorrt-llm/).
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[The KV Cache: Memory Usage in Transformers](https://www.youtube.com/watch?v=80bIUggRJf4)**: How the KV cache uses memory in transformers.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Mastering LLM Inference Optimization From Theory to Cost Effective Deployment](https://www.youtube.com/watch?v=9tvJ_GYJA-o)**: Inference optimization from theory through cost-aware deployment.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Optimizing LLM Training and Inference Performance on GPUs (Workshop)](https://www.youtube.com/watch?v=uV_aY2JDyc0)**: Workshop on GPU performance for training and inference.

#### vLLM and serving systems

- <img src="assets/reading-list/icons/documentation.svg" alt="Documentation" height="20"> **[vLLM documentation](https://docs.vllm.ai/en/latest/)**: Official documentation for the vLLM serving engine. Also: [Tool Calling](https://docs.vllm.ai/en/latest/features/tool_calling/), [Data Parallel Deployment](https://docs.vllm.ai/en/latest/serving/data_parallel_deployment/).
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Inside vLLM: Anatomy of a High-Throughput LLM Inference System](https://www.aleksagordic.com/blog/vllm)**: How vLLM is built, from scheduling and PagedAttention to the serving path.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Continuous batching from first principles](https://huggingface.co/blog/continuous_batching)**: Derives continuous batching from attention and the KV cache.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[vLLM Deep Dive: How PagedAttention, Continuous Batching and the V1 Engine Serve LLMs in Production](https://blog.shubhamtatvamasi.com/vllm-deep-dive-how-pagedattention-continuous-batching-and-the-v1-engine-serve-llms-in-production)**: Production look at PagedAttention, continuous batching and the vLLM V1 engine.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[How NVIDIA Dynamo Speeds Up LLM Inference with Disaggregated Serving](https://www.youtube.com/watch?v=7_h-024X7l8)**: Disaggregated prefill and decode serving with Dynamo.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[How to Reduce KV Cache Bottlenecks with NVIDIA Dynamo](https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo)**: KV-cache bottlenecks and how Dynamo addresses them.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Scaling Large MoE Models with Wide Expert Parallelism on NVL72 Rack Scale Systems](https://developer.nvidia.com/blog/scaling-large-moe-models-with-wide-expert-parallelism-on-nvl72-rack-scale-systems/)**: Wide expert parallelism for serving and scaling large MoE models on NVL72 racks.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Disaggregated Inference at Scale with PyTorch & vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/)**: Disaggregated prefill and decode serving with PyTorch and vLLM.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Interactive Tutorials on AI: Flow Matching, Diffusion, and Speculative Decoding](https://www.fast.ai/posts/2026-11-30-tutorials/)**: Interactive tutorials; the speculative decoding material is the relevant part.

### Compression, Quantization and Distillation

#### Pruning and compression

- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679)**: Pruning then distillation to derive small Minitron models with far fewer tokens.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[LLM Model Pruning and Knowledge Distillation with NVIDIA NeMo Framework](https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/)**: Worked tutorial that prunes an 8B teacher to 4B and distills it.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Choose Your Model Size: Any Compression of Large Language Models Without Re-Computation](https://arxiv.org/abs/2502.01717)**: Prune once, then cut a model to any size without re-running compression.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Float8@2bits: Entropy Coding Enables Data-Free Model Compression](https://arxiv.org/abs/2601.22787)**: Data-free model compression using Float8 and entropy coding.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[WMT26 Shared Task: Model Compression](https://www2.statmt.org/wmt26/model-compression.html)**: Shared task on compressing machine translation models, a current public compression evaluation.

#### Quantization

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[How LLMs survive in low precision: Quantization Fundamentals](https://www.youtube.com/watch?v=qoQJq5UwV1c)**: Integer and float formats, PTQ versus QAT, scale, zero point and clipping.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Model Quantization: Concepts, Methods, and Why It Matters](https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/)**: Quantization formats, PTQ versus QAT, and why quantization works. Also: [Post-Training Quantization Using NVIDIA Model Optimizer](https://developer.nvidia.com/blog/model-quantization-post-training-quantization-using-nvidia-model-optimizer/).
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Optimizing LLMs for Performance and Accuracy with Post-Training Quantization](https://developer.nvidia.com/blog/optimizing-llms-for-performance-and-accuracy-with-post-training-quantization/)**: Post-training quantization for faster inference with limited accuracy loss.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit)**: Native 4-bit training with NVFP4.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Introducing NVFP4 for Efficient and Accurate Low-Precision Inference](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)**: The NVFP4 4-bit format for efficient inference. Also: [NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit).
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[any4: Learned 4-bit Numeric Representation for LLMs](https://arxiv.org/abs/2507.04610)**: Learned 4-bit weight format for LLM quantization. Also: [code](https://github.com/facebookresearch/any4).
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Beyond Outliers: A Study of Optimizers Under Quantization](https://arxiv.org/abs/2509.23500)**: How optimizer choice interacts with quantization.

#### Distillation

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Everything You Need to Know about Knowledge Distillation](https://huggingface.co/blog/Kseniase/kd)**: Teacher-student distillation: main variants, scaling laws and limits.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Distillation Scaling Laws](https://arxiv.org/abs/2502.08606)**: How student quality scales, and when distillation beats training from scratch.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Don't Ignore the Tail: Decoupling top-K Probabilities for Efficient Language Model Distillation](https://arxiv.org/abs/2602.20816)**: Tail-aware distillation loss that avoids domination by the teacher's top modes.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[A Study on Hidden Layer Distillation for Large Language Model Pre-Training](https://arxiv.org/abs/2605.11513)**: Hidden-state distillation in pretraining lowers perplexity but shows no reliable downstream gain.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Improving Language Model Distillation through Hidden State Matching](https://openreview.net/forum?id=IcVSKhVpKu)**: Earlier hidden-state matching work for distillation.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[MOPD: how frontier labs merge RL experts into one model and how to do it using TRL](https://huggingface.co/blog/sergiopaniego/mopd-trl)**: Multi-teacher on-policy distillation, with a TRL walkthrough.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[A Comprehensive Survey on Knowledge Distillation](https://arxiv.org/abs/2503.12067)**: 2025 survey of knowledge distillation, including LLM settings.

### Agents

#### Concepts and design

- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Building effective agents](https://www.anthropic.com/research/building-effective-agents)**: Simple, composable agent patterns and when a workflow is enough.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses)**: Illustrated guide to the tools, memory, context and orchestration around a model.
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Small Language Models are the Future of Agentic AI](https://arxiv.org/abs/2506.02153)**: Position paper: smaller specialized models often suit agent systems better.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Loop Engineering explained in 8min..](https://www.youtube.com/watch?v=4biXYSNkn9Y)**: Putting loops around the agent and its environment to widen its scope.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Weight-Space Programming explained in 10min..](https://www.youtube.com/watch?v=77hHgDkbtLI)**: An LLM inspecting and editing another model's weights.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Ontologies as Guardrails for Agents](https://www.youtube.com/watch?v=438fSpJ-FjE)**: Using ontologies as guardrails for agent behavior.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents](https://www.youtube.com/watch?v=-TiET_K-E_g)**: Fine-tuning small models to act as on-device agents.

#### Tool use and frameworks

- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[ToolBench](https://github.com/OpenBMB/ToolBench)**: Platform and benchmark for training, serving and evaluating tool-using LLMs.

#### Harnesses

- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224)**: Improves an agent's prompts, tools, memory and skills with model weights fixed. Also: [code](https://github.com/google-research/harness2), [site](https://harness2.github.io).
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Harness Engineering Full Course: Claude Code From First Principles](https://www.youtube.com/watch?v=dHJxhvKIMlU)**: Free two-hour course on building a coding-agent harness.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Don't Train the Model, Evolve the Harness (ADK + Gemma 4, Part 3)](https://www.youtube.com/watch?v=ajzjtJR9-uY)**: Improving the agent harness instead of the model weights.

#### Training agents

- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[Post-training Agents](https://www.youtube.com/playlist?list=PLo2EIpI_JMQvQZm-kVlz4wY1vWF0LBcf5)**: Seven-video series on training agents. Also: [workshop](https://www.youtube.com/watch?v=CKFUx7COIwQ).
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Skill2Env: Reinforcing Agents with Collective Skills](https://yifanzhang-pro.github.io/Skill2Env/)**: Turns public Agent Skills into terminal environments for agentic RL. Also: [code](https://github.com/NVlabs/Skill2Env).

### Books

#### Free books and online texts

- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Inference Engineering](https://www.baseten.co/inference-engineering)**: A 256-page book on LLM inference engineering, with a free PDF.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)**: Free code repository behind the book. Also: [book](https://www.manning.com/books/build-a-large-language-model-from-scratch) (paid).
- <img src="assets/reading-list/icons/paper.svg" alt="Paper" height="20"> **[Foundations of Large Language Models](https://arxiv.org/abs/2501.09223)**: Free book-length introduction to LLM foundations and pretraining.
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Inference Engineering (Manning)](https://www.manning.com/books/inference-engineering)**: eBook of five chapters on speeding up and serving LLMs, also offered free. Also: [free copy](https://blog.manning.com/free-ebook-inference-engineering).

#### Published books (paid)

- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Agentic Design Patterns (paid)](https://link.springer.com/book/10.1007/978-3-032-01402-3)**: Hands-on guide to building agent systems with 21 design patterns. Also: [public table of contents and announcement](https://docs.google.com/document/d/1rsaK53T3Lg5KoGwvf8ukOUvbELRtH-V0LnOIFDxBryE/preview).
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Hands-On LLM Serving and Optimization (paid)](https://www.oreilly.com/library/view/hands-on-llm-serving/9798341621480/)**: Batching, KV cache, quantization, distributed serving and cost.
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[LLM Engineer's Handbook (paid)](https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079/)**: Building, fine-tuning, aligning and deploying LLM systems. Also: [code](https://github.com/PacktPublishing/LLM-Engineers-Handbook).
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Designing Large Language Model Applications (paid)](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)**: Datasets, Transformer variants, fine-tuning, RAG and agents for LLM applications. Also: [companion repo](https://github.com/piesauce/llm-playbooks).
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[An Illustrated Guide to AI Agents (paid)](https://ai-agents-book.com/)**: Illustrated guide to agent architecture, reasoning, memory, tools and evaluation. Also: [O'Reilly page](https://www.oreilly.com/library/view/an-illustrated-guide/9798341662681/).
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Hands-On Large Language Models (paid)](https://www.llm-book.com/)**: Illustrated book on representations, RAG, multimodal models and fine-tuning. Also: [O'Reilly page](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/).
- <img src="assets/reading-list/icons/book.svg" alt="Book" height="20"> **[Generative AI Design Patterns (paid)](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)**: Patterns for designing generative AI and LLM applications.

### Tools and Libraries

#### Evaluation tools

- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)**: Standard open harness for few-shot and generation evals.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Harbor](https://github.com/harbor-framework/harbor)**: Framework behind Terminal-Bench and related agent evaluations. Also: [Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1)**: Benchmark for agents working in a terminal. Also: [Terminal-Bench 2](https://github.com/harbor-framework/terminal-bench-2).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[NVIDIA NeMo Skills](https://github.com/NVIDIA-NeMo/Skills)**: Toolkit for LLM skill training and evaluation, including tool-calling evals. Also: [evaluation docs](https://nvidia-nemo.github.io/Skills/evaluation).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[NeMo Evaluator](https://github.com/NVIDIA-NeMo/Evaluator)**: Library for reproducible model and benchmark evaluation; scheduled for archive on 30 December 2026.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[AutoFA: Towards Targeted AI Improvement](https://github.com/NVIDIA/AutoFA)**: Automated failure analysis of eval runs. Also: [blog](https://huggingface.co/blog/nvidia/autofa).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[EvalScope](https://github.com/modelscope/evalscope)**: Framework for evaluating LLMs, VLMs and related models, including performance benchmarks. Also: [extended benchmarks docs](https://evalscope.readthedocs.io/en/latest/third_party/index.html).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[DeepEval](https://github.com/confident-ai/deepeval)**: Open LLM evaluation framework, often described as pytest for LLMs.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[eval-author](https://github.com/NVIDIA-NeMo/eval-author)**: Skills that help a coding assistant write and review evals for custom agents.

#### Training and post-training

- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Megatron-LM](https://github.com/NVIDIA/Megatron-LM)**: Framework for training transformers at scale, including distributed MoE training. Also: [MoE token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/d6316eb45bf1bfbb6f1f848c0b56e55166564d80/megatron/core/transformer/moe/token_dispatcher.py#L652-L657).
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[TransformerEngine](https://github.com/NVIDIA/TransformerEngine)**: Faster Transformer layers with FP8, MXFP8 and NVFP4 for PyTorch and JAX.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[DeepEP](https://github.com/deepseek-ai/DeepEP)**: Expert-parallel communication library for large MoE training and inference.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[verl](https://github.com/verl-project/verl)**: Open RL post-training framework (HybridFlow) for LLMs.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Model-Optimizer examples/gpt-oss](https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss)**: Quantization-aware training recipes for gpt-oss in MXFP4, plus conversion for serving.
- <img src="assets/reading-list/icons/documentation.svg" alt="Documentation" height="20"> **[Accelerate documentation](https://huggingface.co/docs/accelerate/en/index)**: Official docs for multi-device PyTorch training with mixed precision, FSDP and DeepSpeed.
- <img src="assets/reading-list/icons/documentation.svg" alt="Documentation" height="20"> **[PyTorch Distributed Overview](https://docs.pytorch.org/tutorials/beginner/dist_overview.html)**: Map of PyTorch distributed APIs: DDP, FSDP, tensor and pipeline parallel.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Megatron-Bridge](https://github.com/NVIDIA-NeMo/Megatron-Bridge)**: Megatron-based training with two-way checkpoint conversion; scheduled for archive on 21 December 2026.
- <img src="assets/reading-list/icons/repository.svg" alt="Repository" height="20"> **[Automodel](https://github.com/NVIDIA-NeMo/Automodel)**: PyTorch-distributed training library for LLMs and VLMs.
- <img src="assets/reading-list/icons/article.svg" alt="Article" height="20"> **[Profiling in PyTorch (Part 1): A Beginner's Guide to torch.profiler](https://huggingface.co/blog/torch-profiler)**: Beginner's guide to torch.profiler for finding training and inference bottlenecks.

#### Data and templates

- <img src="assets/reading-list/icons/documentation.svg" alt="Documentation" height="20"> **[Datasets documentation](https://huggingface.co/docs/datasets/en/index)**: Official docs for loading, processing and streaming datasets.
- <img src="assets/reading-list/icons/documentation.svg" alt="Documentation" height="20"> **[Chat templates](https://huggingface.co/docs/transformers/en/chat_templating)**: How chat messages become model-specific token sequences.

### Channels and Newsletters

- <img src="assets/reading-list/icons/newsletter.svg" alt="Newsletter" height="20"> **[Department of Evals](https://departmentofevals.substack.com/about)**: Newsletter on whether AI systems are good for their users, including failed experiments.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[mesanu](https://www.youtube.com/@mesanu1/videos)**: YouTube channel with careful step-by-step visual explanations.
- <img src="assets/reading-list/icons/youtube.svg" alt="YouTube" height="20"> **[hu-po](https://www.youtube.com/@hu-po/streams)**: Livestreams on ML papers, coding and research.

## My notes

### Topics

| # | Topic | What you'll find |
|---|---|---|
| 01 | [🧠 LLM Fundamentals](topics/01-llm-fundamentals/) | Transformers, tokenization, scaling laws |
| 02 | [🏋️ LLM Training](topics/02-llm-training/) | Pre-training, SFT, LoRA, RLHF/DPO, distributed training |
| 03 | [🗂️ Data for AI](topics/03-data/) | Data curation, synthetic data, quality, contamination |
| 04 | [📏 AI Evals](topics/04-ai-evals/) | Benchmarks, LLM-as-a-judge, human evals, app evals |
| 05 | [⚡ Inference & Deployment](topics/05-inference-and-deployment/) | Serving, quantization, cost & latency |
| 06 | [🤖 Agents & Applications](topics/06-agents-and-applications/) | Prompting, RAG, agents, tool use |
| 07 | [🔍 Interpretability & Safety](topics/07-interpretability-and-safety/) | XAI, mech interp, uncertainty, alignment |
| 08 | [🌍 AI Research & Industry](topics/08-ai-research-and-industry/) | Trends, strategy, careers |

### Suggested learning path

```
Fundamentals ──► Data ──► Training ──► Evals ──► Inference ──► Applications
     01            03         02          04          05             06
```

New to LLMs? Start with **01**. Building or fine-tuning models? Go to **03**, then **02**, then **04**.
Shipping AI products? Start with **06** and **04**.

### Latest

| Date | Article | Topic | Slides |
|---|---|---|---|
| 2026-11-25 | [Position bias in LLM-as-a-judge](topics/04-ai-evals/2026-11-25-llm-judge-position-bias.md) | [AI Evals](topics/04-ai-evals/) | Not yet available |

### What's in each article

Articles include:

- **Summary**: the main idea
- **Key insights**: explanations with source links and timestamps where available
- **My perspective**: commentary and connections to practice
- **Takeaways**: points to remember or apply
- **Slides, when available**: a PDF linked from the article

## Resources

- [Glossary](resources/glossary.md): key terms, explained simply
- [Foundational papers](resources/reading-list.md): classic papers collected by topic

## About and contributions

Curated by **Ali Hashemi**, AI/ML researcher. See [alihashemi-ai.github.io](https://alihashemi-ai.github.io).
Found an error or a useful resource? [Open an issue](https://github.com/AliHashemi-ai/awesome-llm-engineering/issues) with the link and a short explanation.

## License and attribution

Original notes and annotations in this repository are licensed under [CC BY 4.0](LICENSE). Linked resources remain subject to their respective licenses. Articles credit their sources; commentary and opinions are my own.
