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

Selected talks, papers, courses, books, documentation and tools, grouped by topic. Within each subsection, free resources come first and paid ones are marked (paid). Titles and authors follow the source pages; some titles are shortened for readability. All credit belongs to the original authors.

- [Courses and Lectures](#courses-and-lectures)
  - [LLM foundations](#llm-foundations)
  - [Post-training and RL](#post-training-and-rl)
  - [Efficiency, inference and systems](#efficiency-inference-and-systems)
  - [Agent courses](#agent-courses)
- [Foundations and Pretraining](#foundations-and-pretraining)
  - [Training recipes and pipelines](#training-recipes-and-pipelines)
  - [Architecture and scaling laws](#architecture-and-scaling-laws)
- [Data and Synthetic Data](#data-and-synthetic-data)
- [Evaluation and Benchmarking](#evaluation-and-benchmarking)
  - [LLM-as-judge and evaluation methodology](#llm-as-judge-and-evaluation-methodology)
  - [Guides and courses](#guides-and-courses)
  - [Agent evaluation](#agent-evaluation)
  - [Benchmarks and leaderboards](#benchmarks-and-leaderboards)
- [Distributed Training and Systems](#distributed-training-and-systems)
  - [Distributed training](#distributed-training)
  - [Mixture of Experts](#mixture-of-experts)
  - [GPUs and hardware](#gpus-and-hardware)
- [Post-training (SFT, RLHF, RL)](#post-training-sft-rlhf-rl)
  - [Overviews and talks](#overviews-and-talks)
  - [RLHF and preference learning](#rlhf-and-preference-learning)
  - [Reasoning, RL and fine-tuning](#reasoning-rl-and-fine-tuning)
- [Inference and Serving](#inference-and-serving)
  - [Fundamentals](#fundamentals)
  - [vLLM and serving systems](#vllm-and-serving-systems)
- [Compression, Quantization and Distillation](#compression-quantization-and-distillation)
  - [Pruning and compression](#pruning-and-compression)
  - [Quantization](#quantization)
  - [Distillation](#distillation)
- [Agents](#agents)
  - [Concepts and design](#concepts-and-design)
  - [Tool use and frameworks](#tool-use-and-frameworks)
  - [Harnesses](#harnesses)
  - [Training agents](#training-agents)
- [Books](#books)
  - [Free books and online texts](#free-books-and-online-texts)
  - [Published books (paid)](#published-books-paid)
- [Tools and Libraries](#tools-and-libraries)
  - [Evaluation tools](#evaluation-tools)
  - [Training and post-training](#training-and-post-training)
  - [Data and templates](#data-and-templates)
- [Channels and Newsletters](#channels-and-newsletters)

### Courses and Lectures

#### LLM foundations

- [Stanford CS336: Language Modeling from Scratch](https://cs336.stanford.edu/): Tatsunori Hashimoto and Percy Liang (Stanford). Course page, schedule and materials for the Spring 2026 offering.
- [Stanford CS336, Lecture 1: Overview and Tokenization](https://www.youtube.com/watch?v=JuoVZkPBiKk): Percy Liang and Tatsunori Hashimoto (Stanford). Opening lecture with the course plan and a first look at tokenization.
- [Stanford CME295 Transformers & LLMs, Lecture 1: Transformers](https://www.youtube.com/watch?v=114i2Kz-LZA): Afshine Amidi and Shervine Amidi (Stanford Online). The Autumn 2026 opening lecture on the Transformer.
- [Stanford CS229: Building Large Language Models](https://www.youtube.com/watch?v=9vM4p9NN0Ts): Stanford Online. Lecture on building ChatGPT-style models, covering pretraining, SFT and RLHF.
- [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY): Andrej Karpathy. Codes a decoder-only Transformer step by step.
- [LLM Course](https://github.com/mlabonne/llm-course): Maxime Labonne. Roadmaps and Colab notebooks for LLM fundamentals, fine-tuning and applications (Apache-2.0).
- [Pretraining LLMs](https://www.deeplearning.ai/courses/pretraining-llms): DeepLearning.AI. Short course on how pretraining works.
- [CS25: Transformers United V6](https://web.stanford.edu/class/cs25/): Steven Feng, Karan Singh, Michael C. Frank and Christopher Manning (Stanford). Stanford's seminar on Transformer research with a guest speaker most weeks. Also: [recordings](https://web.stanford.edu/class/cs25/recordings/), [playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM).
- [CS25 V6: From Representation Learning to World Modeling](https://www.youtube.com/watch?v=GBd7iuJkW08): Hazel Nam (Brown University) and Lucas Maes (Mila). Seminar on world models moving from reconstruction to prediction in latent space, with two JEPA-based approaches.

#### Post-training and RL

- [The Post-Training Course (with Nathan Lambert's RLHF Book)](https://www.youtube.com/playlist?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y): Nathan Lambert. Free 20-video course on RLHF and post-training: reward models, PPO, DPO, RLVR, preference data and evals. Also: [course page](https://rlhfbook.com/course).
- [Reinforcement Learning From Human Feedback](https://www.deeplearning.ai/courses/reinforcement-learning-from-human-feedback): Nikita Namjoshi (DeepLearning.AI). Short course on tuning an LLM with RLHF using a reward model.
- [LLMs from Scratch: Practical Engineering from Base Model to PPO RLHF](https://www.youtube.com/watch?v=p3sij8QzONQ): freeCodeCamp.org. Long video that builds a language model and takes it through PPO-based RLHF.
- [Post-training of LLMs](https://www.deeplearning.ai/courses/post-training-of-llms): Banghua Zhu (Nexusflow) on DeepLearning.AI. Short course on SFT, DPO and online RL (PPO and GRPO), with labs.
- [Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training): Sharon Zhou (AMD) on DeepLearning.AI. Five modules on SFT, RLHF, reward modeling, PPO, GRPO and LoRA, then evaluation, data and production pipelines.
- [Reinforcement Fine-Tuning LLMs With GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo): DeepLearning.AI. Hands-on course on GRPO.
- [Stanford CS329H: Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/): Sanmi Koyejo (Stanford). Graduate course on learning from human preferences, including RLHF. Also: [Autumn 2024 lecture playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNm525zyAObP4al43WAifZz).
- [Reinforcement Learning for LLMs](https://www.youtube.com/playlist?list=PLs8w1Cdi-zvbUan-KlgwKN2CycndyKXXS): Luis Serrano (Luis Serrano Academy). Free playlist on RLHF, PPO, DPO, GRPO and KL divergence.
- [Build A Reasoning Model (From Scratch)](https://www.youtube.com/playlist?list=PLfrHAQCRxtUs): Sebastian Raschka. Eight-video coding course on evaluation, verifiers, inference-time scaling, GRPO and distillation.

#### Efficiency, inference and systems

- [EfficientML.ai Lecture 1: Introduction (MIT 6.5940, Fall 2026)](https://www.youtube.com/watch?v=tY75czj43_4): MIT HAN Lab. Opening lecture of the efficient ML course (quantization, pruning, distillation and systems).
- [MS&E 319: Efficient Generative Language Models](https://web.stanford.edu/class/msande319/): Amin Karbasi, Anay Mehrotra, Amin Saberi and Grigoris Velegkas (Stanford). Autumn 2026 course on efficient pretraining, architectures, quantization, speculative decoding and post-training.
- [AI Training and Inference](https://www.youtube.com/playlist?list=PLXrQ2OzD3YKA): Jia-Bin Huang. Short playlist on ZeRO and FSDP, parallelism, LoRA, speculative decoding, on-policy distillation, GRPO and serving.
- [Fast & Efficient LLM Inference with vLLM](https://www.deeplearning.ai/courses/fast-and-efficient-llm-inference-with-vllm): Cedric Clyburn (Red Hat) on DeepLearning.AI. Short course on quantization, vLLM serving and benchmarking.
- [CS2680: Modern AI Systems, Agents and System Optimizations](https://cs2680.seas.harvard.edu): Juncheng Yang (Harvard). Follows one agent from the agent loop down to serving: batching, KV cache, routing, quantization and speculative decoding.

#### Agent courses

- [Stanford CS329A: Self-Improving AI Agents](https://cs329a.stanford.edu/): Aakanksha Chowdhery and Azalia Mirhoseini (Stanford). Course page and reading list on test-time compute, verifiers, tool use and agent evals.
- [Stanford CS329A, Part 1: Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI): Aakanksha Chowdhery and Azalia Mirhoseini (Stanford). Overview lecture for the course.
- [Stanford CS329A: Self-Improving AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLangBM27OtEA): Aakanksha Chowdhery and Azalia Mirhoseini (Stanford Online). The nine official lectures, from test-time compute and verification to deep-research agents and agent evals.
- [Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/): Diyi Yang, Michael Ryan and John Yang (Stanford). Fall 2026 course on RAG, tool use, agent loops, data, evaluation and frameworks such as DSPy.
- [Stanford CS329Z: Engineering AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLPRcF5HR02_U): Diyi Yang, Michael Ryan and John Yang (Stanford Online). The official Autumn 2026 lecture series.
- [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction): Hugging Face. Free course on building and evaluating agents.

### Foundations and Pretraining

#### Training recipes and pipelines

- [The Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook): Hugging Face (HuggingFaceTB). Public playbook for training small LLMs end to end.
- [Everything I Learned Training Frontier Small Models](https://www.youtube.com/watch?v=fLUtUkqYHnQ): Maxime Labonne (Liquid AI), talk at AI Engineer. Practical talk on data and post-training choices for small models.
- [Give Me 35 Minutes, I'll Make LLM Pre-training Click Forever](https://www.youtube.com/watch?v=qLEBXkHb_w4): Zachary Huang. Short, focused pretraining overview.
- [Mastering LLM Techniques: Training](https://developer.nvidia.com/blog/mastering-llm-techniques-training/): Anjali Shah, Tiffany Yeung and Annamalai Chockalingam (NVIDIA). Building blocks of transformer training: tokenization, self-attention and faster attention variants such as FlashAttention and grouped-query attention.
- [Techniques for Efficient and Reproducible Foundation Model Pre-Training](https://www.youtube.com/watch?v=vHCVNr0uX_k): Dan Su (NVIDIA), talk on NVIDIA Developer. The Nemotron pretraining workflow: data curation, mixture and ordering, and architecture iteration.
- [Understanding the end-to-end LLM training and inference pipeline](https://www.youtube.com/watch?v=V2L6hufE2X4): Mark Moyou, talk at PyData. Reviews the pipeline from pretraining, SFT and RLHF to deployment, cost and GPU choice.

#### Architecture and scaling laws

- [Give Me 2 Hours, I'll Make LLM Architectures Click Forever](https://www.youtube.com/watch?v=CRHeytFA65g): Zachary Huang. In-depth tour of LLM architecture.
- [Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556): Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch et al. (DeepMind). Classic scaling-laws paper on compute-optimal pretraining.
- [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325): Chanakya Ekbote, Artidoro Pagnoni, Devendra Singh Sachan, Shruti Bhosale et al.. Study of looping Transformer layers: when it helps, loop-specific adapters and parallel decoding.
- [NVIDIA NeMo Accelerates LLM Innovation with Hybrid State Space Model Support](https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/): Ashraf Eassa (NVIDIA). How NeMo and Megatron-Core support pretraining and fine-tuning hybrid state space models.

### Data and Synthetic Data

- [The Synthetic Data Playbook: Generating Trillions of the Finest Tokens](https://huggingface.co/spaces/HuggingFaceFW/finephrase): Joël Niklaus, Guilherme Penedo, Hynek Kydlíček, Elie Bakouch et al. (Hugging Face). Playbook for turning web text into synthetic pretraining data, with the FinePhrase mix.
- [What Makes Good Synthetic Pretraining Data](https://www.youtube.com/watch?v=Nk2HpRb1Vl4): Joël Niklaus, interviewed on Deep Learning with Yacine. Interview on what makes synthetic pretraining data useful. Also: [How to Generate Synthetic Pretraining Data?](https://www.youtube.com/watch?v=bKdc0vpezw8).
- [Building Synthetic Data Pipelines for Open Research and Scalable AI Development](https://www.youtube.com/watch?v=s_o0myJzh30): Maarten Van Segbroeck (NVIDIA), talk on NVIDIA Developer. Argues for manufacturing synthetic data on purpose and introduces NeMo Data Designer.
- [How to Curate Text Data for LLM Pretraining with NVIDIA NeMo Curator](https://www.youtube.com/watch?v=3N-z1FgWbxw): NVIDIA Developer. Tutorial on cleaning, filtering, de-duplicating and redacting pretraining text.
- [How to Create an LLM Dataset: FineWeb Overview](https://www.youtube.com/watch?v=vB9pHTZKoGQ): Hugging Face. Overview of FineWeb and how to build a pretraining dataset.
- [Optimizing Pretraining Data Mixes with LLM-Estimated Utility](https://huggingface.co/blog/WillHeld/utilimax-and-medu): Will Held. Balances utility, diversity and scale in pretraining mixtures using LLM estimates of source utility.
- [Data Mixing for Large Language Models Pretraining: A Survey and Outlook](https://arxiv.org/abs/2604.16380): Zhuo Chen, Yuxuan Miao, Supryadi and Deyi Xiong. Survey of static and dynamic domain-sampling strategies for pretraining.

### Evaluation and Benchmarking

#### LLM-as-judge and evaluation methodology

- [Stanford CME295 Transformers & LLMs, Lecture 8: LLM Evaluation](https://www.youtube.com/watch?v=8fNP4N46RRo): Afshine Amidi and Shervine Amidi (Stanford Online). Evaluating LLM output, from human ratings and BLEU or ROUGE to LLM-as-a-judge, factuality, agent evaluation and benchmarks. Also: [syllabus](https://cme295.stanford.edu/syllabus/2025/), [slides](https://cme295.stanford.edu/slides/fall25-cme295-lecture8.pdf).
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685): Lianmin Zheng, Wei-Lin Chiang, Ying Sheng et al.. Shows strong LLM judges can agree closely with humans, and measures position, verbosity and self-enhancement bias.
- [LLM Evaluation Needs a Real Science](https://www.youtube.com/watch?v=Fk7ro8YtUNA): Alex Shaw and Sanmi Koyejo, Snorkel AI. Talk on making LLM evaluation more rigorous than leaderboards.
- [How to Benchmark Frontier LLM?](https://www.youtube.com/watch?v=CGjuKIppZSs): Florian Brand (Prime Intellect), on Deep Learning with Yacine. Practitioner discussion of how to benchmark frontier models.
- [Why benchmarking is hard](https://epoch.ai/gradient-updates/why-benchmarking-is-hard): Florian Brand and Jean-Stanislas Denain (Epoch AI). Why two scores on the same benchmark are hard to compare: benchmark setup versus model access.
- [Give Me 45 Minutes, I'll Make LLM Evaluation Click Forever](https://www.youtube.com/watch?v=5NCmJA8VoAE): Zachary Huang. How LLM benchmarks evolved, ending with Goodhart's law and how to read a model launch table.
- [Evaluation, Build Your Own LLM Workshop #20](https://www.youtube.com/watch?v=S6uLzsqOOUc): Justin Angel. Workshop on leaderboards, benchmarks and perplexity, using a small model trained from scratch.
- [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations): Ruth Appel, Evan Frondorf, Jeremy Hadfield et al. (Anthropic). How Anthropic designs, runs and reports safety evaluations.
- [Scaling FineWeb to 1000+ languages, Step 1: finding signal in 100s of evaluation tasks](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks): Hynek Kydlíček, Guilherme Penedo, Clémentine Fourier, Nathan Habib and Thomas Wolf (Hugging Face). Screens hundreds of multilingual tasks to find evals that give reliable signal in small ablations.
- [Detecting Data Contamination in LLMs via In-Context Learning (CoDeC)](https://arxiv.org/abs/2510.27055): Michał Zawalski, Meriem Boubdir, Klaudia Bałazy, Besmira Nushi and Pablo Ribalta (NVIDIA). Flags training-data contamination by measuring how in-context examples change model confidence.

#### Guides and courses

- [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/): Hamel Husain. Practical FAQ on designing and running AI evals.
- [Evaluation Guidebook](https://huggingface.co/spaces/OpenEvals/evaluation-guidebook): OpenEvals (Hugging Face). Structured guidebook for LLM evaluation practice.
- [AI Evals For Engineers & PMs (paid)](https://maven.com/parlance-labs/evals): Hamel Husain and Shreya Shankar, on Maven. Widely cited cohort course on evals.

#### Agent evaluation

- [From Vibes to Production: Evaluating and Shipping AI Agents That Work 101](https://www.youtube.com/watch?v=qZj7sqmidqA): Laurie Voss (Arize AI), talk at AI Engineer. Why a faithfulness evaluator that sees the agent's sources beats a plain correctness judge.
- [How to Evaluate AI Agents: Benchmark Design (Stanford CS329Z Lecture 12)](https://www.youtube.com/watch?v=_iVIugwpiUI): John Yang (Stanford Online). Why agents are hard to evaluate and what makes a benchmark trustworthy.
- [LLM-as-a-Judge: How to Grade AI Agents (Stanford CS329Z Lecture 13)](https://www.youtube.com/watch?v=J61-q-mk9y0): John Yang (Stanford Online). Grader types, judge prompts, judge biases and pass@k versus pass^k.
- [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents): Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares and Jiri De Jonghe (Anthropic). Structure of an agent eval, grader types, capability versus regression tests and non-determinism.
- [Terminal-Bench: Evaluating AI Agents (Stanford CS329Z Guest Lecture)](https://www.youtube.com/watch?v=7GW-9ug2nvw): Alex Shaw and Ryan Marten (Laude Institute), Stanford Online. How Terminal-Bench is built, from writing tasks and verifiers to preventing reward hacking.
- [Benchtalks #1: Alex Shaw (Terminal-Bench, Harbor): Building the benchmark factory](https://www.youtube.com/watch?v=UCn5gG0haCI): Alex Shaw, Snorkel AI. How Terminal-Bench and Harbor were built.
- [The Art & Science of Benchmarking Agents](https://www.youtube.com/watch?v=iNkFlCiij0U): Vincent Chen (Snorkel AI), talk at AI Engineer. How to design agent benchmarks.

#### Benchmarks and leaderboards

- [Humanity's First Exam: Measuring the Reliability Floor of LLMs](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf): Oran Kelly, Anastasios Kementsietsidis, Chrysovalantis Anastasiou, Alex Yakubovich et al. (Google DeepMind). Benchmark of simple prompts that measures consistent success on easy variants, not only pass@1. Also: [leaderboard](https://www.kaggle.com/benchmarks/deepmind/hfe/tasks).
- [Learnings from Auditing Public Evaluations](https://www.primeintellect.ai/blog/auditing-public-evaluations): Prime Intellect. Broken graders, reward hacking and saturated public evals, with open fixes.
- [Intelligence Benchmarking (methodology)](https://artificialanalysis.ai/methodology/intelligence-benchmarking): Artificial Analysis. Public methodology behind a widely cited independent model leaderboard.

### Distributed Training and Systems

#### Distributed training

- [The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook): Nouamane Tazi, Ferdinand Mom, Haojun Zhao, Phuc Nguyen et al. (Hugging Face). Guide built on 4,000+ scaling experiments covering data, tensor, pipeline, context and expert parallelism, ZeRO and kernels. Also: [walkthrough](https://www.youtube.com/watch?v=og8Y6z2xC0I), [talk](https://www.youtube.com/watch?v=_Ig6_gAgFaQ), [GPU MODE lecture](https://www.youtube.com/watch?v=1E8GDR8QXKw).
- [Distributed LLM Training Explained: Data, Tensor and Pipeline Parallelism](https://www.youtube.com/watch?v=dHAEc9dmsF4): Codemia. Walks through training a 70B model on 512 GPUs, including ZeRO, FSDP and what goes wrong on long runs.
- [Give Me 1 Hour, I'll Make LLM Training Engines Click Forever](https://www.youtube.com/watch?v=lrEL8y8oy7c): Zachary Huang. How large-scale training stacks are put together.
- [Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://www.youtube.com/watch?v=gHaNUcS1_O4): Jared Casper, talk at @Scale. Author talk on the Megatron-LM cluster-training paper.
- [Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473): Deepak Narayanan, Mohammad Shoeybi, Jared Casper et al.. The standard paper on data, tensor and pipeline parallelism for LLM pretraining.
- [Efficiently Scale LLM Training Across a Large GPU Cluster with Alpa and Ray](https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/): Jiao Dong, Hao Zheng, Lianmin Zheng, Phi Nguyen et al. (NVIDIA). How Alpa searches for a parallelism plan and Ray runs it across a cluster.
- [How Do You Train One Model on 16,000 GPUs?](https://wrightfunctions.com/articles/training-on-16000-gpus/): Konrad Wright. Practitioner account of large-scale training failures and coordination.
- [Training Foundation Models on a Full-Stack AMD Platform: Compute, Networking, and System Design](https://arxiv.org/abs/2511.17127): Quentin Anthony, Beren Millidge et al. (Zyphra, IBM, AMD). Public case study of large MoE pretraining on AMD MI300X, covering collectives, sizing and operations.

#### Mixture of Experts

- [Mixture of Experts Explained](https://huggingface.co/blog/moe): Omar Sanseviero, Lewis Tunstall, Philipp Schmid, Sourab Mangrulkar et al. (Hugging Face). Sparse expert routing, load balancing and Switch Transformers. Read before the handbook below.
- [The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost): Nouamane Tazi, Leandro von Werra and Thomas Wolf (Hugging Face). Practical guide to training MoE models with Megatron-LM: routing, expert parallelism and communication. Also: [section 3.2, who selects](https://huggingface.co/spaces/huggingface/moe-blogpost#s-3-2-who-selects).

#### GPUs and hardware

- [How To Scale Your Model](https://jax-ml.github.io/scaling-book/): Jacob Austin, Sholto Douglas, Roy Frostig, Anselm Levskaya et al. (Google DeepMind). Systems book on LLM training and inference: accelerators, roofline analysis, communication and parallelism.
- [How to Think About GPUs](https://jax-ml.github.io/scaling-book/gpus/): Jacob Austin, Swapnil Patil, Adam Paszke et al. (Google DeepMind). The GPU chapter of How To Scale Your Model: architecture, networking and collectives.
- [NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit): NVIDIA Technical Blog. Native 4-bit training with NVFP4.

### Post-training (SFT, RLHF, RL)

#### Overviews and talks

- [Give Me 42 Minutes, I'll Make LLM Post-Training Click Forever](https://www.youtube.com/watch?v=5l3l9aEwHlo): Zachary Huang. SFT and chat templates, RLHF with PPO and DPO, RLVR and GRPO, distillation and tool use.
- [Introduction to LLM Post Training](https://www.youtube.com/watch?v=1pmyTnGOevU): Maxime Labonne. Compact post-training survey.
- [Today's Most Impactful Post-Training Research Directions](https://www.youtube.com/watch?v=Ud4sQz-5TOk): Nathan Lambert, talk at Cornell University. Open problems in post-training, from character training to agentic RL and open RL environments.
- [Stanford CS336, Lecture 15: Mid/Post-Training](https://www.youtube.com/watch?v=2oH6PWPrYFo): Tatsunori Hashimoto (Stanford). Mid-training, SFT and RLHF.
- [Post-Training Is Where Models Are Made Now](https://www.the-information-bottleneck.com/p/post-training-is-where-models-are-a6d484e3): Ravid Shwartz Ziv, with Maxime Labonne. Discussion of SFT, RL and distillation and why post-training shapes most useful behavior.
- [LLM Post-Training: A Deep Dive into Reasoning Large Language Models](https://arxiv.org/abs/2502.21321): Komal Kumar, Tajamul Ashraf, Omkar Thawakar, Rao Muhammad Anwer et al.. Survey of post-training methods for reasoning models.
- [Reinforcement Learning, Kernels, Reasoning, Quantization & Agents (Full Workshop)](https://www.youtube.com/watch?v=OkEGJ5G3foU): Daniel Han, workshop at AI Engineer. RL for LLMs including reward design, plus kernels and very low-bit quantization of models such as DeepSeek-R1.

#### RLHF and preference learning

- [Reinforcement Learning with Human Feedback (RLHF), Clearly Explained!!!](https://www.youtube.com/watch?v=qPN_XZcJf_s): Josh Starmer (StatQuest). First-principles explainer of RLHF.
- [Reinforcement Learning: Mathematics and algorithms from MDPs to RLHF, InstructGPT, and DeepSeek-R1, with Python](https://zenodo.org/records/23996511): Dipesh Gautam. Free open textbook from MDPs to RLHF and reasoning-model RL. Also: [code](https://github.com/dipeshgautam2012/rl-book-project).

#### Reasoning, RL and fine-tuning

- [DeepSeek's GRPO (Group Relative Policy Optimization)](https://www.youtube.com/watch?v=xT4jxQUl0X8): Julia Turc. Clear explainer of GRPO.
- [Stanford CS25 V5: Large Language Model Reasoning](https://www.youtube.com/watch?v=ebnX5Ur1hBk): Denny Zhou (Google DeepMind), on Stanford Online. Reasoning, decoding-time compute, and when RL with verifiers helps more than prompting or SFT.
- [LoRA Without Regret](https://thinkingmachines.ai/blog/lora/): John Schulman and Thinking Machines Lab. Shows carefully configured LoRA can match full fine-tuning on post-training workloads. Also: [TRL reproduction guide](https://huggingface.co/docs/trl/main/en/lora_without_regret).

### Inference and Serving

#### Fundamentals

- [Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/): Shashank Verma and Neal Vaidya (NVIDIA). Prefill and decoding, KV cache, attention optimizations, batching, quantization and speculative decoding.
- [The Engineering Behind LLM Inference: Inside the GPU](https://www.youtube.com/watch?v=cbEhkd4ZeKs): PY. Why the GPU often waits on memory during token generation.
- [The Engineering Behind LLM Inference: Speculative Decoding and Long Context](https://www.youtube.com/watch?v=jLDyJqAOrmQ): PY. Follow-up on speculative decoding and long context.
- [Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4): Caleb Writes Code. Short tour of llama.cpp, vLLM, SGLang, TensorRT-LLM and TGI.
- [Give Me 1 Hour, I'll Make LLM Inference Engines Click Forever](https://www.youtube.com/watch?v=I2QhfZ0aVmk): Zachary Huang. How an inference engine runs, from the KV cache and continuous batching to PagedAttention, speculative decoding and parallelism.
- [LLM Inference Handbook](https://handbook.modular.com/): Modular. Public handbook on the main ideas in LLM inference and serving.
- [An Open Field Guide to Inference Engineering](https://docs.modelplane.ai/guides/inference-guide/): Modelplane. Practical guide to designing and operating LLM inference systems.

#### vLLM and serving systems

- [Inside vLLM: Anatomy of a High-Throughput LLM Inference System](https://www.aleksagordic.com/blog/vllm): Aleksa Gordić. Detailed walkthrough of vLLM from scheduling and PagedAttention to the serving path.
- [Continuous batching from first principles](https://huggingface.co/blog/continuous_batching): Rémi Ouazan Reboul and Luc Georges (Hugging Face). Derives continuous batching from attention and the KV cache.
- [vLLM Deep Dive: PagedAttention, Scheduling and Tuning](https://blog.shubhamtatvamasi.com/vllm-deep-dive-how-pagedattention-continuous-batching-and-the-v1-engine-serve-llms-in-production): Shubham Tatvamasi. Production-oriented look at PagedAttention, continuous batching and the V1 engine.
- [How NVIDIA Dynamo Speeds Up LLM Inference with Disaggregated Serving](https://www.youtube.com/watch?v=7_h-024X7l8): Nathan Sudhakar. Disaggregated prefill and decode with NVIDIA Dynamo.
- [How to Reduce KV Cache Bottlenecks with NVIDIA Dynamo](https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo): NVIDIA Technical Blog. KV-cache bottlenecks and how Dynamo addresses them.
- [Disaggregated Inference at Scale with PyTorch & vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/): Hongyi Jia, Jinghui Zhang, Lu Fang, Stephen Chen et al. (PyTorch). Disaggregated prefill and decode serving with PyTorch and vLLM.
- [Interactive Tutorials on AI: Flow Matching, Diffusion, and Speculative Decoding](https://www.fast.ai/posts/2026-11-30-tutorials/): Tommy C, Erik Gaasedelen and Rachel Thomas (fast.ai). Interactive tutorials; the speculative decoding material is the relevant part here.

### Compression, Quantization and Distillation

#### Pruning and compression

- [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679): Saurav Muralidharan, Sharath Turuvekere Sreenivas, Raviraj Joshi et al.. Pruning followed by distillation, deriving 8B and 4B Minitron models from Nemotron-4 15B with far fewer tokens.
- [LLM Model Pruning and Knowledge Distillation with NVIDIA NeMo Framework](https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/): Gomathy Venkata Krishnan, Vinh Nguyen, Shashank Verma, Asha Anoosheh et al. (NVIDIA). Worked tutorial that prunes a Llama 3.1 8B teacher to 4B and distills it.
- [Choose Your Model Size: Any Compression of Large Language Models Without Re-Computation](https://arxiv.org/abs/2502.01717): Martin Genzel, Patrick Putzky, Pengfei Zhao et al. (TMLR). ACIP: prune once, then cut a model to any size without re-running compression.
- [Float8@2bits: Entropy Coding Enables Data-Free Model Compression](https://arxiv.org/abs/2601.22787): Patrick Putzky, Martin Genzel, Mattes Mollenhauer, Sebastian Schulze et al.. Data-free compression using Float8 and entropy coding.

#### Quantization

- [How LLMs survive in low precision: Quantization Fundamentals](https://www.youtube.com/watch?v=qoQJq5UwV1c): Julia Turc. Integer and floating-point formats, PTQ versus QAT, scale, zero point and clipping.
- [any4: Learned 4-bit Numeric Representation for LLMs](https://arxiv.org/abs/2507.04610): Mostafa Elhoushi and Jeff Johnson. Learned 4-bit weight format for LLM quantization. Also: [code](https://github.com/facebookresearch/any4).
- [Beyond Outliers: A Study of Optimizers Under Quantization](https://arxiv.org/abs/2509.23500): Georgios Vlassis, Saleh Ashkboos, Alexandra Volkova, Torsten Hoefler and Dan Alistarh. How optimizer choice interacts with quantization.

#### Distillation

- [Everything You Need to Know about Knowledge Distillation](https://huggingface.co/blog/Kseniase/kd): Alyona Vert, edited by Ksenia Se. Teacher-student distillation, main variants, scaling laws and limits.
- [EfficientML.ai Lecture 9: Knowledge Distillation (MIT 6.5940, Fall 2026)](https://www.youtube.com/watch?v=JIPaWplqj_A): MIT HAN Lab. The distillation lecture of the 2026 course.
- [Build A Reasoning Model From Scratch 8: Distillation](https://www.youtube.com/watch?v=msp69FR5NZs): Sebastian Raschka. Distillation episode of the reasoning-model series.
- [Distillation Scaling Laws](https://arxiv.org/abs/2502.08606): Dan Busbridge, Amitis Shidani, Floris Weers et al.. How student quality scales with size, tokens and teacher loss, and when distillation beats training from scratch.
- [Don't Ignore the Tail: Decoupling top-K Probabilities for Efficient Language Model Distillation](https://arxiv.org/abs/2602.20816): Sayantan Dasgupta, Trevor Cohn and Timothy Baldwin. Tail-aware distillation loss that avoids domination by the teacher's top modes.
- [A Study on Hidden Layer Distillation for Large Language Model Pre-Training](https://arxiv.org/abs/2605.11513): Maxime Guigon, Lucas Dixon and Michaël E. Sander. Hidden-state distillation during pretraining, beyond logit matching.
- [Improving Language Model Distillation through Hidden State Matching](https://openreview.net/forum?id=IcVSKhVpKu): Sayantan Dasgupta and Trevor Cohn (ICLR 2025). Earlier hidden-state matching work for distillation.
- [MOPD: how frontier labs merge RL experts into one model and how to do it using TRL](https://huggingface.co/blog/sergiopaniego/mopd-trl): Sergio Paniego. Multi-teacher on-policy distillation, with a TRL walkthrough.

### Agents

#### Concepts and design

- [Stanford CME295 Transformers & LLMs, Lecture 6: AI Agents](https://www.youtube.com/watch?v=nU2a2lm6vDE): Afshine Amidi and Shervine Amidi (Stanford Online). The agents lecture from the Autumn 2026 series.
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents): Erik S. and Barry Zhang (Anthropic). Simple, composable agent patterns and when a workflow is enough.
- [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses): Maarten Grootendorst. Illustrated guide to the tools, memory, context and orchestration around a model.
- [Small Language Models are the Future of Agentic AI](https://arxiv.org/abs/2506.02153): Peter Belcak, Greg Heinrich, Shizhe Diao et al. (NVIDIA). Position paper arguing smaller specialized models often suit agent systems better.
- [Loop Engineering explained in 8min..](https://www.youtube.com/watch?v=4biXYSNkn9Y): Caleb Writes Code. Putting loops around the agent and its environment to handle wider scope.
- [Weight-Space Programming explained in 10min..](https://www.youtube.com/watch?v=77hHgDkbtLI): Caleb Writes Code. An LLM inspecting and editing another model's weights.

#### Tool use and frameworks

- [How AI Agents Use Tools: Function Calling & MCP (Stanford CS329Z Lecture 4)](https://www.youtube.com/watch?v=s0S38lz6O7M): Diyi Yang (Stanford Online). Function calling and the Model Context Protocol.
- [DSPy vs. LangGraph: AI Agent Frameworks Explained (Stanford CS329Z Lecture 5)](https://www.youtube.com/watch?v=q0Q-Hy8TTps): Michael Ryan (Stanford Online). Compares two widely used agent frameworks.
- [Multi-Agent Systems: When More Agents Help or Hurt (Stanford CS329Z Lecture 8)](https://www.youtube.com/watch?v=TlX_ft_PQIM): Michael Ryan (Stanford Online). When multi-agent setups help and when they hurt.
- [Optimizing AI Agents: Prompts vs. Weights, GEPA and GRPO (Stanford CS329Z Lecture 9)](https://www.youtube.com/watch?v=e_m99aR7_3Q): Michael Ryan (Stanford Online). Optimizing agents through prompts or weights.

#### Harnesses

- [Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224): Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu, Bhavana Dalvi Mishra et al. (Google Research). Improves an agent's prompts, tools, memory and skills with model weights fixed. Also: [code](https://github.com/google-research/harness2), [site](https://harness2.github.io).
- [Harness Engineering Full Course: Claude Code From First Principles](https://www.youtube.com/watch?v=dHJxhvKIMlU): Decoding AI. Free two-hour course on building a coding-agent harness.
- [Don't Train the Model, Evolve the Harness (ADK + Gemma 4, Part 3)](https://www.youtube.com/watch?v=ajzjtJR9-uY): Anusha Sabbineni. Improving the agent harness instead of the model weights.

#### Training agents

- [Post-training Agents](https://www.youtube.com/playlist?list=PLo2EIpI_JMQvQZm-kVlz4wY1vWF0LBcf5): Hugging Face. Six-video series on training agents, including a workshop on training agents at the industry frontier. Also: [workshop](https://www.youtube.com/watch?v=CKFUx7COIwQ).
- [Skill2Env: Reinforcing Agents with Collective Skills](https://yifanzhang-pro.github.io/Skill2Env/): Binfeng Xu, Jian Hu, Hao Zhang et al. (NVIDIA). Turns public Agent Skills into executable terminal environments for agentic RL. Also: [code](https://github.com/NVlabs/Skill2Env).

### Books

#### Free books and online texts

- [Inference Engineering](https://www.baseten.co/inference-engineering): Baseten. Public book on LLM inference engineering.
- [Inference Engineering (Manning)](https://www.manning.com/books/inference-engineering): Guglielmo Iozzia, Pere Martra, Vivek Kalyanarangan and Harshwardhan Fartale. Short free ebook on speeding up and serving LLMs. Also: [free ebook post](https://blog.manning.com/free-ebook-inference-engineering).
- [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch): Sebastian Raschka. Free code repository behind the book. Also: [book](https://www.manning.com/books/build-a-large-language-model-from-scratch) (paid).
- [Foundations of Large Language Models](https://arxiv.org/abs/2501.09223): Tong Xiao and Jingbo Zhu. Free book-length introduction to LLM foundations and pretraining.
- [Agentic Design Patterns](https://docs.google.com/document/d/1rsaK53T3Lg5KoGwvf8ukOUvbELRtH-V0LnOIFDxBryE/preview): Antonio Gulli. Freely shared book-length collection of agent design patterns.

#### Published books (paid)

- [Hands-On LLM Serving and Optimization (paid)](https://www.oreilly.com/library/view/hands-on-llm-serving/9798341621480/): Chi Wang and Peiheng Hu (O'Reilly). Batching, KV cache, quantization, distributed serving and cost.
- [LLM Engineer's Handbook (paid)](https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079/): Paul Iusztin and Maxime Labonne (Packt). Building, fine-tuning, aligning and deploying LLM systems. Also: [code](https://github.com/PacktPublishing/LLM-Engineers-Handbook).
- [Designing Large Language Model Applications (paid)](https://www.oreilly.com/library/view/designing-large-language/9781098150495/): Suhas Pai (O'Reilly). Datasets, Transformer variants, fine-tuning, RAG and agents for LLM applications.
- [An Illustrated Guide to AI Agents (paid)](https://ai-agents-book.com/): Maarten Grootendorst and Jay Alammar (O'Reilly). Illustrated guide to agent architecture, reasoning, memory, tools and evaluation. Also: [O'Reilly page](https://www.oreilly.com/library/view/an-illustrated-guide/9798341662681/).
- [Hands-On Large Language Models (paid)](https://www.llm-book.com/): Jay Alammar and Maarten Grootendorst (O'Reilly). Illustrated book covering representations, RAG, multimodal models and fine-tuning. Also: [O'Reilly page](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/).
- [Generative AI Design Patterns (paid)](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/): Valliappa Lakshmanan and Hannes Hapke (O'Reilly). Patterns for designing generative AI and LLM applications.

### Tools and Libraries

#### Evaluation tools

- [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness): EleutherAI. Standard open harness for few-shot and generation evals.
- [Harbor](https://github.com/laude-institute/harbor): Laude Institute. Framework behind Terminal-Bench and related agent evaluations.
- [Terminal-Bench](https://github.com/laude-institute/terminal-bench): Laude Institute. Benchmark for agents working in a terminal.
- [NVIDIA NeMo Skills](https://github.com/NVIDIA-NeMo/Skills): NVIDIA. Toolkit for LLM skill training and evaluation, including tool-calling evals. Also: [evaluation docs](https://nvidia-nemo.github.io/Skills/evaluation).
- [NeMo Evaluator](https://github.com/NVIDIA-NeMo/Evaluator): NVIDIA. Open library for scalable, reproducible model and benchmark evaluation.
- [AutoFA: Towards Targeted AI Improvement](https://github.com/NVIDIA/AutoFA): NVIDIA. Automated failure analysis of eval runs. Also: [blog](https://huggingface.co/blog/nvidia/autofa).

#### Training and post-training

- [Megatron-LM](https://github.com/NVIDIA/Megatron-LM): NVIDIA. Framework for training transformer models at scale, including distributed MoE training. Also: [MoE token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/d6316eb45bf1bfbb6f1f848c0b56e55166564d80/megatron/core/transformer/moe/token_dispatcher.py#L652-L657).
- [TransformerEngine](https://github.com/NVIDIA/TransformerEngine): NVIDIA. Library for faster Transformer layers with FP8, MXFP8 and NVFP4 on NVIDIA GPUs, for PyTorch and JAX.
- [DeepEP](https://github.com/deepseek-ai/DeepEP): DeepSeek. Expert-parallel communication library for large MoE training.
- [verl](https://github.com/verl-project/verl): verl-project. Open RL post-training framework (HybridFlow) for LLMs.
- [Model-Optimizer examples/gpt-oss](https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss): NVIDIA. Quantization-aware training recipes for gpt-oss in MXFP4, plus conversion for TensorRT-LLM, vLLM and SGLang.
- [Accelerate documentation](https://huggingface.co/docs/accelerate/en/index): Hugging Face. Official docs for PyTorch training across devices with mixed precision, FSDP and DeepSpeed.
- [PyTorch Distributed Overview](https://docs.pytorch.org/tutorials/beginner/dist_overview.html): PyTorch. Map of PyTorch's distributed APIs (DDP, FSDP, tensor parallel, RPC).

#### Data and templates

- [Datasets documentation](https://huggingface.co/docs/datasets/en/index): Hugging Face. Official docs for loading, processing and streaming datasets.
- [Chat templates](https://huggingface.co/docs/transformers/en/chat_templating): Hugging Face. How Transformers turns chat messages into model-specific token sequences.

### Channels and Newsletters

- [Department of Evals](https://departmentofevals.substack.com/about): The Evals team at Braintrust. Substack on whether an AI system is good for its users, covering eval methodology and experiments that flopped.
- [mesanu](https://www.youtube.com/@mesanu1/videos): mesanu. YouTube channel with careful step-by-step visual explanations.
- [hu-po](https://www.youtube.com/@hu-po/streams): hu-po. Livestreams on ML papers, coding and research, with a public Discord and GitHub.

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
