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

**211 resources · 12 topics · 50 videos · 13 playlists**

<a href="https://github.com/AliHashemi-ai/awesome-llm-engineering/blob/main/docs/graph.html"><img src="assets/reading-list/knowledge-graph.png" alt="Knowledge graph of the reading list: 12 topics and 211 resources, linked by shared methods, tools and labs" width="100%"></a>

**Knowledge graph:** an [interactive map](https://github.com/AliHashemi-ai/awesome-llm-engineering/blob/main/docs/graph.html) of how the topics connect through shared methods, tools and labs, built with [Graphify](https://github.com/Graphify-Labs/graphify) (open `docs/graph.html` locally to search, filter and explore).

[Interactive explorer in docs/index.html](https://github.com/AliHashemi-ai/awesome-llm-engineering/blob/main/docs/index.html) provides search, topic filters and card or list views. Prepared for local preview; GitHub Pages publication is pending.

Selected talks, papers, courses, books, documentation and tools, grouped by topic. Each entry shows the logo of its source (or a type icon when the source is not a well-known publisher), the linked title, its type and a short note. Full lecture series link to their YouTube playlist. Within each subsection, free resources come first and paid ones are marked (paid); then courses and playlists, videos, papers, blogs and guides, docs, repositories and books. Titles follow the source pages; some are shortened for readability. All credit belongs to the original authors. Logos come from [Simple Icons](https://simpleicons.org) (CC0) or are simple monograms; brands belong to their owners.

<table>
<tr>
<td width="33%"><a href="#courses-and-lectures"><strong>Courses and Lectures</strong></a><br><sub>30 resources</sub></td>
<td width="33%"><a href="#foundations-and-architecture"><strong>Foundations and Architecture</strong></a><br><sub>4 resources</sub></td>
<td width="33%"><a href="#data-and-synthetic-data"><strong>Data and Synthetic Data</strong></a><br><sub>8 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#evaluation-and-benchmarking"><strong>Evaluation and Benchmarking</strong></a><br><sub>28 resources</sub></td>
<td width="33%"><a href="#training-and-distributed-systems"><strong>Training and Distributed Systems</strong></a><br><sub>23 resources</sub></td>
<td width="33%"><a href="#post-training-sft-rlhf-rl"><strong>Post-training (SFT, RLHF, RL)</strong></a><br><sub>11 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#inference-and-serving"><strong>Inference and Serving</strong></a><br><sub>20 resources</sub></td>
<td width="33%"><a href="#compression-quantization-and-distillation"><strong>Compression, Quantization and Distillation</strong></a><br><sub>19 resources</sub></td>
<td width="33%"><a href="#agents"><strong>Agents</strong></a><br><sub>13 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#books"><strong>Books</strong></a><br><sub>26 resources</sub></td>
<td width="33%"><a href="#tools-and-libraries"><strong>Tools and Libraries</strong></a><br><sub>21 resources</sub></td>
<td width="33%"><a href="#channels-and-newsletters"><strong>Channels and Newsletters</strong></a><br><sub>8 resources</sub></td>
</tr>
</table>

### Courses and Lectures

#### LLM foundations

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://cs336.stanford.edu/"><img src="assets/reading-list/logos/stanford.svg" alt="Stanford" title="Stanford" width="20" height="20"></a> | **[Stanford CS336: Language Modeling from Scratch](https://cs336.stanford.edu/)** | Course | Course site with the schedule and materials for the Spring 2026 offering. |
| <a href="https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Stanford CS336: Language Modeling from Scratch (Spring 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)** | Playlist | Full Spring 2026 lecture series, from tokenization to mid-training and post-training. |
| <a href="https://www.youtube.com/playlist?list=PLakGfbKCei80"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Stanford CME295: Transformers and Large Language Models (Autumn 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLakGfbKCei80)** | Playlist | Full Autumn 2026 lecture series, from the Transformer to AI agents. |
| <a href="https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Neural Networks: Zero to Hero](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)** | Playlist | Lecture series coding neural networks from scratch, including a decoder-only GPT step by step. |
| <a href="https://www.deeplearning.ai/courses/pretraining-llms"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[Pretraining LLMs](https://www.deeplearning.ai/courses/pretraining-llms)** | Course | Short course on data preparation, model configuration and evaluating a pretrained base model. |
| <a href="https://www.deeplearning.ai/courses/how-transformer-llms-work"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[How Transformer LLMs Work](https://www.deeplearning.ai/courses/how-transformer-llms-work)** | Course | Short course on the transformer architecture behind LLMs, about 1 hour 44 minutes. |
| <a href="https://web.stanford.edu/class/cs25/"><img src="assets/reading-list/logos/stanford.svg" alt="Stanford" title="Stanford" width="20" height="20"></a> | **[CS25: Transformers United V6](https://web.stanford.edu/class/cs25/)**<br>Also: [recordings](https://web.stanford.edu/class/cs25/recordings/), [playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM). | Course | Seminar on Transformer research with guest talks, including LLM reasoning and world models. |
| <a href="https://www.youtube.com/watch?v=9vM4p9NN0Ts"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Stanford CS229: Building Large Language Models](https://www.youtube.com/watch?v=9vM4p9NN0Ts)** | Video | Lecture on building ChatGPT-style models: pretraining, SFT and RLHF. |
| <a href="https://github.com/mlabonne/llm-course"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[LLM Course](https://github.com/mlabonne/llm-course)** | Repo | Roadmaps and Colab notebooks for LLM fundamentals, fine-tuning and applications. |

#### Post-training and RL

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/playlist?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The Post-Training Course (with Nathan Lambert's RLHF Book)](https://www.youtube.com/playlist?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y)**<br>Also: [course page](https://rlhfbook.com/course). | Playlist | Free 21-video course on RLHF: reward models, PPO, DPO, RLVR, preference data and evals. |
| <a href="https://www.deeplearning.ai/courses/reinforcement-learning-from-human-feedback"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[Reinforcement Learning From Human Feedback](https://www.deeplearning.ai/courses/reinforcement-learning-from-human-feedback)** | Course | Short course on tuning an LLM with RLHF using a reward model. |
| <a href="https://www.deeplearning.ai/courses/post-training-of-llms"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[Post-training of LLMs](https://www.deeplearning.ai/courses/post-training-of-llms)** | Course | Short course on SFT, DPO and online RL; videos are free, labs need Pro. |
| <a href="https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)** | Course | Five modules on SFT, RLHF, reward modeling, PPO, GRPO, LoRA and production pipelines. |
| <a href="https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[Reinforcement Fine-Tuning LLMs With GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo)** | Course | Reward functions, LLM judges for subjective tasks, reward hacking and the GRPO loss. |
| <a href="https://web.stanford.edu/class/cs329h/"><img src="assets/reading-list/logos/stanford.svg" alt="Stanford" title="Stanford" width="20" height="20"></a> | **[Stanford CS329H: Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/)**<br>Also: [Autumn 2024 lecture playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNm525zyAObP4al43WAifZz). | Course | Graduate course on learning from human preferences, including RLHF. |
| <a href="https://www.youtube.com/playlist?list=PLs8w1Cdi-zvbUan-KlgwKN2CycndyKXXS"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Reinforcement Learning for LLMs](https://www.youtube.com/playlist?list=PLs8w1Cdi-zvbUan-KlgwKN2CycndyKXXS)** | Playlist | Free playlist on RLHF, PPO, DPO, GRPO and KL divergence. |
| <a href="https://www.youtube.com/playlist?list=PLfrHAQCRxtUs"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Build A Reasoning Model (From Scratch)](https://www.youtube.com/playlist?list=PLfrHAQCRxtUs)** | Playlist | Eight-video coding course: evaluation, verifiers, inference-time scaling, GRPO and distillation. |
| <a href="https://www.youtube.com/watch?v=p3sij8QzONQ"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[LLMs from Scratch: Practical Engineering from Base Model to PPO RLHF](https://www.youtube.com/watch?v=p3sij8QzONQ)** | Video | Long video that builds a language model and takes it through PPO-based RLHF. |
| <a href="https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-26+V1"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Adding New Knowledge to LLMs (paid)](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-26+V1)** | Course | One-day course: data curation, evaluation, continued pretraining, SFT, DPO and compression. |

#### Efficiency, inference and systems

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/playlist?list=PLH7PIPKvCm38"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[EfficientML.ai Course (MIT 6.5940, Fall 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLH7PIPKvCm38)** | Playlist | Full efficient ML course: quantization, pruning, knowledge distillation and systems. |
| <a href="https://web.stanford.edu/class/msande319/"><img src="assets/reading-list/logos/stanford.svg" alt="Stanford" title="Stanford" width="20" height="20"></a> | **[MS&E 319: Efficient Generative Language Models](https://web.stanford.edu/class/msande319/)** | Course | Autumn 2026 course on efficient pretraining, quantization, speculative decoding and post-training. |
| <a href="https://www.youtube.com/playlist?list=PLXrQ2OzD3YKA"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[AI Training and Inference](https://www.youtube.com/playlist?list=PLXrQ2OzD3YKA)** | Playlist | Short playlist on ZeRO, FSDP, parallelism, LoRA, speculative decoding, distillation and serving. |
| <a href="https://www.deeplearning.ai/courses/fast-and-efficient-llm-inference-with-vllm"><img src="assets/reading-list/logos/deeplearningai.svg" alt="DeepLearning.AI" title="DeepLearning.AI" width="20" height="20"></a> | **[Fast & Efficient LLM Inference with vLLM](https://www.deeplearning.ai/courses/fast-and-efficient-llm-inference-with-vllm)** | Course | Short course on quantization, vLLM serving and benchmarking. |
| <a href="https://cs2680.seas.harvard.edu"><img src="assets/reading-list/logos/harvard.svg" alt="Harvard" title="Harvard" width="20" height="20"></a> | **[CS2680 Modern AI Systems: Agents and System Optimizations](https://cs2680.seas.harvard.edu)** | Course | Follows one agent from the agent loop down to batching, KV cache and serving. |
| <a href="https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-07+V1"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Model Parallelism: Building and Deploying Large Neural Networks (paid)](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-07+V1)** | Course | Instructor-led workshop on data, tensor and pipeline parallelism for large models. |

#### Agent courses

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://cs329a.stanford.edu/"><img src="assets/reading-list/logos/stanford.svg" alt="Stanford" title="Stanford" width="20" height="20"></a> | **[Stanford CS329A: Self-Improving AI Agents](https://cs329a.stanford.edu/)** | Course | Course page and reading list on test-time compute, verifiers, tool use and agent evals. |
| <a href="https://www.youtube.com/playlist?list=PLangBM27OtEA"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Stanford CS329A: Self-Improving AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLangBM27OtEA)** | Playlist | The nine official lectures, from test-time compute and verification to agent evals. |
| <a href="https://cs329z.stanford.edu/"><img src="assets/reading-list/logos/stanford.svg" alt="Stanford" title="Stanford" width="20" height="20"></a> | **[Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/)** | Course | Fall 2026 course on RAG, tool use, agent loops, data, evaluation and DSPy. |
| <a href="https://www.youtube.com/playlist?list=PLPRcF5HR02_U"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Stanford CS329Z: Engineering AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLPRcF5HR02_U)** | Playlist | Full Autumn 2026 lectures: tool use, MCP, frameworks, multi-agent systems, optimization and agent evaluation. |
| <a href="https://huggingface.co/learn/agents-course/en/unit0/introduction"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction)** | Course | Free course on building and evaluating agents. |

### Foundations and Architecture

#### Architecture and scaling laws

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=CRHeytFA65g"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 2 Hours, I'll Make LLM Architectures Click Forever](https://www.youtube.com/watch?v=CRHeytFA65g)** | Video | How decoder-only Transformers are built: attention variants, embeddings and modern LLM blocks. |
| <a href="https://arxiv.org/abs/2203.15556"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556)** | Paper | Classic scaling-laws paper on compute-optimal pretraining. |
| <a href="https://arxiv.org/abs/2610.40325"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325)** | Paper | When looping Transformer layers helps, with loop-specific adapters and parallel decoding. |
| <a href="https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[NVIDIA NeMo Accelerates LLM Innovation with Hybrid State Space Model Support](https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/)** | Blog | Pretraining and fine-tuning hybrid state space models with NeMo and Megatron-Core. |

### Data and Synthetic Data

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=Nk2HpRb1Vl4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[What Makes Good Synthetic Pretraining Data](https://www.youtube.com/watch?v=Nk2HpRb1Vl4)**<br>Also: [How to Generate Synthetic Pretraining Data?](https://www.youtube.com/watch?v=bKdc0vpezw8). | Video | Interview on what makes synthetic pretraining data useful. |
| <a href="https://www.youtube.com/watch?v=s_o0myJzh30"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Building Synthetic Data Pipelines for Open Research and Scalable AI Development](https://www.youtube.com/watch?v=s_o0myJzh30)** | Video | The case for designing synthetic data on purpose, introducing NeMo Data Designer. |
| <a href="https://www.youtube.com/watch?v=3N-z1FgWbxw"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[How to Curate Text Data for LLM Pretraining with NVIDIA NeMo Curator](https://www.youtube.com/watch?v=3N-z1FgWbxw)** | Video | Tutorial on cleaning, filtering, de-duplicating and redacting pretraining text. |
| <a href="https://www.youtube.com/watch?v=vB9pHTZKoGQ"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[How to Create an LLM Dataset: FineWeb Overview](https://www.youtube.com/watch?v=vB9pHTZKoGQ)** | Video | How FineWeb was built and how to build a pretraining dataset. |
| <a href="https://arxiv.org/abs/2604.16380"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Data Mixing for Large Language Models Pretraining: A Survey and Outlook](https://arxiv.org/abs/2604.16380)** | Paper | Survey of static and dynamic domain-sampling strategies for pretraining. |
| <a href="https://huggingface.co/spaces/HuggingFaceFW/finephrase"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[The Synthetic Data Playbook: Generating Trillions of the Finest Tokens](https://huggingface.co/spaces/HuggingFaceFW/finephrase)** | Guide | Playbook for turning web text into synthetic pretraining data, with the FinePhrase mix. |
| <a href="https://huggingface.co/blog/WillHeld/utilimax-and-medu"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Optimizing Pretraining Data Mixes with LLM-Estimated Utility](https://huggingface.co/blog/WillHeld/utilimax-and-medu)** | Blog | Balancing utility, diversity and scale in pretraining mixes using LLM-estimated source utility. |
| <a href="https://github.com/NVIDIA-NeMo/Curator"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[NVIDIA NeMo Curator](https://github.com/NVIDIA-NeMo/Curator)** | Repo | Scalable, GPU-accelerated toolkit for filtering and de-duplicating large text and multimodal training data. |

### Evaluation and Benchmarking

#### Evaluation methodology and LLM-as-judge

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/playlist?list=PLoROMvodv4rOCXd21gf0CF4xr35yINeOy"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Stanford CME295: Transformers and Large Language Models (Autumn 2025 lecture playlist)](https://www.youtube.com/playlist?list=PLoROMvodv4rOCXd21gf0CF4xr35yINeOy)**<br>Also: [Lecture 8: LLM Evaluation](https://www.youtube.com/watch?v=8fNP4N46RRo), [syllabus](https://cme295.stanford.edu/syllabus/2025/), [slides](https://cme295.stanford.edu/slides/fall25-cme295-lecture8.pdf). | Playlist | Full Autumn 2025 lecture series; Lecture 8 covers LLM evaluation, from human ratings to benchmarks. |
| <a href="https://www.youtube.com/playlist?list=PLweJS2YZCfkeXXdfCKGaxAhm2w8p0u1z6"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Build your own LLM Workshop (playlist)](https://www.youtube.com/playlist?list=PLweJS2YZCfkeXXdfCKGaxAhm2w8p0u1z6)** | Playlist | 26-video workshop series building a small LLM from scratch; part 20 covers evaluation. |
| <a href="https://www.youtube.com/watch?v=Fk7ro8YtUNA"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[LLM Evaluation Needs a Real Science](https://www.youtube.com/watch?v=Fk7ro8YtUNA)** | Video | Making LLM evaluation more rigorous than leaderboards. |
| <a href="https://www.youtube.com/watch?v=CGjuKIppZSs"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[How to Benchmark Frontier LLM?](https://www.youtube.com/watch?v=CGjuKIppZSs)** | Video | Practitioner discussion of how to benchmark frontier models. |
| <a href="https://www.youtube.com/watch?v=5NCmJA8VoAE"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 45 Minutes, I'll Make LLM Evaluation Click Forever](https://www.youtube.com/watch?v=5NCmJA8VoAE)** | Video | How LLM benchmarks evolved, Goodhart's law and how to read a model launch table. |
| <a href="https://www.youtube.com/watch?v=31GUkCBD-Uc"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Building Closed-Loop Evals for a Multimodal Agent at Scale](https://www.youtube.com/watch?v=31GUkCBD-Uc)** | Video | Closed-loop evaluations for a multimodal agent running in production. |
| <a href="https://www.youtube.com/watch?v=TL527yTpxlk"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Complete Beginner's Course on AI Evaluations in 50 Minutes](https://www.youtube.com/watch?v=TL527yTpxlk)** | Video | Introductory walkthrough of AI evals practice in about 50 minutes. |
| <a href="https://www.youtube.com/watch?v=2CIIQ5KZWUM"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Evaluating LLM-based Applications](https://www.youtube.com/watch?v=2CIIQ5KZWUM)** | Video | Evaluating applications built on LLMs, not only the models themselves. |
| <a href="https://www.youtube.com/watch?v=pu4Yc1BQu6o"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The essentials of evaluating LLM systems](https://www.youtube.com/watch?v=pu4Yc1BQu6o)** | Video | How to evaluate LLM systems in practice. |
| <a href="https://www.youtube.com/watch?v=u1pNrsR1txA"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Mitigating LLM Hallucinations with a Metrics-First Evaluation Framework](https://www.youtube.com/watch?v=u1pNrsR1txA)** | Video | A metrics-first framework for spotting hallucinations and related failures. |
| <a href="https://arxiv.org/abs/2306.05685"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)** | Paper | Shows strong LLM judges agree closely with humans, and measures their biases. |
| <a href="https://arxiv.org/abs/2510.27055"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Detecting Data Contamination in LLMs via In-Context Learning (CoDeC)](https://arxiv.org/abs/2510.27055)** | Paper | Flags training-data contamination by how in-context examples change model confidence. |
| <a href="https://epoch.ai/gradient-updates/why-benchmarking-is-hard"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Why benchmarking is hard](https://epoch.ai/gradient-updates/why-benchmarking-is-hard)** | Blog | Why two scores on the same benchmark are hard to compare. |
| <a href="https://www.anthropic.com/research/building-strong-safety-evaluations"><img src="assets/reading-list/logos/anthropic.svg" alt="Anthropic" title="Anthropic" width="20" height="20"></a> | **[Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)** | Blog | How safety evaluations are designed, run and reported in practice. |
| <a href="https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Scaling FineWeb to 1000+ languages, Step 1: finding signal in 100s of evaluation tasks](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks)** | Blog | Screening hundreds of multilingual tasks for evals with reliable signal in small ablations. |

#### Guides and courses

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://hamel.dev/blog/posts/evals-faq/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/)** | Blog | Practical FAQ on designing and running AI evals. |
| <a href="https://huggingface.co/spaces/OpenEvals/evaluation-guidebook"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Evaluation Guidebook](https://huggingface.co/spaces/OpenEvals/evaluation-guidebook)** | Guide | Structured guidebook for LLM evaluation practice. |
| <a href="https://maven.com/parlance-labs/evals"><img src="assets/reading-list/icons/course.svg" alt="Course" title="Course" width="20" height="20"></a> | **[AI Evals For Engineers & PMs (paid)](https://maven.com/parlance-labs/evals)** | Course | Cohort course on designing and running AI evals. |

#### Agent evaluation

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=qZj7sqmidqA"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[From Vibes to Production: Evaluating and Shipping AI Agents That Work 101](https://www.youtube.com/watch?v=qZj7sqmidqA)** | Video | Why a faithfulness evaluator that sees the agent's sources beats a plain correctness judge. |
| <a href="https://www.youtube.com/watch?v=UCn5gG0haCI"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Benchtalks #1: Alex Shaw (Terminal-Bench, Harbor): Building the benchmark factory](https://www.youtube.com/watch?v=UCn5gG0haCI)** | Video | How the Terminal-Bench and Harbor benchmark factory was built. |
| <a href="https://www.youtube.com/watch?v=iNkFlCiij0U"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The Art & Science of Benchmarking Agents](https://www.youtube.com/watch?v=iNkFlCiij0U)** | Video | How to design agent benchmarks. |
| <a href="https://www.youtube.com/watch?v=UxMZfbWI3LY"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Agentic Evaluations Workshop](https://www.youtube.com/watch?v=UxMZfbWI3LY)** | Video | Workshop on evaluating agents. |
| <a href="https://www.anthropic.com/research/demystifying-evals-for-ai-agents"><img src="assets/reading-list/logos/anthropic.svg" alt="Anthropic" title="Anthropic" width="20" height="20"></a> | **[Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)** | Blog | Agent eval structure, grader types, capability versus regression tests and non-determinism. |

#### Benchmarks and leaderboards

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf"><img src="assets/reading-list/logos/deepmind.svg" alt="Google DeepMind" title="Google DeepMind" width="20" height="20"></a> | **[Humanity's First Exam: Measuring the Reliability Floor of LLMs](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)**<br>Also: [leaderboard](https://www.kaggle.com/benchmarks/deepmind/hfe/tasks). | Paper | Simple prompts that measure consistent success on easy variants, not only pass@1. |
| <a href="https://www.primeintellect.ai/blog/auditing-public-evaluations"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Learnings from Auditing Public Evaluations](https://www.primeintellect.ai/blog/auditing-public-evaluations)** | Blog | Broken graders, reward hacking and saturated public evals, with open fixes. |
| <a href="https://artificialanalysis.ai/methodology/intelligence-benchmarking"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Intelligence Benchmarking (methodology)](https://artificialanalysis.ai/methodology/intelligence-benchmarking)** | Leaderboard | Methodology behind an independent model leaderboard. |
| <a href="https://gorilla.cs.berkeley.edu/leaderboard.html"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Berkeley Function Calling Leaderboard (BFCL) V4](https://gorilla.cs.berkeley.edu/leaderboard.html)**<br>Also: [Gorilla repository](https://github.com/ShishirPatil/gorilla). | Leaderboard | Leaderboard and harness for tool and function calling. |
| <a href="https://github.com/harbor-framework/terminal-bench-2"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Terminal-Bench 2](https://github.com/harbor-framework/terminal-bench-2)**<br>Also: [Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1). | Repo | Second major version of the Terminal-Bench agent benchmark. |

### Training and Distributed Systems

#### Training recipes and distributed training

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=fLUtUkqYHnQ"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Everything I Learned Training Frontier Small Models](https://www.youtube.com/watch?v=fLUtUkqYHnQ)** | Video | Data and post-training choices behind training small frontier models. |
| <a href="https://www.youtube.com/watch?v=qLEBXkHb_w4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 35 Minutes, I'll Make LLM Pre-training Click Forever](https://www.youtube.com/watch?v=qLEBXkHb_w4)** | Video | Short, focused overview of LLM pretraining. |
| <a href="https://www.youtube.com/watch?v=vHCVNr0uX_k"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Techniques for Efficient and Reproducible Foundation Model Pre-Training](https://www.youtube.com/watch?v=vHCVNr0uX_k)** | Video | A pretraining workflow: data curation, mixture and ordering, and architecture iteration. |
| <a href="https://www.youtube.com/watch?v=V2L6hufE2X4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Understanding the end-to-end LLM training and inference pipeline](https://www.youtube.com/watch?v=V2L6hufE2X4)** | Video | End-to-end pipeline from pretraining, SFT and RLHF to deployment, cost and GPU choice. |
| <a href="https://www.youtube.com/watch?v=dHAEc9dmsF4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Distributed LLM Training Explained: Data, Tensor and Pipeline Parallelism](https://www.youtube.com/watch?v=dHAEc9dmsF4)** | Video | Training a 70B model on 512 GPUs: ZeRO, FSDP and what fails on long runs. |
| <a href="https://www.youtube.com/watch?v=lrEL8y8oy7c"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 1 Hour, I'll Make LLM Training Engines Click Forever](https://www.youtube.com/watch?v=lrEL8y8oy7c)** | Video | How large-scale training stacks are put together. |
| <a href="https://www.youtube.com/watch?v=gHaNUcS1_O4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://www.youtube.com/watch?v=gHaNUcS1_O4)** | Video | Talk on the Megatron-LM paper for training on GPU clusters. |
| <a href="https://www.youtube.com/watch?v=yn4GGAtZ7QE"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The Engineering Behind Training a 2 Trillion Parameter LLM](https://www.youtube.com/watch?v=yn4GGAtZ7QE)** | Video | The engineering of very large-scale LLM training. |
| <a href="https://www.youtube.com/watch?v=pDGI668pNg0"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[DeepSpeed: All the tricks to scale to gigantic models](https://www.youtube.com/watch?v=pDGI668pNg0)** | Video | DeepSpeed's methods for scaling training, including ZeRO. |
| <a href="https://arxiv.org/abs/2104.04473"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473)** | Paper | The standard paper on data, tensor and pipeline parallelism for LLM pretraining. |
| <a href="https://arxiv.org/abs/1909.08053"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053)** | Paper | The 2019 paper that introduced Megatron-style intra-layer model parallelism. |
| <a href="https://arxiv.org/abs/1806.03377"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[PipeDream: Fast and Efficient Pipeline Parallel DNN Training](https://arxiv.org/abs/1806.03377)** | Paper | Pipeline-parallel training paper with the 1F1B schedule later used for large LLMs. |
| <a href="https://aclanthology.org/2023.acl-long.134/"><img src="assets/reading-list/icons/paper.svg" alt="Paper" title="Paper" width="20" height="20"></a> | **[Sequence Parallelism: Long Sequence Training from System Perspective](https://aclanthology.org/2023.acl-long.134/)** | Paper | Sequence (ring) parallelism for long-context training. |
| <a href="https://arxiv.org/abs/2511.17127"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Training Foundation Models on a Full-Stack AMD Platform: Compute, Networking, and System Design](https://arxiv.org/abs/2511.17127)** | Paper | Case study of large MoE pretraining on MI300X GPUs: collectives, sizing and operations. |
| <a href="https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[The Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)** | Guide | Playbook for training small LLMs end to end. |
| <a href="https://developer.nvidia.com/blog/mastering-llm-techniques-training/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Mastering LLM Techniques: Training](https://developer.nvidia.com/blog/mastering-llm-techniques-training/)** | Blog | Transformer training building blocks: tokenization, self-attention, FlashAttention and grouped-query attention. |
| <a href="https://huggingface.co/spaces/nanotron/ultrascale-playbook"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook)**<br>Also: [walkthrough](https://www.youtube.com/watch?v=og8Y6z2xC0I), [talk](https://www.youtube.com/watch?v=_Ig6_gAgFaQ), [PyTorch Foundation talk](https://www.youtube.com/watch?v=8XXfOj-IUdY), [GPU MODE lecture](https://www.youtube.com/watch?v=1E8GDR8QXKw), [Stanford CS25 talk, adds MoE](https://www.youtube.com/watch?v=I5BKi32IEa8). | Guide | Guide from 4,000+ scaling experiments: data, tensor, pipeline, context and expert parallelism, ZeRO, kernels. |
| <a href="https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Efficiently Scale LLM Training Across a Large GPU Cluster with Alpa and Ray](https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/)** | Blog | How Alpa plans parallelism and Ray runs it across a GPU cluster. |
| <a href="https://wrightfunctions.com/articles/training-on-16000-gpus/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[How Do You Train One Model on 16,000 GPUs?](https://wrightfunctions.com/articles/training-on-16000-gpus/)** | Blog | Practitioner account of large-scale training failures and coordination. |

#### Mixture of Experts

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://huggingface.co/blog/moe"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Mixture of Experts Explained](https://huggingface.co/blog/moe)** | Blog | Sparse expert routing, load balancing and Switch Transformers; read before the handbook below. |
| <a href="https://huggingface.co/spaces/huggingface/moe-blogpost"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost)**<br>Also: [section 3.2, who selects](https://huggingface.co/spaces/huggingface/moe-blogpost#s-3-2-who-selects). | Guide | Training MoE models with Megatron-LM: routing, expert parallelism and communication. |

#### GPUs and hardware

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://jax-ml.github.io/scaling-book/"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[How To Scale Your Model](https://jax-ml.github.io/scaling-book/)** | Book | Systems book on LLM training and inference: accelerators, rooflines, communication and parallelism. |
| <a href="https://jax-ml.github.io/scaling-book/gpus/"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[How to Think About GPUs](https://jax-ml.github.io/scaling-book/gpus/)** | Book | The GPU chapter: architecture, networking and collectives. |

### Post-training (SFT, RLHF, RL)

#### Overviews and talks

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=5l3l9aEwHlo"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 42 Minutes, I'll Make LLM Post-Training Click Forever](https://www.youtube.com/watch?v=5l3l9aEwHlo)** | Video | SFT, chat templates, RLHF, DPO, RLVR, GRPO, distillation and tool use in one overview. |
| <a href="https://www.youtube.com/watch?v=1pmyTnGOevU"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Introduction to LLM Post Training](https://www.youtube.com/watch?v=1pmyTnGOevU)** | Video | Compact survey of LLM post-training. |
| <a href="https://www.youtube.com/watch?v=Ud4sQz-5TOk"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Today's Most Impactful Post-Training Research Directions](https://www.youtube.com/watch?v=Ud4sQz-5TOk)** | Video | Open problems in post-training, from character training to agentic RL environments. |
| <a href="https://www.the-information-bottleneck.com/p/post-training-is-where-models-are-a6d484e3"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Post-Training Is Where Models Are Made Now](https://www.the-information-bottleneck.com/p/post-training-is-where-models-are-a6d484e3)** | Podcast | Why post-training now shapes most of a model's useful behavior. |
| <a href="https://www.youtube.com/watch?v=OkEGJ5G3foU"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Reinforcement Learning, Kernels, Reasoning, Quantization & Agents (Full Workshop)](https://www.youtube.com/watch?v=OkEGJ5G3foU)** | Video | RL and reward design for LLMs, plus kernels and very low-bit quantization. |
| <a href="https://arxiv.org/abs/2502.21321"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[LLM Post-Training: A Deep Dive into Reasoning Large Language Models](https://arxiv.org/abs/2502.21321)** | Paper | Survey of post-training methods for reasoning models. |

#### RLHF and preference learning

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=qPN_XZcJf_s"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Reinforcement Learning with Human Feedback (RLHF), Clearly Explained!!!](https://www.youtube.com/watch?v=qPN_XZcJf_s)** | Video | First-principles explainer of RLHF. |
| <a href="https://www.youtube.com/watch?v=y2aBgSgbsIk"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 12 Minutes, and DPO Will Click Forever](https://www.youtube.com/watch?v=y2aBgSgbsIk)** | Video | Short explainer of Direct Preference Optimization. |
| <a href="https://zenodo.org/records/23996511"><img src="assets/reading-list/logos/zenodo.svg" alt="Zenodo" title="Zenodo" width="20" height="20"></a> | **[Reinforcement Learning: Mathematics and algorithms from MDPs to RLHF, InstructGPT, and DeepSeek-R1, with Python](https://zenodo.org/records/23996511)**<br>Also: [code](https://github.com/dipeshgautam2012/rl-book-project). | Book | Free open textbook from MDPs to RLHF and reasoning-model RL. |

#### Reasoning, RL and fine-tuning

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=xT4jxQUl0X8"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[DeepSeek's GRPO (Group Relative Policy Optimization)](https://www.youtube.com/watch?v=xT4jxQUl0X8)** | Video | How GRPO works, the method behind much recent reasoning-model post-training. |
| <a href="https://thinkingmachines.ai/blog/lora/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)**<br>Also: [TRL reproduction guide](https://huggingface.co/docs/trl/main/en/lora_without_regret). | Blog | Carefully configured LoRA can match full fine-tuning on post-training workloads. |

### Inference and Serving

#### Fundamentals

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=cbEhkd4ZeKs"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The Engineering Behind LLM Inference: Inside the GPU](https://www.youtube.com/watch?v=cbEhkd4ZeKs)** | Video | Why the GPU often waits on memory during token generation. |
| <a href="https://www.youtube.com/watch?v=jLDyJqAOrmQ"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The Engineering Behind LLM Inference: Speculative Decoding and Long Context](https://www.youtube.com/watch?v=jLDyJqAOrmQ)** | Video | Speculative decoding and long-context inference. |
| <a href="https://www.youtube.com/watch?v=_xM8scs4_x4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4)** | Video | Short tour of llama.cpp, vLLM, SGLang, TensorRT-LLM and TGI. |
| <a href="https://www.youtube.com/watch?v=I2QhfZ0aVmk"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Give Me 1 Hour, I'll Make LLM Inference Engines Click Forever](https://www.youtube.com/watch?v=I2QhfZ0aVmk)** | Video | Inference engines, from KV cache and continuous batching to PagedAttention and speculative decoding. |
| <a href="https://www.youtube.com/watch?v=80bIUggRJf4"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[The KV Cache: Memory Usage in Transformers](https://www.youtube.com/watch?v=80bIUggRJf4)** | Video | How the KV cache uses memory in transformers. |
| <a href="https://www.youtube.com/watch?v=9tvJ_GYJA-o"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Mastering LLM Inference Optimization From Theory to Cost Effective Deployment](https://www.youtube.com/watch?v=9tvJ_GYJA-o)** | Video | Inference optimization from theory through cost-aware deployment. |
| <a href="https://www.youtube.com/watch?v=uV_aY2JDyc0"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Optimizing LLM Training and Inference Performance on GPUs (Workshop)](https://www.youtube.com/watch?v=uV_aY2JDyc0)** | Video | Workshop on GPU performance for training and inference. |
| <a href="https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)** | Blog | Prefill and decode, KV cache, attention optimizations, batching, quantization and speculative decoding. |
| <a href="https://handbook.modular.com/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[LLM Inference Handbook](https://handbook.modular.com/)** | Guide | Handbook on the main ideas in LLM inference and serving. |
| <a href="https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[LLM Inference Benchmarking: Fundamental Concepts](https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/)**<br>Also: [GenAI-Perf and NIM](https://developer.nvidia.com/blog/llm-performance-benchmarking-measuring-nvidia-nim-performance-with-genai-perf/), [Performance Tuning with TensorRT-LLM](https://developer.nvidia.com/blog/llm-inference-benchmarking-performance-tuning-with-tensorrt-llm/). | Blog | First of three posts on latency and throughput metrics for LLM inference. |
| <a href="https://docs.modelplane.ai/guides/inference-guide/"><img src="assets/reading-list/icons/documentation.svg" alt="Documentation" title="Documentation" width="20" height="20"></a> | **[An Open Field Guide to Inference Engineering](https://docs.modelplane.ai/guides/inference-guide/)** | Docs | Practical guide to designing and operating LLM inference systems. |

#### vLLM and serving systems

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=7_h-024X7l8"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[How NVIDIA Dynamo Speeds Up LLM Inference with Disaggregated Serving](https://www.youtube.com/watch?v=7_h-024X7l8)** | Video | Disaggregated prefill and decode serving with Dynamo. |
| <a href="https://www.aleksagordic.com/blog/vllm"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Inside vLLM: Anatomy of a High-Throughput LLM Inference System](https://www.aleksagordic.com/blog/vllm)** | Blog | How vLLM is built, from scheduling and PagedAttention to the serving path. |
| <a href="https://huggingface.co/blog/continuous_batching"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Continuous batching from first principles](https://huggingface.co/blog/continuous_batching)** | Blog | Derives continuous batching from attention and the KV cache. |
| <a href="https://blog.shubhamtatvamasi.com/vllm-deep-dive-how-pagedattention-continuous-batching-and-the-v1-engine-serve-llms-in-production"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[vLLM Deep Dive: How PagedAttention, Continuous Batching and the V1 Engine Serve LLMs in Production](https://blog.shubhamtatvamasi.com/vllm-deep-dive-how-pagedattention-continuous-batching-and-the-v1-engine-serve-llms-in-production)** | Blog | Production look at PagedAttention, continuous batching and the vLLM V1 engine. |
| <a href="https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[How to Reduce KV Cache Bottlenecks with NVIDIA Dynamo](https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo)** | Blog | KV-cache bottlenecks and how Dynamo addresses them. |
| <a href="https://developer.nvidia.com/blog/scaling-large-moe-models-with-wide-expert-parallelism-on-nvl72-rack-scale-systems/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Scaling Large MoE Models with Wide Expert Parallelism on NVL72 Rack Scale Systems](https://developer.nvidia.com/blog/scaling-large-moe-models-with-wide-expert-parallelism-on-nvl72-rack-scale-systems/)** | Blog | Wide expert parallelism for serving and scaling large MoE models on NVL72 racks. |
| <a href="https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/"><img src="assets/reading-list/logos/pytorch.svg" alt="PyTorch" title="PyTorch" width="20" height="20"></a> | **[Disaggregated Inference at Scale with PyTorch & vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/)** | Blog | Disaggregated prefill and decode serving with PyTorch and vLLM. |
| <a href="https://www.fast.ai/posts/2026-11-30-tutorials/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Interactive Tutorials on AI: Flow Matching, Diffusion, and Speculative Decoding](https://www.fast.ai/posts/2026-11-30-tutorials/)** | Tutorial | Interactive tutorials; the speculative decoding material is the relevant part. |
| <a href="https://docs.vllm.ai/en/latest/"><img src="assets/reading-list/logos/vllm.svg" alt="vLLM" title="vLLM" width="20" height="20"></a> | **[vLLM documentation](https://docs.vllm.ai/en/latest/)**<br>Also: [Tool Calling](https://docs.vllm.ai/en/latest/features/tool_calling/), [Data Parallel Deployment](https://docs.vllm.ai/en/latest/serving/data_parallel_deployment/). | Docs | Official documentation for the vLLM serving engine. |

### Compression, Quantization and Distillation

#### Pruning and compression

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://arxiv.org/abs/2407.14679"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679)** | Paper | Pruning then distillation to derive small Minitron models with far fewer tokens. |
| <a href="https://arxiv.org/abs/2502.01717"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Choose Your Model Size: Any Compression of Large Language Models Without Re-Computation](https://arxiv.org/abs/2502.01717)** | Paper | Prune once, then cut a model to any size without re-running compression. |
| <a href="https://arxiv.org/abs/2601.22787"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Float8@2bits: Entropy Coding Enables Data-Free Model Compression](https://arxiv.org/abs/2601.22787)** | Paper | Data-free model compression using Float8 and entropy coding. |
| <a href="https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[LLM Model Pruning and Knowledge Distillation with NVIDIA NeMo Framework](https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/)** | Blog | Worked tutorial that prunes an 8B teacher to 4B and distills it. |
| <a href="https://www2.statmt.org/wmt26/model-compression.html"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[WMT26 Shared Task: Model Compression](https://www2.statmt.org/wmt26/model-compression.html)** | Shared task | Shared task on compressing machine translation models, a current public compression evaluation. |

#### Quantization

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=qoQJq5UwV1c"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[How LLMs survive in low precision: Quantization Fundamentals](https://www.youtube.com/watch?v=qoQJq5UwV1c)** | Video | Integer and float formats, PTQ versus QAT, scale, zero point and clipping. |
| <a href="https://arxiv.org/abs/2507.04610"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[any4: Learned 4-bit Numeric Representation for LLMs](https://arxiv.org/abs/2507.04610)**<br>Also: [code](https://github.com/facebookresearch/any4). | Paper | Learned 4-bit weight format for LLM quantization. |
| <a href="https://arxiv.org/abs/2509.23500"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Beyond Outliers: A Study of Optimizers Under Quantization](https://arxiv.org/abs/2509.23500)** | Paper | How optimizer choice interacts with quantization. |
| <a href="https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Model Quantization: Concepts, Methods, and Why It Matters](https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/)**<br>Also: [Post-Training Quantization Using NVIDIA Model Optimizer](https://developer.nvidia.com/blog/model-quantization-post-training-quantization-using-nvidia-model-optimizer/). | Blog | Quantization formats, PTQ versus QAT, and why quantization works. |
| <a href="https://developer.nvidia.com/blog/optimizing-llms-for-performance-and-accuracy-with-post-training-quantization/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Optimizing LLMs for Performance and Accuracy with Post-Training Quantization](https://developer.nvidia.com/blog/optimizing-llms-for-performance-and-accuracy-with-post-training-quantization/)** | Blog | Post-training quantization for faster inference with limited accuracy loss. |
| <a href="https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit)** | Blog | Native 4-bit training with NVFP4. |
| <a href="https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/"><img src="assets/reading-list/logos/nvidia.svg" alt="NVIDIA" title="NVIDIA" width="20" height="20"></a> | **[Introducing NVFP4 for Efficient and Accurate Low-Precision Inference](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)**<br>Also: [NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit). | Blog | The NVFP4 4-bit format for efficient inference. |

#### Distillation

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://arxiv.org/abs/2502.08606"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Distillation Scaling Laws](https://arxiv.org/abs/2502.08606)** | Paper | How student quality scales, and when distillation beats training from scratch. |
| <a href="https://arxiv.org/abs/2602.20816"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Don't Ignore the Tail: Decoupling top-K Probabilities for Efficient Language Model Distillation](https://arxiv.org/abs/2602.20816)** | Paper | Tail-aware distillation loss that avoids domination by the teacher's top modes. |
| <a href="https://arxiv.org/abs/2605.11513"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[A Study on Hidden Layer Distillation for Large Language Model Pre-Training](https://arxiv.org/abs/2605.11513)** | Paper | Hidden-state distillation in pretraining lowers perplexity but shows no reliable downstream gain. |
| <a href="https://openreview.net/forum?id=IcVSKhVpKu"><img src="assets/reading-list/icons/paper.svg" alt="Paper" title="Paper" width="20" height="20"></a> | **[Improving Language Model Distillation through Hidden State Matching](https://openreview.net/forum?id=IcVSKhVpKu)** | Paper | Earlier hidden-state matching work for distillation. |
| <a href="https://arxiv.org/abs/2503.12067"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[A Comprehensive Survey on Knowledge Distillation](https://arxiv.org/abs/2503.12067)** | Paper | 2025 survey of knowledge distillation, including LLM settings. |
| <a href="https://huggingface.co/blog/Kseniase/kd"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Everything You Need to Know about Knowledge Distillation](https://huggingface.co/blog/Kseniase/kd)** | Blog | Teacher-student distillation: main variants, scaling laws and limits. |
| <a href="https://huggingface.co/blog/sergiopaniego/mopd-trl"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[MOPD: how frontier labs merge RL experts into one model and how to do it using TRL](https://huggingface.co/blog/sergiopaniego/mopd-trl)** | Blog | Multi-teacher on-policy distillation, with a TRL walkthrough. |

### Agents

#### Concepts and design

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=4biXYSNkn9Y"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Loop Engineering explained in 8min..](https://www.youtube.com/watch?v=4biXYSNkn9Y)** | Video | Putting loops around the agent and its environment to widen its scope. |
| <a href="https://www.youtube.com/watch?v=77hHgDkbtLI"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Weight-Space Programming explained in 10min..](https://www.youtube.com/watch?v=77hHgDkbtLI)** | Video | An LLM inspecting and editing another model's weights. |
| <a href="https://www.youtube.com/watch?v=438fSpJ-FjE"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Ontologies as Guardrails for Agents](https://www.youtube.com/watch?v=438fSpJ-FjE)** | Video | Using ontologies as guardrails for agent behavior. |
| <a href="https://www.youtube.com/watch?v=-TiET_K-E_g"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents](https://www.youtube.com/watch?v=-TiET_K-E_g)** | Video | Fine-tuning small models to act as on-device agents. |
| <a href="https://arxiv.org/abs/2506.02153"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Small Language Models are the Future of Agentic AI](https://arxiv.org/abs/2506.02153)** | Paper | Position paper: smaller specialized models often suit agent systems better. |
| <a href="https://www.anthropic.com/research/building-effective-agents"><img src="assets/reading-list/logos/anthropic.svg" alt="Anthropic" title="Anthropic" width="20" height="20"></a> | **[Building effective agents](https://www.anthropic.com/research/building-effective-agents)** | Blog | Simple, composable agent patterns and when a workflow is enough. |
| <a href="https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses)** | Guide | Illustrated guide to the tools, memory, context and orchestration around a model. |

#### Tool use and frameworks

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://github.com/OpenBMB/ToolBench"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[ToolBench](https://github.com/OpenBMB/ToolBench)** | Repo | Platform and benchmark for training, serving and evaluating tool-using LLMs. |

#### Harnesses

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/watch?v=dHJxhvKIMlU"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Harness Engineering Full Course: Claude Code From First Principles](https://www.youtube.com/watch?v=dHJxhvKIMlU)** | Video | Free two-hour course on building a coding-agent harness. |
| <a href="https://www.youtube.com/watch?v=ajzjtJR9-uY"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Don't Train the Model, Evolve the Harness (ADK + Gemma 4, Part 3)](https://www.youtube.com/watch?v=ajzjtJR9-uY)** | Video | Improving the agent harness instead of the model weights. |
| <a href="https://arxiv.org/abs/2610.14224"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224)**<br>Also: [code](https://github.com/google-research/harness2), [site](https://harness2.github.io). | Paper | Improves an agent's prompts, tools, memory and skills with model weights fixed. |

#### Training agents

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/playlist?list=PLo2EIpI_JMQvQZm-kVlz4wY1vWF0LBcf5"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[Post-training Agents](https://www.youtube.com/playlist?list=PLo2EIpI_JMQvQZm-kVlz4wY1vWF0LBcf5)**<br>Also: [workshop](https://www.youtube.com/watch?v=CKFUx7COIwQ). | Playlist | Seven-video series on training agents. |
| <a href="https://yifanzhang-pro.github.io/Skill2Env/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Skill2Env: Reinforcing Agents with Collective Skills](https://yifanzhang-pro.github.io/Skill2Env/)**<br>Also: [code](https://github.com/NVlabs/Skill2Env). | Project | Turns public Agent Skills into terminal environments for agentic RL. |

### Books

#### Free books and online texts

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://github.com/rasbt/LLMs-from-scratch"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)**<br>Also: [book](https://www.manning.com/books/build-a-large-language-model-from-scratch) (paid). | Repo | Free code repository behind the book. |
| <a href="https://www.baseten.co/inference-engineering"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[Inference Engineering](https://www.baseten.co/inference-engineering)** | Book | A 256-page book on LLM inference engineering, with a free PDF. |
| <a href="https://arxiv.org/abs/2501.09223"><img src="assets/reading-list/logos/arxiv.svg" alt="arXiv" title="arXiv" width="20" height="20"></a> | **[Foundations of Large Language Models](https://arxiv.org/abs/2501.09223)** | Book | Free book-length introduction to LLM foundations and pretraining. |
| <a href="https://www.manning.com/books/inference-engineering"><img src="assets/reading-list/logos/manning.svg" alt="Manning" title="Manning" width="20" height="20"></a> | **[Inference Engineering (Manning)](https://www.manning.com/books/inference-engineering)**<br>Also: [free copy](https://blog.manning.com/free-ebook-inference-engineering). | Book | eBook of five chapters on speeding up and serving LLMs, also offered free. |

#### Published books (paid)

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://link.springer.com/book/10.1007/978-3-032-01402-3"><img src="assets/reading-list/logos/springer.svg" alt="Springer" title="Springer" width="20" height="20"></a> | **[Agentic Design Patterns (paid)](https://link.springer.com/book/10.1007/978-3-032-01402-3)**<br>Also: [public table of contents and announcement](https://docs.google.com/document/d/1rsaK53T3Lg5KoGwvf8ukOUvbELRtH-V0LnOIFDxBryE/preview). | Book | Hands-on guide to building agent systems with 21 design patterns. |
| <a href="https://www.oreilly.com/library/view/hands-on-llm-serving/9798341621480/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Hands-On LLM Serving and Optimization (paid)](https://www.oreilly.com/library/view/hands-on-llm-serving/9798341621480/)** | Book | Batching, KV cache, quantization, distributed serving and cost. |
| <a href="https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[LLM Engineer's Handbook (paid)](https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079/)**<br>Also: [code](https://github.com/PacktPublishing/LLM-Engineers-Handbook). | Book | Building, fine-tuning, aligning and deploying LLM systems. |
| <a href="https://www.oreilly.com/library/view/designing-large-language/9781098150495/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Designing Large Language Model Applications (paid)](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)**<br>Also: [companion repo](https://github.com/piesauce/llm-playbooks). | Book | Datasets, Transformer variants, fine-tuning, RAG and agents for LLM applications. |
| <a href="https://ai-agents-book.com/"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[An Illustrated Guide to AI Agents (paid)](https://ai-agents-book.com/)**<br>Also: [O'Reilly page](https://www.oreilly.com/library/view/an-illustrated-guide/9798341662681/). | Book | Illustrated guide to agent architecture, reasoning, memory, tools and evaluation. |
| <a href="https://www.llm-book.com/"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[Hands-On Large Language Models (paid)](https://www.llm-book.com/)**<br>Also: [O'Reilly page](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/). | Book | Illustrated book on representations, RAG, multimodal models and fine-tuning. |
| <a href="https://www.oreilly.com/library/view/generative-ai-design/9798341622654/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Generative AI Design Patterns (paid)](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** | Book | Patterns for designing generative AI and LLM applications. |
| <a href="https://www.oreilly.com/library/view/evals-for-ai/9798341660717/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Evals for AI Engineers (paid)](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/)** | Book | Tools and processes for systematically testing and evaluating AI applications. |
| <a href="https://www.oreilly.com/library/view/ai-engineering/9781098166298/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[AI Engineering (paid)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)** | Book | Building applications on ready-made AI models, even without prior AI experience. |
| <a href="https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[AI Systems Performance Engineering (paid)](https://www.oreilly.com/library/view/ai-systems-performance/9798341627772/)** | Book | Guide to peak efficiency across every layer of AI infrastructure. |
| <a href="https://www.oreilly.com/library/view/vision-language-models/9798341624030/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Vision Language Models (paid)](https://www.oreilly.com/library/view/vision-language-models/9798341624030/)** | Book | How vision language models combine vision and language to interpret and generate multimodal content. |
| <a href="https://www.oreilly.com/library/view/large-language-models/9798341622517/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Large Language Models: The Hard Parts (paid)](https://www.oreilly.com/library/view/large-language-models/9798341622517/)** | Book | The technical challenges of deploying large language models in real applications. |
| <a href="https://www.oreilly.com/library/view/hands-on-small-language/0642572259877/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Hands-On Small Language Models (paid)](https://www.oreilly.com/library/view/hands-on-small-language/0642572259877/)** | Book | Using small language models where LLM size, cost and complexity get in the way. |
| <a href="https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[Designing Machine Learning Systems (paid)](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/)** | Book | Intentional design of production ML systems so they hold up as tooling changes. |
| <a href="https://www.manning.com/books/domain-specific-small-language-models"><img src="assets/reading-list/logos/manning.svg" alt="Manning" title="Manning" width="20" height="20"></a> | **[Domain-Specific Small Language Models (paid)](https://www.manning.com/books/domain-specific-small-language-models)**<br>Also: [code](https://github.com/virtualramblas/Domain-Specific-Small-Language-Models). | Book | Adapting open small language models to a domain with fine-tuning, quantization and edge deployment. |
| <a href="https://www.manning.com/books/llms-in-production"><img src="assets/reading-list/logos/manning.svg" alt="Manning" title="Manning" width="20" height="20"></a> | **[LLMs in Production (paid)](https://www.manning.com/books/llms-in-production)**<br>Also: [code](https://github.com/IMJONEZZ/LLMs-in-Production). | Book | Taking LLM applications from design to delivery: datasets, training, evaluation and deployment. |
| <a href="https://www.manning.com/books/build-an-ai-agent-from-scratch"><img src="assets/reading-list/logos/manning.svg" alt="Manning" title="Manning" width="20" height="20"></a> | **[Build an AI Agent (From Scratch) (paid)](https://www.manning.com/books/build-an-ai-agent-from-scratch)**<br>Also: [code](https://github.com/shangrilar/ai-agent-from-scratch). | Book | Building LLM-directed agent loops with structured outputs, tool calling and context engineering. |
| <a href="https://www.manning.com/books/build-a-reasoning-model-from-scratch"><img src="assets/reading-list/logos/manning.svg" alt="Manning" title="Manning" width="20" height="20"></a> | **[Build a Reasoning Model (From Scratch) (paid)](https://www.manning.com/books/build-a-reasoning-model-from-scratch)**<br>Also: [code](https://github.com/rasbt/reasoning-from-scratch). | Book | Builds reasoning methods step by step: evaluation, inference-time scaling, reinforcement learning and distillation. |
| <a href="https://www.packtpub.com/en-us/product/building-agentic-ai-systems-9781801079273"><img src="assets/reading-list/logos/packt.svg" alt="Packt" title="Packt" width="20" height="20"></a> | **[Building Agentic AI Systems (paid)](https://www.packtpub.com/en-us/product/building-agentic-ai-systems-9781801079273)**<br>Also: [code](https://github.com/PacktPublishing/Building-Agentic-AI-Systems). | Book | Designing autonomous AI agents with reflection, tool use, planning, collaboration, trust and safety. |
| <a href="https://www.oreilly.com/library/view/ai-native-software-engineering/0642572352530/"><img src="assets/reading-list/logos/oreilly.svg" alt="O'Reilly" title="O'Reilly" width="20" height="20"></a> | **[AI-Native Software Engineering (paid)](https://www.oreilly.com/library/view/ai-native-software-engineering/0642572352530/)** | Book | Building production software with AI agents, context engineering and spec-driven development. |
| <a href="https://distaisys.com/"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[Distributed AI Systems (paid)](https://distaisys.com/)** | Book | Code-first guide to distributed training, inference and production serving. |
| <a href="https://towardsai.com/academy/building-llms-for-production/"><img src="assets/reading-list/icons/book.svg" alt="Book" title="Book" width="20" height="20"></a> | **[Building LLMs for Production (paid)](https://towardsai.com/academy/building-llms-for-production/)** | Book | Ebook on prompting, RAG, fine-tuning, agents and deployment, also taught as an interactive course. |

### Tools and Libraries

#### Evaluation tools

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://github.com/EleutherAI/lm-evaluation-harness"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** | Repo | Standard open harness for few-shot and generation evals. |
| <a href="https://github.com/harbor-framework/harbor"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Harbor](https://github.com/harbor-framework/harbor)**<br>Also: [Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1). | Repo | Framework behind Terminal-Bench and related agent evaluations. |
| <a href="https://github.com/harbor-framework/terminal-bench-1"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1)**<br>Also: [Terminal-Bench 2](https://github.com/harbor-framework/terminal-bench-2). | Repo | Benchmark for agents working in a terminal. |
| <a href="https://github.com/NVIDIA-NeMo/Skills"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[NVIDIA NeMo Skills](https://github.com/NVIDIA-NeMo/Skills)**<br>Also: [evaluation docs](https://nvidia-nemo.github.io/Skills/evaluation). | Repo | Toolkit for LLM skill training and evaluation, including tool-calling evals. |
| <a href="https://github.com/NVIDIA-NeMo/Evaluator"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[NeMo Evaluator](https://github.com/NVIDIA-NeMo/Evaluator)** | Repo | Library for reproducible model and benchmark evaluation; scheduled for archive on 30 December 2026. |
| <a href="https://github.com/NVIDIA/AutoFA"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[AutoFA: Towards Targeted AI Improvement](https://github.com/NVIDIA/AutoFA)**<br>Also: [blog](https://huggingface.co/blog/nvidia/autofa). | Repo | Automated failure analysis of eval runs. |
| <a href="https://github.com/modelscope/evalscope"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[EvalScope](https://github.com/modelscope/evalscope)**<br>Also: [extended benchmarks docs](https://evalscope.readthedocs.io/en/latest/third_party/index.html). | Repo | Framework for evaluating LLMs, VLMs and related models, including performance benchmarks. |
| <a href="https://github.com/confident-ai/deepeval"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[DeepEval](https://github.com/confident-ai/deepeval)** | Repo | Open LLM evaluation framework, often described as pytest for LLMs. |
| <a href="https://github.com/NVIDIA-NeMo/eval-author"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[eval-author](https://github.com/NVIDIA-NeMo/eval-author)** | Repo | Skills that help a coding assistant write and review evals for custom agents. |

#### Training and post-training

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://huggingface.co/blog/torch-profiler"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Profiling in PyTorch (Part 1): A Beginner's Guide to torch.profiler](https://huggingface.co/blog/torch-profiler)** | Guide | Beginner's guide to torch.profiler for finding training and inference bottlenecks. |
| <a href="https://huggingface.co/docs/accelerate/en/index"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Accelerate documentation](https://huggingface.co/docs/accelerate/en/index)** | Docs | Official docs for multi-device PyTorch training with mixed precision, FSDP and DeepSpeed. |
| <a href="https://docs.pytorch.org/tutorials/beginner/dist_overview.html"><img src="assets/reading-list/logos/pytorch.svg" alt="PyTorch" title="PyTorch" width="20" height="20"></a> | **[PyTorch Distributed Overview](https://docs.pytorch.org/tutorials/beginner/dist_overview.html)** | Docs | Map of PyTorch distributed APIs: DDP, FSDP, tensor and pipeline parallel. |
| <a href="https://github.com/NVIDIA/Megatron-LM"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Megatron-LM](https://github.com/NVIDIA/Megatron-LM)**<br>Also: [MoE token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/d6316eb45bf1bfbb6f1f848c0b56e55166564d80/megatron/core/transformer/moe/token_dispatcher.py#L652-L657). | Repo | Framework for training transformers at scale, including distributed MoE training. |
| <a href="https://github.com/NVIDIA/TransformerEngine"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[TransformerEngine](https://github.com/NVIDIA/TransformerEngine)** | Repo | Faster Transformer layers with FP8, MXFP8 and NVFP4 for PyTorch and JAX. |
| <a href="https://github.com/deepseek-ai/DeepEP"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[DeepEP](https://github.com/deepseek-ai/DeepEP)** | Repo | Expert-parallel communication library for large MoE training and inference. |
| <a href="https://github.com/verl-project/verl"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[verl](https://github.com/verl-project/verl)** | Repo | Open RL post-training framework (HybridFlow) for LLMs. |
| <a href="https://github.com/NVIDIA/Model-Optimizer"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[NVIDIA Model Optimizer](https://github.com/NVIDIA/Model-Optimizer)**<br>Also: [gpt-oss QAT example](https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss). | Repo | Quantization, pruning, distillation and speculative decoding, with checkpoints exported for TensorRT-LLM, vLLM and SGLang. |
| <a href="https://github.com/NVIDIA-NeMo/Megatron-Bridge"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Megatron-Bridge](https://github.com/NVIDIA-NeMo/Megatron-Bridge)** | Repo | Megatron-based training with two-way checkpoint conversion; scheduled for archive on 21 December 2026. |
| <a href="https://github.com/NVIDIA-NeMo/Automodel"><img src="assets/reading-list/logos/github.svg" alt="GitHub" title="GitHub" width="20" height="20"></a> | **[Automodel](https://github.com/NVIDIA-NeMo/Automodel)** | Repo | PyTorch-distributed training library for LLMs and VLMs. |

#### Data and templates

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://huggingface.co/docs/datasets/en/index"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Datasets documentation](https://huggingface.co/docs/datasets/en/index)** | Docs | Official docs for loading, processing and streaming datasets. |
| <a href="https://huggingface.co/docs/transformers/en/chat_templating"><img src="assets/reading-list/logos/huggingface.svg" alt="Hugging Face" title="Hugging Face" width="20" height="20"></a> | **[Chat templates](https://huggingface.co/docs/transformers/en/chat_templating)** | Docs | How chat messages become model-specific token sequences. |

### Channels and Newsletters

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://www.youtube.com/@mesanu1/videos"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[mesanu](https://www.youtube.com/@mesanu1/videos)** | Channel | YouTube channel with careful step-by-step visual explanations. |
| <a href="https://www.youtube.com/@hu-po/streams"><img src="assets/reading-list/logos/youtube.svg" alt="YouTube" title="YouTube" width="20" height="20"></a> | **[hu-po](https://www.youtube.com/@hu-po/streams)** | Channel | Livestreams on ML papers, coding and research. |
| <a href="https://departmentofevals.substack.com/about"><img src="assets/reading-list/logos/substack.svg" alt="Substack" title="Substack" width="20" height="20"></a> | **[Department of Evals](https://departmentofevals.substack.com/about)** | Newsletter | Newsletter on whether AI systems are good for their users, including failed experiments. |

#### AI labs

| Source | Resource | Type | Note |
|:-:|:---|:---|:---|
| <a href="https://thinkingmachines.ai/blog/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Thinking Machines Lab research blog (Connectionism)](https://thinkingmachines.ai/blog/)**<br>Also: [Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/), [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/), [Modular Manifolds](https://thinkingmachines.ai/blog/modular-manifolds/), [End-to-End 4-Bit Training](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/). | Blog | Research blog with posts on 4-bit training, on-policy distillation, LoRA and modular manifolds. |
| <a href="https://aleph-alpha.com/blog/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Aleph Alpha blog](https://aleph-alpha.com/blog/)**<br>Also: [YASA sparse attention](https://aleph-alpha.com/en/blog/sparse-attention-in-bienenelfe-1-1/), [Balancing Experts at Two Scales](https://aleph-alpha.com/en/blog/balancing-experts-at-two-scales/), [Mind the Tokenizer](https://aleph-alpha.com/en/blog/mind-the-tokenizer/), [RL environments are an infra problem](https://aleph-alpha.com/en/blog/why-rl-environments-have-always-been-an-infra-problem/). | Blog | Research and engineering posts on sparse attention, adaptive reasoning, RL environments and tokenizers. |
| <a href="https://pub.sakana.ai/"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Sakana AI research publications](https://pub.sakana.ai/)**<br>Also: [Continuous Thought Machines](https://pub.sakana.ai/ctm/), [DroPE context extension](https://pub.sakana.ai/DroPE/), [Transformer²](https://sakana.ai/transformer-squared/), [Evolutionary Model Merge](https://sakana.ai/evolutionary-model-merge/). | Research | Interactive research publications, including LLM-guided algorithm discovery and the Continuous Thought Machine. |
| <a href="https://bfl.ai/research"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Black Forest Labs research](https://bfl.ai/research)**<br>Also: [FLUNG language flow model](https://bfl.ai/research/flung), [Self-Supervised Flow Matching](https://bfl.ai/research/self-flow), [FLUX.2 latent space analysis](https://bfl.ai/research/representation-comparison), [FLUX.1 Kontext paper](https://arxiv.org/abs/2506.15742). | Research | Research papers and technical reports on FLUX models, flow matching and latent space analysis. |
| <a href="https://poolside.ai/research"><img src="assets/reading-list/icons/article.svg" alt="Article" title="Article" width="20" height="20"></a> | **[Poolside research](https://poolside.ai/research)**<br>Also: [Titan distributed training](https://poolside.ai/blog/titan-the-model-factory-s-furnace), [Code execution environment](https://poolside.ai/blog/designing-a-world-class-code-execution-environment), [Benchmark hacking](https://poolside.ai/blog/through-the-looking-glass), [Laguna XS.2 and M.1 deep dive](https://poolside.ai/blog/laguna-a-deeper-dive). | Research | The Model Factory platform for training, evaluation, RL from code execution and data mixing. |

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

### About

I am **Ali Hashemi**, Ph.D. (TU Berlin), an AI/ML researcher working on LLM evaluation, benchmarking, model compression and efficient inference.

This list collects resources I have read, watched or used, covering data, training, evaluation, inference and systems for LLMs. Each one is chosen for practical depth. Within every subsection, free resources come first and paid ones are labelled (paid).

<p>
<a href="https://alihashemi-ai.github.io"><img src="https://img.shields.io/badge/Website-0969da?style=flat&logo=googlechrome&logoColor=white" alt="Website"></a>
<a href="https://www.linkedin.com/in/alihashemi-ai"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat" alt="LinkedIn"></a>
<a href="https://github.com/AliHashemi-ai"><img src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white" alt="GitHub"></a>
<a href="https://scholar.google.com/citations?user=rCcFTFgAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google_Scholar-4285F4?style=flat&logo=googlescholar&logoColor=white" alt="Google Scholar"></a>
<a href="https://orcid.org/0000-0003-4957-4630"><img src="https://img.shields.io/badge/ORCID-A6CE39?style=flat&logo=orcid&logoColor=white" alt="ORCID"></a>
</p>

### Contributing

Suggestions and fixes are welcome.

- **Suggest a resource or report a broken link:** [open an issue](https://github.com/AliHashemi-ai/awesome-llm-engineering/issues/new).
- **Please include:** the link, the section it belongs in, one sentence on why it is useful, and whether it is free or paid.
- **What gets in:** practical, high quality, publicly reachable, and with no timestamps in video links.
- **Pull requests** are welcome too. Keep each one to a few related entries, and run `python3 scripts/build-reading-list-site.py` so the explorer data and the knowledge graph stay in sync (`python3 scripts/build-knowledge-graph.py --preview` also refreshes the graph image).

If you find this list useful, a star helps others find it.

## License and attribution

Original notes and annotations in this repository are licensed under [CC BY 4.0](LICENSE). Linked resources remain subject to their respective licenses. Articles credit their sources; commentary and opinions are my own.
