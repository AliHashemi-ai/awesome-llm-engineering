<div align="center">

# 📚 Awesome LLM Engineering

**A curated reading list and notes on LLM training, data, evaluation, inference and systems, distilled from talks and lectures.**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![Website](https://img.shields.io/badge/Website-alihashemi--ai.github.io-blue)](https://alihashemi-ai.github.io)

</div>

---

## 🗺️ Topics

| # | Topic | What you'll find |
|---|---|---|
| 01 | [🧠 LLM Fundamentals](topics/01-llm-fundamentals/) | Transformers, tokenization, scaling laws |
| 02 | [🏋️ **LLM Training**](topics/02-llm-training/) | Pre-training, SFT, LoRA, RLHF/DPO, distributed training |
| 03 | [🗂️ **Data for AI**](topics/03-data/) | Data curation, synthetic data, quality, contamination |
| 04 | [📏 **AI Evals**](topics/04-ai-evals/) | Benchmarks, LLM-as-a-judge, human evals, app evals. See [Position bias in LLM-as-a-judge](topics/04-ai-evals/2026-11-25-llm-judge-position-bias.md). |
| 05 | [⚡ Inference & Deployment](topics/05-inference-and-deployment/) | Serving, quantization, cost & latency |
| 06 | [🤖 Agents & Applications](topics/06-agents-and-applications/) | Prompting, RAG, agents, tool use |
| 07 | [🔍 Interpretability & Safety](topics/07-interpretability-and-safety/) | XAI, mech interp, uncertainty, alignment |
| 08 | [🌍 AI Research & Industry](topics/08-ai-research-and-industry/) | Trends, strategy, careers |

## 🧭 Suggested learning path

```
Fundamentals ──► Data ──► Training ──► Evals ──► Inference ──► Applications
     01            03         02          04          05             06
```

New to LLMs? Start with **01**. Building or fine-tuning models? Go to **03 → 02 → 04**.
Shipping AI products? Start with **06** and **04**.

## 🆕 Latest

| Date | Article | Topic | Slides |
|---|---|---|---|
| 2026-11-25 | [Position bias in LLM-as-a-judge](topics/04-ai-evals/2026-11-25-llm-judge-position-bias.md) | [AI Evals](topics/04-ai-evals/) | _forthcoming_ |

## 📦 What's in each article

Every article follows the same format, so content is easy to scan:

- **TL;DR**: the key insight in two sentences
- **Key insights**: the main ideas, with timestamps back to the original talk
- **My perspective**: commentary and how it connects to practice and research
- **Takeaways**: what to remember or apply
- **Slides**: a downloadable deck (PDF) in [`slides/`](slides/)

## 📖 Reading list

Talks, papers, courses and tools, grouped by topic. Titles and authors are taken from the source pages. All credit belongs to the original authors.

- [Evaluation and LLM-as-judge](#evaluation-and-llm-as-judge)
- [Data and synthetic data](#data-and-synthetic-data)
- [Training and scaling](#training-and-scaling)
- [MoE](#moe)
- [Inference](#inference)
- [GPUs and systems](#gpus-and-systems)
- [Courses and lecture series](#courses-and-lecture-series)
- [Channels](#channels)

A shorter list of foundational papers is in [resources/reading-list.md](resources/reading-list.md).

### Evaluation and LLM-as-judge

| Title | Author / org | Note |
|---|---|---|
| [Stanford CME295 Lecture 8: LLM Evaluation](https://www.youtube.com/watch?v=8fNP4N46RRo&t=2328s) | Afshine Amidi and Shervine Amidi (Stanford Online) | A full Stanford lecture on how to evaluate LLM output quality, from human ratings and rule-based metrics (BLEU, ROUGE, METEOR) to LLM-as-a-judge, then factuality, agent evaluation and benchmarks such as MMLU, SWE-bench and Tau-Bench. Position, verbosity and self-enhancement bias start at 38:48. Also: [syllabus](https://cme295.stanford.edu/syllabus/2025/), [slides](https://cme295.stanford.edu/slides/fall25-cme295-lecture8.pdf). |
| [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) | Lianmin Zheng, Wei-Lin Chiang, Ying Sheng et al. | Shows that a strong LLM can agree closely with humans when judging chatbot answers, and introduces MT-Bench and Chatbot Arena as evaluation setups. It also measures three judge biases (position, verbosity and self-enhancement) that later lectures, including CME295, build on. |
| [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) | Anthropic | Walks through how Anthropic designs, runs and reports safety evaluations that inform whether a model is ready to deploy and which safeguards to ship with it. Written for teams who need to measure a model's tendency to cause harm, not only its raw capabilities. |
| [FineTasks: finding signal in 100s of evaluation tasks](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks) | Hynek Kydlíček, Guilherme Penedo, Clémentine Fourier, Nathan Habib, Thomas Wolf (Hugging Face) | Describes how the FineWeb team searched hundreds of evaluation tasks to find ones that actually give a useful training signal, as the first step toward a multilingual FineWeb covering more than 1,000 languages. Most useful if you are choosing or filtering evals, especially outside English, rather than only running a standard benchmark suite. |
| [Department of Evals](https://departmentofevals.substack.com/about) | The Evals team at Braintrust | A Substack from the evals team at Braintrust about whether an AI system is actually good for the people using it, not only on a leaderboard. Good ongoing reading if you want practice-oriented writing on eval methodology and analysis. |
| [Give Me 45 Minutes, I'll Make LLM Evaluation Click Forever](https://www.youtube.com/watch?v=5NCmJA8VoAE&t=303s) | Zachary Huang | A 45-minute tour of how LLM benchmarks evolved, from GLUE and MMLU through Chatbot Arena, Humanity's Last Exam, SWE-bench and METR's time horizon, ending with Goodhart's law and how to read a model launch table. The link starts at 5:03; watch from the beginning if you want the full arc. |
| [Evaluation, Build Your Own LLM Workshop #20](https://www.youtube.com/watch?v=S6uLzsqOOUc) | Justin Angel | A workshop session on evaluating LLMs that walks through leaderboards, benchmarks, LAMBADA, MMLU and perplexity. A practical intro if you are training your own model and need the basic eval vocabulary. |
| [From Vibes to Production: Evaluating and Shipping AI Agents That Work 101](https://www.youtube.com/watch?v=qZj7sqmidqA) | Laurie Voss (Arize AI), talk at AI Engineer | Uses a financial analysis agent whose correctness judge rejected all 13 reports, then shows why a faithfulness evaluator that sees the agent's sources is more useful. Also covers tracing the run and adding cheap deterministic checks. Best if you are trying to move agent evals beyond vibes. |
| [How to Evaluate AI Agents: Benchmark Design (Stanford CS329Z Lecture 12)](https://www.youtube.com/watch?v=_iVIugwpiUI&t=300s) | John Yang (Stanford), lecture on Stanford Online | John Yang's CS329Z lecture on why AI agents are hard to evaluate and what makes a benchmark trustworthy, including a 4-tuple framework (request, environment, stopping criteria, and scorer), task formulation versus evaluation protocol, harness effects, contamination, and the properties of a good agent benchmark. The link starts at 5:00, in the chapter on how evaluation moved from next-token prediction to NLP benchmarks. |
| [LLM-as-a-Judge: How to Grade AI Agents (Stanford CS329Z Lecture 13)](https://www.youtube.com/watch?v=J61-q-mk9y0) | John Yang (Stanford), lecture on Stanford Online | John Yang's lecture from Stanford CS329Z (Engineering AI Agents) on whether you can trust an LLM to grade an AI agent. It covers the three types of graders, how to design judge prompts, known LLM-judge biases, pairwise versus pointwise evaluation, pass@k versus pass^k, evaluation harness design, and Anthropic's eight-step roadmap for agent evals. |
| [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, and Jiri De Jonghe (Anthropic) | An Anthropic engineering post (January 2026) on how to evaluate AI agents, covering the structure of an eval, types of graders (code-based, model-based, and human), capability versus regression tests, and non-determinism. It also lays out a practical roadmap for agent evals, from starting early (step 0) to keeping evaluation suites healthy long-term (step 8). |
| [Terminal-Bench: Evaluating AI Agents (Stanford CS329Z Guest Lecture)](https://www.youtube.com/watch?v=7GW-9ug2nvw) | Alex Shaw and Ryan Marten (Laude Institute), guest lecture on Stanford Online | A CS329Z guest lecture by the co-creators of Terminal-Bench on why evals have become the source of truth for agent software, and how the benchmark measures whether agents can complete hard, real-world tasks in a terminal. They also cover how to write tasks, design verifiers, prevent reward hacking, and maintain a benchmark with their open-source framework, Harbor. |
| [Why benchmarking is hard](https://epoch.ai/gradient-updates/why-benchmarking-is-hard) | Florian Brand and Jean-Stanislas Denain (Epoch AI) | An Epoch AI Gradient Updates post (December 2025) on why two scores on the same benchmark are hard to compare. The authors split the problem into benchmark setup and model access, and argue that scaffolds have a large effect on agentic benchmarks, especially for weaker models, while bugs and instabilities in API providers are the biggest source of evaluation errors, particularly for newer models. |

### Data and synthetic data

| Title | Author / org | Note |
|---|---|---|
| [The Synthetic Data Playbook (FinePhrase)](https://huggingface.co/spaces/HuggingFaceFW/finephrase) | Joel Niklaus, Guilherme Penedo, Hynek Kydlicek, Elie Bakouch, Lewis Tunstall, Ed Beeching, Thibaud Frere, Colin Raffel, Leandro von Werra, Thomas Wolf (Hugging Face) | A Hugging Face playbook on turning noisy web text into synthetic pretraining data. The team ran hundreds of rephrasing setups, generated over a trillion tokens, and released FinePhrase, a 486B-token mix that beat the synthetic baselines they compared. Start with the [introduction](https://huggingface.co/spaces/HuggingFaceFW/finephrase#introduction), then [math rephrasing, when worse outputs win](https://huggingface.co/spaces/HuggingFaceFW/finephrase#math-rephrasing-when-worse-outputs-win). |
| [What Makes Good Synthetic Pretraining Data](https://www.youtube.com/watch?v=Nk2HpRb1Vl4) | Joël Niklaus, interviewed on Deep Learning with Yacine | An interview with Joël Niklaus, a FinePhrase author at Hugging Face, on what actually makes synthetic pretraining data useful. It walks through the team's 90 controlled experiments and some counterintuitive results, and pairs well with the FinePhrase playbook. |
| [How to Generate Synthetic Pretraining Data?](https://www.youtube.com/watch?v=bKdc0vpezw8) | Joël Niklaus, interviewed on Deep Learning with Yacine | A second interview with Joël Niklaus on how the FinePhrase team built its synthetic pretraining pipelines and published the artifacts. Use it next to "What Makes Good Synthetic Pretraining Data" when you want the process, not only the findings. |
| [Building Synthetic Data Pipelines for Open Research and Scalable AI Development](https://www.youtube.com/watch?v=s_o0myJzh30) | NVIDIA Developer | Maarten Van Segbroeck (NVIDIA) argues that synthetic data should be manufactured on purpose, not leftover from scraping, and introduces NeMo Data Designer, an open-source toolkit for building domain-specific datasets with compound AI systems and personas. Watch it if you need private, scarce or cold-start data rather than another web scrape. |
| [How to Curate Text Data for LLM Pretraining with NVIDIA NeMo Curator](https://www.youtube.com/watch?v=3N-z1FgWbxw) | NVIDIA Developer | A tutorial on NVIDIA NeMo Curator, a GPU-accelerated toolkit for cleaning, filtering, de-duplicating and redacting sensitive information in pretraining text, demonstrated on the TinyStories dataset. Good if you need a concrete curation pipeline rather than a high-level data talk. |
| [Optimizing Pretraining Data Mixes with LLM-Estimated Utility](https://huggingface.co/blog/WillHeld/utilimax-and-medu) | Will Held | Introduces UtiliMax, which balances estimated utility, diversity and scale when mixing pretraining sources, and MEDU, which uses an LLM to estimate how useful each source is. Worth reading if you are choosing mixture weights; the post also notes that simple heuristics often still do surprisingly well. |
| [Data Mixing for Large Language Models Pretraining: A Survey and Outlook](https://arxiv.org/abs/2604.16380) | Zhuo Chen, Yuxuan Miao, Supryadi, Deyi Xiong | A survey of data mixing for LLM pretraining: how to set domain-level sampling weights under a compute or data budget, organized into static versus dynamic methods, with trade-offs and open problems. The paper to read if you want the landscape, not just one mixing recipe. [PDF](https://arxiv.org/pdf/2604.16380). |
| [Datasets documentation](https://huggingface.co/docs/datasets/en/index) | Hugging Face | Official docs for Hugging Face Datasets: load a dataset in one line, then process or stream it for training, with Apache Arrow under the hood and tight Hub integration. Start here if you need to get a corpus into a training or eval script. |

### Training and scaling

| Title | Author / org | Note |
|---|---|---|
| [The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook) | Nouamane Tazi, Ferdinand Mom, Haojun Zhao, Phuc Nguyen, Mohamed Mekkouri, Leandro von Werra, Thomas Wolf (Hugging Face) | Hugging Face's guide to training LLMs on large GPU clusters, based on more than 4,000 scaling experiments on up to 512 GPUs. It covers the main parallelism strategies, ZeRO, kernels and communication overlap, and is the written reference if you are planning or debugging a multi-GPU training run. |
| [The Ultra-Scale Playbook (video)](https://www.youtube.com/watch?v=og8Y6z2xC0I) | ThomWolf | A podcast-style walkthrough of the Ultra-Scale Playbook, covering 5D parallelism, ZeRO, CUDA kernels and why compute and communication need to overlap. Aimed at builders who would rather listen first, then go back to the book for the plots and details. |
| [Scaling LLM Training to Thousands of GPUs](https://www.youtube.com/watch?v=_Ig6_gAgFaQ) | Nouamane Tazi (Hugging Face), talk at BLISS e.V. Berlin | Nouamane Tazi (Hugging Face) on the infrastructure needed to scale LLM training to thousands of GPUs, including communication overhead, memory issues, numerical stability and which parallelism setups work or fail in practice. A talk-length version of the problems treated in the Ultra-Scale Playbook. |
| [The Ultra-Scale Talk: Scaling Training to Thousands of GPUs](https://www.youtube.com/watch?v=8XXfOj-IUdY) | Nouamane Tazi (Hugging Face), talk at the PyTorch Foundation | Nouamane Tazi's Ultra-Scale talk at the PyTorch Foundation on scaling training to thousands of GPUs. Same author and theme as the playbook; useful if you want that material in a conference-talk format. |
| [Lecture 48: The Ultra Scale Playbook](https://www.youtube.com/watch?v=1E8GDR8QXKw) | GPU MODE | Nouamane Tazi presents the Ultra-Scale Playbook in a long GPU MODE lecture, with chapters on data, tensor, context, pipeline and expert parallelism, then 5D parallelism together. Best if you want the playbook taught at a slower, classroom pace. |
| [CS25 V6: The Ultra-Scale Talk](https://www.youtube.com/watch?v=I5BKi32IEa8) | Stanford Online | A Stanford CS25 seminar with Nouamane Tazi on the practicalities of ultra-scale training, how 5D parallelism stretches a run across huge GPU clusters, and the extra scaling and stability issues that Mixture-of-Experts models add. |
| [How To Scale Your Model](https://jax-ml.github.io/scaling-book/) | Jacob Austin, Sholto Douglas, Roy Frostig, Anselm Levskaya, Charlie Chen, Sharad Vikram, Federico Lebron, Peter Choy, Vinay Ramasesh, Albert Webson, Reiner Pope (Google DeepMind and MatX) | A book on the systems side of scaling LLMs: how TPUs and GPUs work and talk to each other, how models actually run on that hardware, and how to parallelize training and inference so they stay efficient at large scale. Start here if you want the mental models (including rooflines) behind the playbooks above. |
| [Distributed LLM Training Explained: Data, Tensor and Pipeline Parallelism](https://www.youtube.com/watch?v=dHAEc9dmsF4) | Codemia | Works through training a 70B model on 512 GPUs, covering data parallelism, ZeRO and FSDP, tensor and pipeline parallelism, activation checkpointing, and what actually goes wrong on a long run. A clear end-to-end picture if distributed training still feels abstract. |
| [Give Me 42 Minutes, I'll Make LLM Post-Training Click Forever](https://www.youtube.com/watch?v=5l3l9aEwHlo) | Zachary Huang | Walks through the main post-training methods, including SFT and chat templates, RLHF with PPO and DPO, RLVR and GRPO for thinking models, distillation, tool use, and a Qwen3 recipe. A structured 42-minute map of everything that happens after pretraining. |
| [Today's Most Impactful Post-Training Research Directions](https://www.youtube.com/watch?v=Ud4sQz-5TOk&t=2130s) | Nathan Lambert, talk at Cornell University | A Cornell talk by Nathan Lambert on open language model post-training, including a recap of the field, concrete open problems (character training, agentic RL, open-source RL environments, reasoning efficiency and scaling laws), and how to choose academic research problems in a more agentic era. The link starts at 35:30, in the chapter on RSI and the nature of academic research; watch from the beginning if you want the full arc. |
| [Understanding the end-to-end LLM training and inference pipeline](https://www.youtube.com/watch?v=V2L6hufE2X4) | Mark Moyou, talk at PyData | An end-to-end review of the LLM pipeline, from pretraining, SFT, instruction tuning and RLHF to parameter-efficient fine-tuning, context length, attention variants, deployment performance, cost and GPU choice. Aimed at people who want intuition and a faster path to using training and serving frameworks. |
| [Techniques for Efficient and Reproducible Foundation Model Pre-Training](https://www.youtube.com/watch?v=vHCVNr0uX_k) | NVIDIA Developer | Dan Su (NVIDIA) gives an inside look at the Nemotron pretraining workflow, including how the team curates data (Nemotron-CC and math), sets mixture and ordering, and iterates on model architecture, with an emphasis on releasing data and recipes. Useful if you care about reproducible, open pretraining practice. |
| [Reinforcement Learning, Kernels, Reasoning, Quantization and Agents](https://www.youtube.com/watch?v=OkEGJ5G3foU) | Daniel Han, workshop at AI Engineer | A full workshop by Daniel Han (Unsloth) on reinforcement learning for LLMs, including reward design and agents, plus GPU kernels and how models such as DeepSeek-R1 can be quantized to very low bit-widths while keeping accuracy. For practitioners who want RL, kernels and quantization in one sitting. |
| [Mastering LLM Techniques: Training](https://developer.nvidia.com/blog/mastering-llm-techniques-training/) | Anjali Shah, Tiffany Yeung, Annamalai Chockalingam (NVIDIA) | NVIDIA's technical overview of the building blocks used when training transformer LLMs, including encoder and decoder architectures, subword tokenization, self-attention, and faster attention variants such as FlashAttention, multi-query and grouped-query attention. A written starting point before you dive into a full training playbook. |
| [Efficiently Scale LLM Training Across a Large GPU Cluster with Alpa and Ray](https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/) | Jiao Dong, Hao Zheng, Lianmin Zheng, Phi Nguyen | Explains how Alpa automatically searches for a mix of inter-operator and intra-operator parallelism and uses Ray to run that plan across a large GPU cluster. Read it if you want compiler-style parallelism rather than hand-tuned settings. |
| [NVIDIA NeMo Accelerates LLM Innovation with Hybrid State Space Model Support](https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/) | Ashraf Eassa (NVIDIA) | Describes how NVIDIA NeMo and Megatron-Core added support for pretraining and fine-tuning hybrid state space models. Relevant if you are looking at Mamba-style or hybrid SSM architectures, not only transformers. |
| [Accelerate documentation](https://huggingface.co/docs/accelerate/en/index) | Hugging Face | Hugging Face Accelerate lets you scale PyTorch training and inference with a few lines of code, including mixed precision, DeepSpeed and fully sharded data parallelism, on top of torch.distributed and torch_xla. The docs to start with if you want distributed training without writing a custom launcher. |
| [PyTorch Distributed Overview](https://docs.pytorch.org/tutorials/beginner/dist_overview.html) | PyTorch | Official overview of PyTorch's distributed training APIs. Start here to see which built-in primitive you actually need before you pick a higher-level library such as Accelerate or Megatron. |
| [Chat templates](https://huggingface.co/docs/transformers/en/chat_templating) | Hugging Face | Official Transformers docs on chat templates, the mechanism that turns a list of messages into the exact string a chat model expects. Read this before you train or evaluate a chat model so your prompts match the template the model was trained with. |
| [LLM Model Pruning and Knowledge Distillation with NVIDIA NeMo Framework](https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/) | Gomathy Venkata Krishnan, Vinh Nguyen, Shashank Verma, Asha Anoosheh (NVIDIA) | Shows how to prune an LLM and then restore quality with knowledge distillation in NVIDIA NeMo, following the Minitron-style compression work. A practical companion to the paper below if you want to run the method, not only read about it. |
| [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679) | Saurav Muralidharan, Sharath Turuvekere Sreenivas, Raviraj Joshi, Marcin Chochowski, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Jan Kautz, Pavlo Molchanov | Shows you can prune a trained LLM along depth, width, attention and MLP, then distill it on a small fraction of the original data, instead of training every size from scratch. On the Nemotron-4 family this produced 8B and 4B models at much lower token cost, with competitive MMLU. Read it if you need a smaller model from a larger one you already trained. |
| [Everything You Need to Know about Knowledge Distillation](https://huggingface.co/blog/Kseniase/kd) | Ksenia Se and Alyona Vert | A wide-ranging overview of knowledge distillation, from the classic teacher-student setup to how it is used to compress and transfer LLM behavior. A good map of the topic before you dive into a specific method paper. |
| [Loop Engineering explained in 8min..](https://www.youtube.com/watch?v=4biXYSNkn9Y&t=1s) | Caleb Writes Code | A short explainer of loop engineering: after prompt, context and harness engineering, putting loops around the agent and its environment so it can handle a wider scope of work. Useful if you are building agents and want a compact picture of that shift. |
| [Weight-Space Programming explained in 10min..](https://www.youtube.com/watch?v=77hHgDkbtLI) | Caleb Writes Code | Introduces weight-space programming, the idea that an LLM can inspect and edit another model's weights, illustrated with Astra inferring what a model was trained to do and where to change it. A short look at an emerging, still limited way to work in weight space rather than only with prompts. |

### MoE

| Title | Author / org | Note |
|---|---|---|
| [Mixture of Experts Explained](https://huggingface.co/blog/moe) | Omar Sanseviero, Lewis Tunstall, Philipp Schmid, Sourab Mangrulkar, Younes Belkada, Pedro Cuenca (Hugging Face) | Hugging Face's explanation of Mixture-of-Experts models: how a router sends tokens to a few expert networks so the model can have many parameters without using all of them on every token, plus sparsity, load balancing and Switch Transformers. The standard first read before the training handbook below. |
| [The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost) | Nouamane Tazi, Leandro von Werra, Thomas Wolf (Hugging Face) | A hands-on guide to training Mixture-of-Experts models with Megatron-LM, including how expert selection works. For people who already understand MoE at a high level and now need to actually train one. See also [section 3.2, who selects](https://huggingface.co/spaces/huggingface/moe-blogpost#s-3-2-who-selects). |
| [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | NVIDIA | NVIDIA's research framework for training transformer models at scale, including the MoE machinery used in the handbook above. The codebase to look at if you are implementing large-scale or MoE training, not only reading about it. Includes the [MoE token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/d6316eb45bf1bfbb6f1f848c0b56e55166564d80/megatron/core/transformer/moe/token_dispatcher.py#L652-L657). |

### Inference

| Title | Author / org | Note |
|---|---|---|
| [Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/) | Shashank Verma and Neal Vaidya (NVIDIA) | Covers the two phases of LLM inference (prefill and decode), KV cache growth, model parallelism, attention improvements (MQA, GQA, FlashAttention), PagedAttention, quantization, and serving techniques such as in-flight batching and speculative decoding. The written reference if you are trying to make inference faster or cheaper. |
| [The Engineering Behind LLM Inference: Inside the GPU](https://www.youtube.com/watch?v=cbEhkd4ZeKs) | PY | Explains why, when a model generates tokens, the GPU can spend most of its time waiting on memory rather than doing math, and what that means for the engineering of LLM inference. A short, concrete look inside the GPU if the memory-bound versus compute-bound distinction is still fuzzy. |
| [Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4) | Caleb Writes Code | A short tour of the main LLM inference engines in use today, including llama.cpp, vLLM, SGLang, TensorRT-LLM and TGI, and why so many of them exist. Watch it if you need a 10-minute map before you pick a serving stack. |
| [Give Me 1 Hour, I'll Make LLM Inference Engines Click Forever](https://www.youtube.com/watch?v=I2QhfZ0aVmk) | Zachary Huang | A one-hour walkthrough of how an inference engine actually runs, from the prefill and decode loop and the KV cache, through continuous batching, PagedAttention, prefix caching, scheduling, speculative decoding, quantization and parallelism, ending with vLLM and SGLang as complete engines. Watch it if you want the systems view behind those libraries. |
| [How LLMs survive in low precision: Quantization Fundamentals](https://www.youtube.com/watch?v=qoQJq5UwV1c) | Julia Turc | Goes through what quantization actually is, why integer formats can be faster than floats, how accuracy is preserved, and the difference between post-training quantization and quantization-aware training, with scale, zero-point and fixed-point math included. A clear first watch if you need the fundamentals, not only an API call. |

### GPUs and systems

| Title | Author / org | Note |
|---|---|---|
| [How to Think About GPUs](https://jax-ml.github.io/scaling-book/gpus/) | Jacob Austin, Swapnil Patil, Adam Paszke, Reiner Pope (Google DeepMind and MatX) | The GPU chapter of How To Scale Your Model, a deep dive into how NVIDIA GPUs are put together and how to reason about them if you are used to TPUs (or the other way around). Read it next to the rest of the book if your cluster is GPU-based. |
| [TransformerEngine](https://github.com/NVIDIA/TransformerEngine) | NVIDIA | NVIDIA's library for speeding up Transformer layers on their GPUs, including 8-bit and 4-bit floating point (FP8 and FP4) on Hopper, Ada and Blackwell. Use it when you want those low-precision kernels rather than writing them yourself. |
| [Model-Optimizer examples/gpt-oss](https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss) | NVIDIA | Example recipes in NVIDIA Model Optimizer, a library for quantization, distillation, pruning, architecture search and speculative decoding, applied here to gpt-oss models. Start in this folder if you want a concrete compression example, then read the library README for the rest. |

### Courses and lecture series

| Title | Author / org | Note |
|---|---|---|
| [CS25: Transformers United V6](https://web.stanford.edu/class/cs25/) | Stanford University | Stanford's seminar series on Transformers, with guest lectures from researchers across the field. The course page is the hub; recordings from current and past iterations are linked from the [recordings](https://web.stanford.edu/class/cs25/recordings/) page. |
| [Stanford CS25, Transformers United (playlist)](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM) | Stanford Online | The Stanford Online YouTube playlist for CS25, Transformers United, collecting lecture videos on how transformers moved from NLP into the rest of machine learning. Convenient if you would rather browse talks in YouTube than on the course site. |
| [CS25 V6: From Representation Learning to World Modeling](https://www.youtube.com/watch?v=GBd7iuJkW08) | Stanford Online | A CS25 V6 seminar by Hazel Nam and Lucas Maes (Brown University) on how world models are shifting from reconstruction toward prediction in latent space, illustrated with two recent JEPA-based approaches. Watch it if you want a current research take, not a general Transformers intro. |
| [Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/) | Diyi Yang, Michael Ryan, and John Yang (Stanford University) | A Stanford graduate course (Fall 2026) on engineering agentic systems, from simple LLM pipelines and compound AI systems to autonomous agents. Students build RAG, tool use and agent loops from scratch, then use frameworks such as DSPy, and work through data, evaluation and design tradeoffs; the schedule and materials are on the course site. |
| [LLM Course](https://github.com/mlabonne/llm-course) | Maxime Labonne | A public course by Maxime Labonne with roadmaps and Colab notebooks for getting started with LLMs, released under Apache-2.0. A hands-on curriculum if you want to learn by running notebooks rather than only watching lectures. |
| [Post-training of LLMs](https://www.deeplearning.ai/courses/post-training-of-llms) | Banghua Zhu (University of Washington and NexusFlow), course on DeepLearning.AI | A short DeepLearning.AI course (1 hour 26 minutes) taught by Banghua Zhu, Assistant Professor at the University of Washington and co-founder of NexusFlow, on three post-training methods: supervised fine-tuning, direct preference optimization, and online RL (including PPO and GRPO). Labs walk through turning a base model into an instruct model, changing a chat assistant's identity, and improving math skills with a verifiable reward. |
| [Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training) | Sharon Zhou (AMD), course on DeepLearning.AI | A DeepLearning.AI course (13 hours 19 minutes, 5 modules) taught by Sharon Zhou, VP of AI at AMD, on turning a pretrained LLM into a production-ready model. It covers SFT, RLHF, reward modeling, PPO, GRPO and LoRA, then evaluation, post-training data, and production pipelines. |

### Channels

| Title | Author / org | Note |
|---|---|---|
| [mesanu](https://www.youtube.com/@mesanu1/videos) | mesanu | A YouTube channel that explains hard technical ideas with careful step-by-step visuals. Useful as a supplementary explainer style when a paper or lecture still feels too dense. |
| [hu-po](https://www.youtube.com/@hu-po/streams) | hu-po | Livestreams walking through ML papers, coding and research, with a public Discord and GitHub. A channel to follow if you like long-form, paper-by-paper sessions. |

## 📚 Resources

- [Glossary](resources/glossary.md): key terms, explained simply
- [Foundational papers](resources/reading-list.md): classic papers collected by topic
- The longer list of talks, tools and courses is in the [Reading list](#reading-list) section above

## 👤 About

Curated by **Ali Hashemi**, AI/ML researcher. See [alihashemi-ai.github.io](https://alihashemi-ai.github.io).
Spotted an error or have a suggestion? [Open an issue](../../issues).

## 📝 License & attribution

Content is licensed under [CC BY 4.0](LICENSE): you may share and adapt it with credit.
Each article credits its original source; summaries and opinions are my own and do not
represent the views of the original speakers.
