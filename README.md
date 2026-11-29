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

Selected talks, papers, courses, documentation and tools, grouped by topic. Titles and authors follow the source pages; some titles are shortened for readability. All credit belongs to the original authors.

- [Evaluation and LLM-as-judge](#evaluation-and-llm-as-judge)
- [Data and synthetic data](#data-and-synthetic-data)
- [Training and scaling](#training-and-scaling)
- [MoE](#moe)
- [Inference](#inference)
- [GPUs and systems](#gpus-and-systems)
- [Agents and new ideas](#agents-and-new-ideas)
- [Courses and lecture series](#courses-and-lecture-series)
- [Channels](#channels)

### Evaluation and LLM-as-judge

| Title | Author / org | Note |
|---|---|---|
| [Stanford CME295 Transformers & LLMs, Lecture 8: LLM Evaluation](https://www.youtube.com/watch?v=8fNP4N46RRo&t=2328s) | Afshine Amidi and Shervine Amidi (Stanford Online) | A Stanford lecture on evaluating LLM output, from human ratings and rule-based metrics (BLEU, ROUGE, METEOR) to LLM-as-a-judge, then factuality, agent evaluation and benchmarks such as MMLU, SWE-bench and Tau-Bench. The official chapter on position, verbosity and self-enhancement bias starts at 38:47. Also: [syllabus](https://cme295.stanford.edu/syllabus/2025/), [slides](https://cme295.stanford.edu/slides/fall25-cme295-lecture8.pdf). |
| [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) | Lianmin Zheng, Wei-Lin Chiang, Ying Sheng et al. | Shows that a strong LLM can agree closely with humans when judging chatbot answers, and introduces MT-Bench and Chatbot Arena as evaluation setups. It also measures three judge biases (position, verbosity and self-enhancement) that later lectures, including CME295, build on. |
| [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) | Ruth Appel, Evan Frondorf, Jeremy Hadfield et al. (Anthropic) | Walks through how Anthropic designs, runs and reports safety evaluations that inform whether a model is ready to deploy and which safeguards to ship with it. Written for teams who need to measure a model's tendency to cause harm, not only its raw capabilities. |
| [Scaling FineWeb to 1000+ languages, Step 1: finding signal in 100s of evaluation tasks](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks) | Hynek Kydlíček, Guilherme Penedo, Clémentine Fourier, Nathan Habib, Thomas Wolf (Hugging Face) | The FineWeb team screens hundreds of multilingual evaluation tasks to find the ones that give a reliable signal in small-scale training ablations, as the first step toward a FineWeb covering 1,000+ languages. Most useful if you have to pick evals for early training runs, especially outside English. |
| [Department of Evals](https://departmentofevals.substack.com/about) | The Evals team at Braintrust | A Substack from the evals team at Braintrust on whether an AI system is good for the people using it, not only on a leaderboard, covering eval methodology, analysis and experiments that flopped. |
| [Give Me 45 Minutes, I'll Make LLM Evaluation Click Forever](https://www.youtube.com/watch?v=5NCmJA8VoAE&t=303s) | Zachary Huang | A 45-minute tour of how LLM benchmarks evolved, from GLUE and MMLU through Chatbot Arena, Humanity's Last Exam, SWE-bench and METR's time horizon, ending with Goodhart's law and how to read a model launch table. The link starts at 5:03. |
| [Evaluation, Build Your Own LLM Workshop #20](https://www.youtube.com/watch?v=S6uLzsqOOUc) | Justin Angel | A workshop on evaluating LLMs that walks through leaderboards, benchmarks, LAMBADA, MMLU and perplexity, with examples for a small model trained from scratch. |
| [From Vibes to Production: Evaluating and Shipping AI Agents That Work 101](https://www.youtube.com/watch?v=qZj7sqmidqA) | Laurie Voss (Arize AI), talk at AI Engineer | Uses a financial analysis agent whose correctness judge rejected all 13 reports, then shows why a faithfulness evaluator that sees the agent's sources is more useful. Also covers tracing the run and adding cheap deterministic checks. |
| [How to Evaluate AI Agents: Benchmark Design (Stanford CS329Z Lecture 12)](https://www.youtube.com/watch?v=_iVIugwpiUI&t=300s) | John Yang (Stanford), lecture on Stanford Online | John Yang's CS329Z lecture on why AI agents are hard to evaluate and what makes a benchmark trustworthy, including a 4-tuple framework (request, environment, stopping criteria, and scorer), task formulation versus evaluation protocol, harness effects, contamination, and the properties of a good agent benchmark. The link starts at 5:00, in the chapter on how evaluation moved from next-token prediction to NLP benchmarks. |
| [LLM-as-a-Judge: How to Grade AI Agents (Stanford CS329Z Lecture 13)](https://www.youtube.com/watch?v=J61-q-mk9y0) | John Yang (Stanford), lecture on Stanford Online | John Yang's lecture from Stanford CS329Z (Engineering AI Agents) on whether you can trust an LLM to grade an AI agent. It covers the three types of graders, how to design judge prompts, known LLM-judge biases, pairwise versus pointwise evaluation, pass@k versus pass^k, evaluation harness design, and Anthropic's roadmap for agent evals (steps 0 through 8). |
| [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, and Jiri De Jonghe (Anthropic) | An Anthropic engineering post (January 2026) on how to evaluate AI agents, covering the structure of an eval, types of graders (code-based, model-based, and human), capability versus regression tests, and non-determinism. It also lays out a practical roadmap for agent evals, from starting early (step 0) to keeping evaluation suites healthy long-term (step 8). |
| [Terminal-Bench: Evaluating AI Agents (Stanford CS329Z Guest Lecture)](https://www.youtube.com/watch?v=7GW-9ug2nvw) | Alex Shaw and Ryan Marten (Laude Institute), guest lecture on Stanford Online | A CS329Z guest lecture by the co-creators of Terminal-Bench on why evals have become the source of truth for agent software, and how the benchmark measures whether agents can complete hard, real-world tasks in a terminal. They also cover how to write tasks, design verifiers, prevent reward hacking, and maintain a benchmark with their open-source framework, Harbor. |
| [Why benchmarking is hard](https://epoch.ai/gradient-updates/why-benchmarking-is-hard) | Florian Brand and Jean-Stanislas Denain (Epoch AI) | An Epoch AI Gradient Updates post (December 2025) on why two scores on the same benchmark are hard to compare. The authors split the problem into benchmark setup and model access, and argue that switching scaffolds changed GPT-5's SWE-bench Verified score by up to 11%, while bugs and instabilities in API providers are the biggest source of evaluation errors, particularly for newer models. |

### Data and synthetic data

| Title | Author / org | Note |
|---|---|---|
| [The Synthetic Data Playbook: Generating Trillions of the Finest Tokens](https://huggingface.co/spaces/HuggingFaceFW/finephrase) | Joël Niklaus, Guilherme Penedo, Hynek Kydlíček, Elie Bakouch, Lewis Tunstall, Ed Beeching, Thibaud Frere, Colin Raffel, Leandro von Werra, Thomas Wolf (Hugging Face) | A Hugging Face playbook on turning noisy web text into synthetic pretraining data. The team ran hundreds of rephrasing setups, generated over a trillion tokens, and released FinePhrase, a 486B-token mix that beat the synthetic baselines they compared. Useful sections: [introduction](https://huggingface.co/spaces/HuggingFaceFW/finephrase#introduction) and [math rephrasing, when worse outputs win](https://huggingface.co/spaces/HuggingFaceFW/finephrase#math-rephrasing-when-worse-outputs-win). |
| [What Makes Good Synthetic Pretraining Data](https://www.youtube.com/watch?v=Nk2HpRb1Vl4) | Joël Niklaus, interviewed on Deep Learning with Yacine | An interview with Joël Niklaus, a FinePhrase author at Hugging Face, on what makes synthetic pretraining data useful, including the team's 90 controlled experiments and some counterintuitive results. A second interview, [How to Generate Synthetic Pretraining Data?](https://www.youtube.com/watch?v=bKdc0vpezw8), covers how the team built the pipelines and published the artifacts. |
| [Building Synthetic Data Pipelines for Open Research and Scalable AI Development](https://www.youtube.com/watch?v=s_o0myJzh30) | Maarten Van Segbroeck (NVIDIA), talk on NVIDIA Developer | Argues that synthetic data should be manufactured on purpose, not leftover from scraping, and introduces NeMo Data Designer, an open-source toolkit for building domain-specific datasets with compound AI systems and personas. |
| [How to Curate Text Data for LLM Pretraining with NVIDIA NeMo Curator](https://www.youtube.com/watch?v=3N-z1FgWbxw) | NVIDIA Developer | A tutorial on NVIDIA NeMo Curator, a GPU-accelerated toolkit for cleaning, filtering, de-duplicating and redacting sensitive information in pretraining text, demonstrated on the TinyStories dataset. |
| [Optimizing Pretraining Data Mixes with LLM-Estimated Utility](https://huggingface.co/blog/WillHeld/utilimax-and-medu) | Will Held | Introduces a method for balancing utility, diversity and scale in pretraining mixtures, using LLM estimates of source utility, and compares it with simpler mixing heuristics. |
| [Data Mixing for Large Language Models Pretraining: A Survey and Outlook](https://arxiv.org/abs/2604.16380) | Zhuo Chen, Yuxuan Miao, Supryadi, Deyi Xiong | Surveys domain-level sampling strategies for pretraining, organized into static and dynamic methods, with attention to performance, cost and transferability. [PDF](https://arxiv.org/pdf/2604.16380). |
| [Datasets documentation](https://huggingface.co/docs/datasets/en/index) | Hugging Face | Official documentation for loading, processing and streaming datasets with Hugging Face Datasets. |

### Training and scaling

#### Distributed training

| Title | Author / org | Note |
|---|---|---|
| [The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook) | Nouamane Tazi, Ferdinand Mom, Haojun Zhao, Phuc Nguyen, Mohamed Mekkouri, Leandro von Werra, Thomas Wolf (Hugging Face) | Hugging Face's guide to training LLMs on large GPU clusters, built on more than 4,000 scaling experiments on up to 512 GPUs. Covers data, tensor, pipeline, context and expert parallelism, ZeRO, kernels and overlapping compute with communication. Video versions: a [walkthrough](https://www.youtube.com/watch?v=og8Y6z2xC0I) on Thomas Wolf's channel, and Nouamane Tazi's talks at [BLISS Berlin](https://www.youtube.com/watch?v=_Ig6_gAgFaQ), the [PyTorch Foundation](https://www.youtube.com/watch?v=8XXfOj-IUdY), [GPU MODE](https://www.youtube.com/watch?v=1E8GDR8QXKw) (long lecture) and [Stanford CS25](https://www.youtube.com/watch?v=I5BKi32IEa8) (adds MoE). |
| [Distributed LLM Training Explained: Data, Tensor and Pipeline Parallelism](https://www.youtube.com/watch?v=dHAEc9dmsF4) | Codemia | Works through training a 70B model on 512 GPUs, covering data parallelism, ZeRO and FSDP, tensor and pipeline parallelism, activation checkpointing, and what goes wrong on a long run. |
| [Efficiently Scale LLM Training Across a Large GPU Cluster with Alpa and Ray](https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/) | Jiao Dong, Hao Zheng, Lianmin Zheng, Phi Nguyen | Explains how Alpa automatically searches for a mix of inter-operator and intra-operator parallelism and uses Ray to run that plan across a large GPU cluster. |
| [Accelerate documentation](https://huggingface.co/docs/accelerate/en/index) | Hugging Face | Official documentation for running PyTorch training across devices with mixed precision, FSDP and DeepSpeed. |
| [PyTorch Distributed Overview](https://docs.pytorch.org/tutorials/beginner/dist_overview.html) | PyTorch | Official map of PyTorch's distributed APIs (DDP, FSDP, tensor parallel, RPC). Worth a skim before picking Accelerate or Megatron. |

#### Foundations and pretraining

| Title | Author / org | Note |
|---|---|---|
| [Mastering LLM Techniques: Training](https://developer.nvidia.com/blog/mastering-llm-techniques-training/) | Anjali Shah, Tiffany Yeung, Annamalai Chockalingam (NVIDIA) | NVIDIA's technical overview of the building blocks used when training transformer LLMs, including encoder and decoder architectures, subword tokenization, self-attention, and faster attention variants such as FlashAttention, multi-query and grouped-query attention. |
| [Techniques for Efficient and Reproducible Foundation Model Pre-Training](https://www.youtube.com/watch?v=vHCVNr0uX_k) | Dan Su (NVIDIA), talk on NVIDIA Developer | An inside look at the Nemotron pretraining workflow, including how the team curates data (Nemotron-CC and math), sets mixture and ordering, and iterates on model architecture, with an emphasis on releasing data and recipes. |
| [Understanding the end-to-end LLM training and inference pipeline](https://www.youtube.com/watch?v=V2L6hufE2X4) | Mark Moyou, talk at PyData | An end-to-end review of the LLM pipeline, from pretraining, SFT, instruction tuning and RLHF to parameter-efficient fine-tuning, context length, attention variants, deployment performance, cost and GPU choice. |
| [NVIDIA NeMo Accelerates LLM Innovation with Hybrid State Space Model Support](https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/) | Ashraf Eassa (NVIDIA) | Describes how NVIDIA NeMo and Megatron-Core added support for pretraining and fine-tuning hybrid state space models, including Mamba-style and hybrid SSM architectures. |

#### Post-training

| Title | Author / org | Note |
|---|---|---|
| [Give Me 42 Minutes, I'll Make LLM Post-Training Click Forever](https://www.youtube.com/watch?v=5l3l9aEwHlo) | Zachary Huang | Walks through the main post-training methods, including SFT and chat templates, RLHF with PPO and DPO, RLVR and GRPO for thinking models, distillation, tool use, and a Qwen3 recipe. |
| [Today's Most Impactful Post-Training Research Directions](https://www.youtube.com/watch?v=Ud4sQz-5TOk&t=2130s) | Nathan Lambert, talk at Cornell University | A Cornell talk by Nathan Lambert on open language model post-training, including a recap of the field, concrete open problems (character training, agentic RL, open-source RL environments, reasoning efficiency and scaling laws), and how to choose academic research problems in a more agentic era. The link starts at 35:30, in the chapter on RSI and the nature of academic research. |
| [Reinforcement Learning, Kernels, Reasoning, Quantization & Agents (Full Workshop)](https://www.youtube.com/watch?v=OkEGJ5G3foU) | Daniel Han, workshop at AI Engineer | A full workshop by Daniel Han (Unsloth) on reinforcement learning for LLMs, including reward design and agents, plus GPU kernels and how models such as DeepSeek-R1 can be quantized to very low bit-widths while keeping accuracy. |
| [Chat templates](https://huggingface.co/docs/transformers/en/chat_templating) | Hugging Face | Explains how Transformers converts chat messages into model-specific token sequences, including role markers and generation prompts. |

#### Pruning and distillation

| Title | Author / org | Note |
|---|---|---|
| [LLM Model Pruning and Knowledge Distillation with NVIDIA NeMo Framework](https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/) | Gomathy Venkata Krishnan, Vinh Nguyen, Shashank Verma, Asha Anoosheh (NVIDIA) | A worked NeMo tutorial that fine-tunes a Llama 3.1 8B teacher, prunes it to 4B and applies knowledge distillation using WikiText-103. |
| [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679) | Saurav Muralidharan, Sharath Turuvekere Sreenivas, Raviraj Joshi, Marcin Chochowski, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Jan Kautz, Pavlo Molchanov | Studies depth, width, attention and MLP pruning followed by distillation. Derives 8B and 4B Minitron models from Nemotron-4 15B with up to 40x fewer training tokens than training from scratch. |
| [Everything You Need to Know about Knowledge Distillation](https://huggingface.co/blog/Kseniase/kd) | Alyona Vert, edited by Ksenia Se | Introduces teacher-student distillation, its main variants, scaling laws, limitations and applications to model compression. |
| [Model-Optimizer examples/gpt-oss](https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss) | NVIDIA | Recipes for quantization-aware training of gpt-oss 20B and 120B in MXFP4, with full SFT and LoRA variants and a script that converts checkpoints for TensorRT-LLM, vLLM and SGLang. Part of NVIDIA Model Optimizer, which also covers distillation, pruning and speculative decoding. |

### MoE

| Title | Author / org | Note |
|---|---|---|
| [Mixture of Experts Explained](https://huggingface.co/blog/moe) | Omar Sanseviero, Lewis Tunstall, Philipp Schmid, Sourab Mangrulkar, Younes Belkada, Pedro Cuenca (Hugging Face) | Introduces sparse expert routing, load balancing and Switch Transformers, with discussion of training and inference tradeoffs. Read it before the handbook below. |
| [The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost) | Nouamane Tazi, Leandro von Werra, Thomas Wolf (Hugging Face) | A practical guide to training MoE models with Megatron-LM, covering routing, load balancing, expert parallelism, communication and cluster setup. See also [section 3.2, who selects](https://huggingface.co/spaces/huggingface/moe-blogpost#s-3-2-who-selects). |
| [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | NVIDIA | NVIDIA's framework for training transformer models at scale, including distributed MoE training. Includes the [MoE token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/d6316eb45bf1bfbb6f1f848c0b56e55166564d80/megatron/core/transformer/moe/token_dispatcher.py#L652-L657). |

### Inference

| Title | Author / org | Note |
|---|---|---|
| [Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/) | Shashank Verma and Neal Vaidya (NVIDIA) | Explains prefill and decoding, KV-cache memory, attention optimizations, batching, quantization and speculative decoding. |
| [The Engineering Behind LLM Inference: Inside the GPU](https://www.youtube.com/watch?v=cbEhkd4ZeKs) | PY | Explains why, when a model generates tokens, the GPU can spend most of its time waiting on memory rather than doing math, and what that means for the engineering of LLM inference. |
| [Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4) | Caleb Writes Code | Introduces llama.cpp, vLLM, SGLang, TensorRT-LLM and TGI, explaining the serving problems that motivated different inference engines. |
| [Give Me 1 Hour, I'll Make LLM Inference Engines Click Forever](https://www.youtube.com/watch?v=I2QhfZ0aVmk) | Zachary Huang | A one-hour walkthrough of how an inference engine runs, from the prefill and decode loop and the KV cache, through continuous batching, PagedAttention, prefix caching, scheduling, speculative decoding, quantization and parallelism, ending with vLLM and SGLang. |
| [How LLMs survive in low precision: Quantization Fundamentals](https://www.youtube.com/watch?v=qoQJq5UwV1c) | Julia Turc | Explains quantization, integer and floating-point formats, PTQ versus QAT, and the roles of scale, zero point, clipping and fixed-point arithmetic. |

### GPUs and systems

| Title | Author / org | Note |
|---|---|---|
| [How To Scale Your Model](https://jax-ml.github.io/scaling-book/) | Jacob Austin, Sholto Douglas, Roy Frostig, Anselm Levskaya, Charlie Chen, Sharad Vikram, Federico Lebron, Peter Choy, Vinay Ramasesh, Albert Webson, Reiner Pope (Google DeepMind) | A systems book on LLM training and inference, covering accelerator hardware, roofline analysis, communication and parallelism, with worked examples and exercises. |
| [How to Think About GPUs](https://jax-ml.github.io/scaling-book/gpus/) | Jacob Austin, Swapnil Patil, Adam Paszke (Google DeepMind) and Reiner Pope (MatX) | Explains NVIDIA GPU architecture, networking, collective communication and roofline analysis for distributed LLM workloads, with comparisons to TPUs. This is the GPU chapter of How To Scale Your Model. |
| [TransformerEngine](https://github.com/NVIDIA/TransformerEngine) | NVIDIA | NVIDIA's library for speeding up Transformer layers on NVIDIA GPUs with low-precision formats: FP8 on Hopper, Ada, Blackwell and Rubin, and MXFP8 and NVFP4 on Blackwell. Works with PyTorch and JAX. |

### Agents and new ideas

| Title | Author / org | Note |
|---|---|---|
| [Loop Engineering explained in 8min..](https://www.youtube.com/watch?v=4biXYSNkn9Y) | Caleb Writes Code | A short explainer of loop engineering: after prompt, context and harness engineering, putting loops around the agent and its environment so it can handle a wider scope of work. |
| [Weight-Space Programming explained in 10min..](https://www.youtube.com/watch?v=77hHgDkbtLI) | Caleb Writes Code | Introduces weight-space programming, the idea that an LLM can inspect and edit another model's weights, illustrated with Astra inferring what a model was trained to do and where to change it. |

### Courses and lecture series

| Title | Author / org | Note |
|---|---|---|
| [CS25: Transformers United V6](https://web.stanford.edu/class/cs25/) | Steven Feng, Karan Singh, Michael C. Frank, Christopher Manning (Stanford) | Stanford's seminar on Transformer research, now in its sixth run, with a guest speaker most weeks. Talks are on the [recordings page](https://web.stanford.edu/class/cs25/recordings/) and the [Stanford Online playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM). |
| [CS25 V6: From Representation Learning to World Modeling](https://www.youtube.com/watch?v=GBd7iuJkW08) | Hazel Nam (Brown University) and Lucas Maes (Mila), seminar on Stanford Online | A CS25 V6 seminar on how world models are shifting from reconstruction toward prediction in latent space, illustrated with two recent JEPA-based approaches. |
| [Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/) | Diyi Yang, Michael Ryan, and John Yang (Stanford University) | A Stanford graduate course (Fall 2026) on engineering agentic systems, covering RAG, tool use, agent loops, data, evaluation and frameworks such as DSPy. The schedule and materials are on the course site. |
| [LLM Course](https://github.com/mlabonne/llm-course) | Maxime Labonne | Roadmaps and Colab notebooks for learning LLM fundamentals, fine-tuning and application development, released under Apache-2.0. |
| [Post-training of LLMs](https://www.deeplearning.ai/courses/post-training-of-llms) | Banghua Zhu (University of Washington and Nexusflow), course on DeepLearning.AI | A short DeepLearning.AI course (1 hour 26 minutes) on three post-training methods: supervised fine-tuning, direct preference optimization, and online RL (including PPO and GRPO). Labs walk through turning a base model into an instruct model, changing a chat assistant's identity, and improving math skills with a verifiable reward. |
| [Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training) | Sharon Zhou (AMD), course on DeepLearning.AI | A DeepLearning.AI course (13 hours 19 minutes, 5 modules) on turning a pretrained LLM into a production-ready model. It covers SFT, RLHF, reward modeling, PPO, GRPO and LoRA, then evaluation, post-training data, and production pipelines. |

### Channels

| Title | Author / org | Note |
|---|---|---|
| [mesanu](https://www.youtube.com/@mesanu1/videos) | mesanu | A YouTube channel that explains hard technical ideas with careful step-by-step visuals. |
| [hu-po](https://www.youtube.com/@hu-po/streams) | hu-po | Livestreams walking through ML papers, coding and research, with a public Discord and GitHub. |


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
