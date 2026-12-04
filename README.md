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

**205 resources · 12 topics · 70 videos · 8 playlists**

[Interactive explorer in docs/index.html](https://github.com/AliHashemi-ai/awesome-llm-engineering/blob/main/docs/index.html) provides search, topic filters and card or list views. Prepared for local preview; GitHub Pages publication is pending.

Selected talks, papers, courses, books, documentation and tools, grouped by topic. Within each subsection, free resources come first and paid ones are marked (paid). Titles and authors follow the source pages; some titles are shortened for readability. All credit belongs to the original authors.

<table>
<tr>
<td width="33%"><a href="#courses-and-lectures"><strong>Courses and Lectures</strong></a><br><sub>32 resources</sub></td>
<td width="33%"><a href="#foundations-and-pretraining"><strong>Foundations and Pretraining</strong></a><br><sub>11 resources</sub></td>
<td width="33%"><a href="#data-and-synthetic-data"><strong>Data and Synthetic Data</strong></a><br><sub>7 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#evaluation-and-benchmarking"><strong>Evaluation and Benchmarking</strong></a><br><sub>31 resources</sub></td>
<td width="33%"><a href="#distributed-training-and-systems"><strong>Distributed Training and Systems</strong></a><br><sub>17 resources</sub></td>
<td width="33%"><a href="#post-training-sft-rlhf-rl"><strong>Post-training (SFT, RLHF, RL)</strong></a><br><sub>13 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#inference-and-serving"><strong>Inference and Serving</strong></a><br><sub>20 resources</sub></td>
<td width="33%"><a href="#compression-quantization-and-distillation"><strong>Compression, Quantization and Distillation</strong></a><br><sub>21 resources</sub></td>
<td width="33%"><a href="#agents"><strong>Agents</strong></a><br><sub>18 resources</sub></td>
</tr>
<tr>
<td width="33%"><a href="#books"><strong>Books</strong></a><br><sub>11 resources</sub></td>
<td width="33%"><a href="#tools-and-libraries"><strong>Tools and Libraries</strong></a><br><sub>21 resources</sub></td>
<td width="33%"><a href="#channels-and-newsletters"><strong>Channels and Newsletters</strong></a><br><sub>3 resources</sub></td>
</tr>
</table>

### Courses and Lectures

#### LLM foundations

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://cs336.stanford.edu/"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS336: Language Modeling from Scratch](https://cs336.stanford.edu/)**: Tatsunori Hashimoto and Percy Liang (Stanford). Course page, schedule and materials for the Spring 2026 offering.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS336: Language Modeling from Scratch (Spring 2026 lecture playlist)](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)**: Percy Liang and Tatsunori Hashimoto (Stanford). Official lecture series for the Spring 2026 offering.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=JuoVZkPBiKk"><img src="https://i.ytimg.com/vi/JuoVZkPBiKk/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=JuoVZkPBiKk"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CS336, Lecture 1: Overview and Tokenization](https://www.youtube.com/watch?v=JuoVZkPBiKk)**: Percy Liang and Tatsunori Hashimoto (Stanford). Opening lecture with the course plan and a first look at tokenization.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=114i2Kz-LZA"><img src="https://i.ytimg.com/vi/114i2Kz-LZA/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=114i2Kz-LZA"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CME295 Transformers & LLMs, Lecture 1: Transformers](https://www.youtube.com/watch?v=114i2Kz-LZA)**: Afshine Amidi and Shervine Amidi (Stanford Online). The Autumn 2026 opening lecture on the Transformer.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=9vM4p9NN0Ts"><img src="https://i.ytimg.com/vi/9vM4p9NN0Ts/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=9vM4p9NN0Ts"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CS229: Building Large Language Models](https://www.youtube.com/watch?v=9vM4p9NN0Ts)**: Stanford Online. Lecture on building ChatGPT-style models, covering pretraining, SFT and RLHF.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=kCc8FmEb1nY"><img src="https://i.ytimg.com/vi/kCc8FmEb1nY/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=kCc8FmEb1nY"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY)**: Andrej Karpathy. Codes a decoder-only Transformer step by step.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/mlabonne/llm-course"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[LLM Course](https://github.com/mlabonne/llm-course)**: Maxime Labonne. Roadmaps and Colab notebooks for LLM fundamentals, fine-tuning and applications (Apache-2.0).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/pretraining-llms"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Pretraining LLMs](https://www.deeplearning.ai/courses/pretraining-llms)**: Sung Kim and Lucy Park (Upstage), course on DeepLearning.AI. Data preparation, model configuration (including depth upscaling) and evaluation of a pretrained base model.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/how-transformer-llms-work"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[How Transformer LLMs Work](https://www.deeplearning.ai/courses/how-transformer-llms-work)**: Jay Alammar and Maarten Grootendorst, course on DeepLearning.AI. Short course (about 1 hour 44 minutes) on the transformer architecture behind LLMs.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://web.stanford.edu/class/cs25/"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[CS25: Transformers United V6](https://web.stanford.edu/class/cs25/)**: Steven Feng, Karan Singh, Michael C. Frank and Christopher Manning (Stanford). Stanford's seminar on Transformer research with a guest speaker most weeks. Also: [recordings](https://web.stanford.edu/class/cs25/recordings/), [playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM).

</td>
</tr>
</table>

#### Post-training and RL

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[The Post-Training Course (with Nathan Lambert's RLHF Book)](https://www.youtube.com/playlist?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y)**: Nathan Lambert. Free 21-video course on RLHF and post-training: reward models, PPO, DPO, RLVR, preference data and evals. Also: [course page](https://rlhfbook.com/course).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/reinforcement-learning-from-human-feedback"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Reinforcement Learning From Human Feedback](https://www.deeplearning.ai/courses/reinforcement-learning-from-human-feedback)**: Nikita Namjoshi (Google Cloud), course on DeepLearning.AI. Short course on tuning an LLM with RLHF using a reward model.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=p3sij8QzONQ"><img src="https://i.ytimg.com/vi/p3sij8QzONQ/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=p3sij8QzONQ"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[LLMs from Scratch: Practical Engineering from Base Model to PPO RLHF](https://www.youtube.com/watch?v=p3sij8QzONQ)**: freeCodeCamp.org. Long video that builds a language model and takes it through PPO-based RLHF.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/post-training-of-llms"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Post-training of LLMs](https://www.deeplearning.ai/courses/post-training-of-llms)**: Banghua Zhu (Nexusflow) on DeepLearning.AI. Short course on SFT, DPO and online RL (PPO and GRPO), with labs. The videos are free; the labs need Pro.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)**: Sharon Zhou (AMD) on DeepLearning.AI. Five modules on SFT, RLHF, reward modeling, PPO, GRPO and LoRA, then evaluation, data and production pipelines.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Reinforcement Fine-Tuning LLMs With GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo)**: Travis Addair and Arnav Garg (Predibase), course on DeepLearning.AI. Reward functions, LLM-as-a-judge for subjective tasks, reward hacking and the GRPO loss.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://web.stanford.edu/class/cs329h/"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS329H: Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/)**: Sanmi Koyejo (Stanford). Graduate course on learning from human preferences, including RLHF. Also: [Autumn 2024 lecture playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNm525zyAObP4al43WAifZz).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLs8w1Cdi-zvbUan-KlgwKN2CycndyKXXS"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[Reinforcement Learning for LLMs](https://www.youtube.com/playlist?list=PLs8w1Cdi-zvbUan-KlgwKN2CycndyKXXS)**: Luis Serrano (Luis Serrano Academy). Free playlist on RLHF, PPO, DPO, GRPO and KL divergence.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLfrHAQCRxtUs"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[Build A Reasoning Model (From Scratch)](https://www.youtube.com/playlist?list=PLfrHAQCRxtUs)**: Sebastian Raschka. Eight-video coding course on evaluation, verifiers, inference-time scaling, GRPO and distillation.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-26+V1"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Adding New Knowledge to LLMs (paid)](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-26+V1)**: NVIDIA Deep Learning Institute. One-day course on curating data with NeMo Curator, evaluation (including LLM-as-a-judge), continued pretraining, SFT, DPO and compression for deployment.

</td>
</tr>
</table>

#### Efficiency, inference and systems

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=tY75czj43_4"><img src="https://i.ytimg.com/vi/tY75czj43_4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=tY75czj43_4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[EfficientML.ai Lecture 1: Introduction (MIT 6.5940, Fall 2026)](https://www.youtube.com/watch?v=tY75czj43_4)**: MIT HAN Lab. Opening lecture of the efficient ML course (quantization, pruning, distillation and systems).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://web.stanford.edu/class/msande319/"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[MS&E 319: Efficient Generative Language Models](https://web.stanford.edu/class/msande319/)**: Amin Karbasi, Anay Mehrotra, Amin Saberi and Grigoris Velegkas (Stanford). Autumn 2026 course on efficient pretraining, architectures, quantization, speculative decoding and post-training.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLXrQ2OzD3YKA"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[AI Training and Inference](https://www.youtube.com/playlist?list=PLXrQ2OzD3YKA)**: Jia-Bin Huang. Short playlist on ZeRO and FSDP, parallelism, LoRA, speculative decoding, on-policy distillation, GRPO and serving.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.deeplearning.ai/courses/fast-and-efficient-llm-inference-with-vllm"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Fast & Efficient LLM Inference with vLLM](https://www.deeplearning.ai/courses/fast-and-efficient-llm-inference-with-vllm)**: Cedric Clyburn (Red Hat) on DeepLearning.AI. Short course on quantization, vLLM serving and benchmarking.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://cs2680.seas.harvard.edu"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[CS2680 Modern AI Systems: Agents and System Optimizations](https://cs2680.seas.harvard.edu)**: Juncheng Yang (Harvard). Follows one agent from the agent loop down to serving: batching, KV cache, routing, quantization and speculative decoding.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-07+V1"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Model Parallelism: Building and Deploying Large Neural Networks (paid)](https://learn.nvidia.com/courses/course-detail?course_id=course-v1:DLI+C-FX-07+V1)**: NVIDIA Deep Learning Institute. Instructor-led workshop on data, tensor and pipeline parallelism for training and deploying large models.

</td>
</tr>
</table>

#### Agent courses

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://cs329a.stanford.edu/"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS329A: Self-Improving AI Agents](https://cs329a.stanford.edu/)**: Aakanksha Chowdhery and Azalia Mirhoseini (Stanford). Course page and reading list on test-time compute, verifiers, tool use and agent evals.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=6YnLB0XbTnI"><img src="https://i.ytimg.com/vi/6YnLB0XbTnI/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=6YnLB0XbTnI"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CS329A, Part 1: Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI)**: Aakanksha Chowdhery and Azalia Mirhoseini (Stanford). Overview lecture for the course.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLangBM27OtEA"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS329A: Self-Improving AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLangBM27OtEA)**: Aakanksha Chowdhery and Azalia Mirhoseini (Stanford Online). The nine official lectures, from test-time compute and verification to deep-research agents and agent evals.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://cs329z.stanford.edu/"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/)**: Diyi Yang, Michael Ryan and John Yang (Stanford). Fall 2026 course on RAG, tool use, agent loops, data, evaluation and frameworks such as DSPy.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLPRcF5HR02_U"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[Stanford CS329Z: Engineering AI Agents (lecture playlist)](https://www.youtube.com/playlist?list=PLPRcF5HR02_U)**: Diyi Yang, Michael Ryan and John Yang (Stanford Online). The official Autumn 2026 lecture series.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/learn/agents-course/en/unit0/introduction"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction)**: Hugging Face. Free course on building and evaluating agents.

</td>
</tr>
</table>

### Foundations and Pretraining

#### Training recipes and pipelines

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[The Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)**: Hugging Face (HuggingFaceTB). Playbook for training small LLMs end to end.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=fLUtUkqYHnQ"><img src="https://i.ytimg.com/vi/fLUtUkqYHnQ/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=fLUtUkqYHnQ"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Everything I Learned Training Frontier Small Models](https://www.youtube.com/watch?v=fLUtUkqYHnQ)**: Maxime Labonne (Liquid AI), talk at AI Engineer. Data and post-training choices for training small frontier models.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=qLEBXkHb_w4"><img src="https://i.ytimg.com/vi/qLEBXkHb_w4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=qLEBXkHb_w4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 35 Minutes, I'll Make LLM Pre-training Click Forever](https://www.youtube.com/watch?v=qLEBXkHb_w4)**: Zachary Huang. Short, focused pretraining overview.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/mastering-llm-techniques-training/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Mastering LLM Techniques: Training](https://developer.nvidia.com/blog/mastering-llm-techniques-training/)**: Anjali Shah, Tiffany Yeung and Annamalai Chockalingam (NVIDIA). Building blocks of transformer training: tokenization, self-attention and faster attention variants such as FlashAttention and grouped-query attention.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=vHCVNr0uX_k"><img src="https://i.ytimg.com/vi/vHCVNr0uX_k/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=vHCVNr0uX_k"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Techniques for Efficient and Reproducible Foundation Model Pre-Training](https://www.youtube.com/watch?v=vHCVNr0uX_k)**: Dan Su (NVIDIA), talk on NVIDIA Developer. The Nemotron pretraining workflow: data curation, mixture and ordering, and architecture iteration.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=V2L6hufE2X4"><img src="https://i.ytimg.com/vi/V2L6hufE2X4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=V2L6hufE2X4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Understanding the end-to-end LLM training and inference pipeline](https://www.youtube.com/watch?v=V2L6hufE2X4)**: Mark Moyou, talk at PyData. Reviews the pipeline from pretraining, SFT and RLHF to deployment, cost and GPU choice.

</td>
</tr>
</table>

#### Architecture and scaling laws

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=CRHeytFA65g"><img src="https://i.ytimg.com/vi/CRHeytFA65g/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=CRHeytFA65g"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 2 Hours, I'll Make LLM Architectures Click Forever](https://www.youtube.com/watch?v=CRHeytFA65g)**: Zachary Huang. How decoder-only Transformers are put together, including attention variants, embeddings and the blocks that show up in modern LLMs.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2203.15556"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556)**: Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch et al. (DeepMind). Classic scaling-laws paper on compute-optimal pretraining.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2610.40325"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325)**: Chanakya Ekbote, Artidoro Pagnoni, Devendra Singh Sachan, Shruti Bhosale et al. Study of looping Transformer layers: when it helps, loop-specific adapters and parallel decoding.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[NVIDIA NeMo Accelerates LLM Innovation with Hybrid State Space Model Support](https://developer.nvidia.com/blog/nvidia-nemo-accelerates-llm-innovation-with-hybrid-state-space-model-support/)**: Ashraf Eassa (NVIDIA). How NeMo and Megatron-Core support pretraining and fine-tuning hybrid state space models.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=GBd7iuJkW08"><img src="https://i.ytimg.com/vi/GBd7iuJkW08/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=GBd7iuJkW08"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[CS25 V6: From Representation Learning to World Modeling](https://www.youtube.com/watch?v=GBd7iuJkW08)**: Hazel Nam (Brown University) and Lucas Maes (Mila). Seminar on world models moving from reconstruction to prediction in latent space, with two JEPA-based approaches.

</td>
</tr>
</table>

### Data and Synthetic Data

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/spaces/HuggingFaceFW/finephrase"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[The Synthetic Data Playbook: Generating Trillions of the Finest Tokens](https://huggingface.co/spaces/HuggingFaceFW/finephrase)**: Joël Niklaus, Guilherme Penedo, Hynek Kydlíček, Elie Bakouch et al. (Hugging Face). Playbook for turning web text into synthetic pretraining data, with the FinePhrase mix.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=Nk2HpRb1Vl4"><img src="https://i.ytimg.com/vi/Nk2HpRb1Vl4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=Nk2HpRb1Vl4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[What Makes Good Synthetic Pretraining Data](https://www.youtube.com/watch?v=Nk2HpRb1Vl4)**: Joël Niklaus, interviewed on Deep Learning with Yacine. Interview on what makes synthetic pretraining data useful. Also: [How to Generate Synthetic Pretraining Data?](https://www.youtube.com/watch?v=bKdc0vpezw8).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=s_o0myJzh30"><img src="https://i.ytimg.com/vi/s_o0myJzh30/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=s_o0myJzh30"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Building Synthetic Data Pipelines for Open Research and Scalable AI Development](https://www.youtube.com/watch?v=s_o0myJzh30)**: Maarten Van Segbroeck (NVIDIA), talk on NVIDIA Developer. Argues for manufacturing synthetic data on purpose and introduces NeMo Data Designer.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=3N-z1FgWbxw"><img src="https://i.ytimg.com/vi/3N-z1FgWbxw/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=3N-z1FgWbxw"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How to Curate Text Data for LLM Pretraining with NVIDIA NeMo Curator](https://www.youtube.com/watch?v=3N-z1FgWbxw)**: NVIDIA Developer. Tutorial on cleaning, filtering, de-duplicating and redacting pretraining text.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=vB9pHTZKoGQ"><img src="https://i.ytimg.com/vi/vB9pHTZKoGQ/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=vB9pHTZKoGQ"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How to Create an LLM Dataset: FineWeb Overview](https://www.youtube.com/watch?v=vB9pHTZKoGQ)**: Hugging Face. Overview of FineWeb and how to build a pretraining dataset.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/blog/WillHeld/utilimax-and-medu"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Optimizing Pretraining Data Mixes with LLM-Estimated Utility](https://huggingface.co/blog/WillHeld/utilimax-and-medu)**: Will Held. Balances utility, diversity and scale in pretraining mixtures using LLM estimates of source utility.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2604.16380"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Data Mixing for Large Language Models Pretraining: A Survey and Outlook](https://arxiv.org/abs/2604.16380)**: Zhuo Chen, Yuxuan Miao, Supryadi and Deyi Xiong. Survey of static and dynamic domain-sampling strategies for pretraining.

</td>
</tr>
</table>

### Evaluation and Benchmarking

#### Evaluation methodology and LLM-as-judge

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=8fNP4N46RRo"><img src="https://i.ytimg.com/vi/8fNP4N46RRo/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=8fNP4N46RRo"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CME295 Transformers & LLMs, Lecture 8: LLM Evaluation (Autumn 2025)](https://www.youtube.com/watch?v=8fNP4N46RRo)**: Afshine Amidi and Shervine Amidi (Stanford Online). Evaluating LLM output, from human ratings and BLEU or ROUGE to LLM-as-a-judge, factuality, agent evaluation and benchmarks. Also: [syllabus](https://cme295.stanford.edu/syllabus/2025/), [slides](https://cme295.stanford.edu/slides/fall25-cme295-lecture8.pdf).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2306.05685"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)**: Lianmin Zheng, Wei-Lin Chiang, Ying Sheng et al. Shows strong LLM judges can agree closely with humans, and measures position, verbosity and self-enhancement bias.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=Fk7ro8YtUNA"><img src="https://i.ytimg.com/vi/Fk7ro8YtUNA/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=Fk7ro8YtUNA"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[LLM Evaluation Needs a Real Science](https://www.youtube.com/watch?v=Fk7ro8YtUNA)**: Alex Shaw and Sanmi Koyejo, Snorkel AI. Talk on making LLM evaluation more rigorous than leaderboards.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=CGjuKIppZSs"><img src="https://i.ytimg.com/vi/CGjuKIppZSs/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=CGjuKIppZSs"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How to Benchmark Frontier LLM?](https://www.youtube.com/watch?v=CGjuKIppZSs)**: Florian Brand (Prime Intellect), on Deep Learning with Yacine. Practitioner discussion of how to benchmark frontier models.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://epoch.ai/gradient-updates/why-benchmarking-is-hard"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Why benchmarking is hard](https://epoch.ai/gradient-updates/why-benchmarking-is-hard)**: Florian Brand and Jean-Stanislas Denain (Epoch AI). Why two scores on the same benchmark are hard to compare: benchmark setup versus model access.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=5NCmJA8VoAE"><img src="https://i.ytimg.com/vi/5NCmJA8VoAE/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=5NCmJA8VoAE"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 45 Minutes, I'll Make LLM Evaluation Click Forever](https://www.youtube.com/watch?v=5NCmJA8VoAE)**: Zachary Huang. How LLM benchmarks evolved, ending with Goodhart's law and how to read a model launch table.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=S6uLzsqOOUc"><img src="https://i.ytimg.com/vi/S6uLzsqOOUc/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=S6uLzsqOOUc"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Evaluation, Build Your Own LLM Workshop #20](https://www.youtube.com/watch?v=S6uLzsqOOUc)**: Justin Angel. Workshop on leaderboards, benchmarks and perplexity, using a small model trained from scratch.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.anthropic.com/research/building-strong-safety-evaluations"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)**: Ruth Appel, Evan Frondorf, Jeremy Hadfield et al. (Anthropic). How Anthropic designs, runs and reports safety evaluations.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Scaling FineWeb to 1000+ languages, Step 1: finding signal in 100s of evaluation tasks](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fine-tasks)**: Hynek Kydlíček, Guilherme Penedo, Clémentine Fourier, Nathan Habib and Thomas Wolf (Hugging Face). Screens hundreds of multilingual tasks to find evals that give reliable signal in small ablations.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2510.27055"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Detecting Data Contamination in LLMs via In-Context Learning (CoDeC)](https://arxiv.org/abs/2510.27055)**: Michał Zawalski, Meriem Boubdir, Klaudia Bałazy, Besmira Nushi and Pablo Ribalta (NVIDIA). Flags training-data contamination by measuring how in-context examples change model confidence.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=31GUkCBD-Uc"><img src="https://i.ytimg.com/vi/31GUkCBD-Uc/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=31GUkCBD-Uc"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Building Closed-Loop Evals for a Multimodal Agent at Scale](https://www.youtube.com/watch?v=31GUkCBD-Uc)**: Soumya Gupta and Jai Chopra (Uber), talk at AI Engineer. How Uber builds closed-loop evaluations for a multimodal agent in production.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=TL527yTpxlk"><img src="https://i.ytimg.com/vi/TL527yTpxlk/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=TL527yTpxlk"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Complete Beginner's Course on AI Evaluations in 50 Minutes](https://www.youtube.com/watch?v=TL527yTpxlk)**: Aman Khan, on Peter Yang's channel. Introductory walkthrough of AI evals practice, in about 50 minutes.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=2CIIQ5KZWUM"><img src="https://i.ytimg.com/vi/2CIIQ5KZWUM/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=2CIIQ5KZWUM"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Evaluating LLM-based Applications](https://www.youtube.com/watch?v=2CIIQ5KZWUM)**: Databricks. Talk on evaluating applications built on LLMs, not only the models themselves.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=pu4Yc1BQu6o"><img src="https://i.ytimg.com/vi/pu4Yc1BQu6o/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=pu4Yc1BQu6o"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[The essentials of evaluating LLM systems](https://www.youtube.com/watch?v=pu4Yc1BQu6o)**: Snorkel AI. Talk on how to evaluate LLM systems in practice.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=u1pNrsR1txA"><img src="https://i.ytimg.com/vi/u1pNrsR1txA/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=u1pNrsR1txA"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Mitigating LLM Hallucinations with a Metrics-First Evaluation Framework](https://www.youtube.com/watch?v=u1pNrsR1txA)**: DeepLearning.AI. A metrics-first framework for spotting hallucination and related failures.

</td>
</tr>
</table>

#### Guides and courses

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://hamel.dev/blog/posts/evals-faq/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/)**: Hamel Husain and Shreya Shankar. Practical FAQ on designing and running AI evals.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/spaces/OpenEvals/evaluation-guidebook"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Evaluation Guidebook](https://huggingface.co/spaces/OpenEvals/evaluation-guidebook)**: OpenEvals (Hugging Face). Structured guidebook for LLM evaluation practice.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://maven.com/parlance-labs/evals"><img src="assets/reading-list/course.svg" alt="Course" width="240" height="72"></a>
</td>
<td valign="middle">

**[AI Evals For Engineers & PMs (paid)](https://maven.com/parlance-labs/evals)**: Hamel Husain and Shreya Shankar, on Maven. Cohort course on designing and running AI evals.

</td>
</tr>
</table>

#### Agent evaluation

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=qZj7sqmidqA"><img src="https://i.ytimg.com/vi/qZj7sqmidqA/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=qZj7sqmidqA"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[From Vibes to Production: Evaluating and Shipping AI Agents That Work 101](https://www.youtube.com/watch?v=qZj7sqmidqA)**: Laurie Voss (Arize AI), talk at AI Engineer. Why a faithfulness evaluator that sees the agent's sources beats a plain correctness judge.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=_iVIugwpiUI"><img src="https://i.ytimg.com/vi/_iVIugwpiUI/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=_iVIugwpiUI"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How to Evaluate AI Agents: Benchmark Design (Stanford CS329Z Lecture 12)](https://www.youtube.com/watch?v=_iVIugwpiUI)**: John Yang (Stanford Online). Why agents are hard to evaluate and what makes a benchmark trustworthy.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=J61-q-mk9y0"><img src="https://i.ytimg.com/vi/J61-q-mk9y0/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=J61-q-mk9y0"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[LLM-as-a-Judge: How to Grade AI Agents (Stanford CS329Z Lecture 13)](https://www.youtube.com/watch?v=J61-q-mk9y0)**: John Yang (Stanford Online). Grader types, judge prompts, judge biases and pass@k versus pass^k.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.anthropic.com/research/demystifying-evals-for-ai-agents"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)**: Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares and Jiri De Jonghe (Anthropic). Structure of an agent eval, grader types, capability versus regression tests and non-determinism.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=7GW-9ug2nvw"><img src="https://i.ytimg.com/vi/7GW-9ug2nvw/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=7GW-9ug2nvw"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Terminal-Bench: Evaluating AI Agents (Stanford CS329Z Guest Lecture)](https://www.youtube.com/watch?v=7GW-9ug2nvw)**: Alex Shaw and Ryan Marten (Laude Institute), Stanford Online. How Terminal-Bench is built, from writing tasks and verifiers to preventing reward hacking.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=UCn5gG0haCI"><img src="https://i.ytimg.com/vi/UCn5gG0haCI/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=UCn5gG0haCI"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Benchtalks #1: Alex Shaw (Terminal-Bench, Harbor): Building the benchmark factory](https://www.youtube.com/watch?v=UCn5gG0haCI)**: Alex Shaw, Snorkel AI. How Terminal-Bench and Harbor were built.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=iNkFlCiij0U"><img src="https://i.ytimg.com/vi/iNkFlCiij0U/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=iNkFlCiij0U"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[The Art & Science of Benchmarking Agents](https://www.youtube.com/watch?v=iNkFlCiij0U)**: Vincent Chen (Snorkel AI), talk at AI Engineer. How to design agent benchmarks.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=UxMZfbWI3LY"><img src="https://i.ytimg.com/vi/UxMZfbWI3LY/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=UxMZfbWI3LY"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Agentic Evaluations Workshop](https://www.youtube.com/watch?v=UxMZfbWI3LY)**: Hugging Face. Workshop on evaluating agents.

</td>
</tr>
</table>

#### Benchmarks and leaderboards

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Humanity's First Exam: Measuring the Reliability Floor of LLMs](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)**: Oran Kelly, Anastasios Kementsietsidis, Chrysovalantis Anastasiou, Alex Yakubovich et al. (Google DeepMind). Benchmark of simple prompts that measures consistent success on easy variants, not only pass@1. Also: [leaderboard](https://www.kaggle.com/benchmarks/deepmind/hfe/tasks).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.primeintellect.ai/blog/auditing-public-evaluations"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Learnings from Auditing Public Evaluations](https://www.primeintellect.ai/blog/auditing-public-evaluations)**: Prime Intellect. Broken graders, reward hacking and saturated public evals, with open fixes.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://artificialanalysis.ai/methodology/intelligence-benchmarking"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Intelligence Benchmarking (methodology)](https://artificialanalysis.ai/methodology/intelligence-benchmarking)**: Artificial Analysis. Methodology behind an independent model leaderboard.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://gorilla.cs.berkeley.edu/leaderboard.html"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Berkeley Function Calling Leaderboard (BFCL) V4](https://gorilla.cs.berkeley.edu/leaderboard.html)**: Shishir Patil et al. (UC Berkeley). Leaderboard and harness for tool and function calling. Also: [Gorilla repository](https://github.com/ShishirPatil/gorilla).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/harbor-framework/terminal-bench-2"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Terminal-Bench 2](https://github.com/harbor-framework/terminal-bench-2)**: Harbor / Laude Institute. Second major version of Terminal-Bench. Also: [Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1).

</td>
</tr>
</table>

### Distributed Training and Systems

#### Distributed training

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/spaces/nanotron/ultrascale-playbook"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook)**: Nouamane Tazi, Ferdinand Mom, Haojun Zhao, Phuc Nguyen et al. (Hugging Face). Guide built on 4,000+ scaling experiments covering data, tensor, pipeline, context and expert parallelism, ZeRO and kernels. Also: [walkthrough](https://www.youtube.com/watch?v=og8Y6z2xC0I), [talk](https://www.youtube.com/watch?v=_Ig6_gAgFaQ), [PyTorch Foundation talk](https://www.youtube.com/watch?v=8XXfOj-IUdY), [GPU MODE lecture](https://www.youtube.com/watch?v=1E8GDR8QXKw), [Stanford CS25 talk, adds MoE](https://www.youtube.com/watch?v=I5BKi32IEa8).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=dHAEc9dmsF4"><img src="https://i.ytimg.com/vi/dHAEc9dmsF4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=dHAEc9dmsF4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Distributed LLM Training Explained: Data, Tensor and Pipeline Parallelism](https://www.youtube.com/watch?v=dHAEc9dmsF4)**: Codemia. Walks through training a 70B model on 512 GPUs, including ZeRO, FSDP and what goes wrong on long runs.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=lrEL8y8oy7c"><img src="https://i.ytimg.com/vi/lrEL8y8oy7c/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=lrEL8y8oy7c"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 1 Hour, I'll Make LLM Training Engines Click Forever](https://www.youtube.com/watch?v=lrEL8y8oy7c)**: Zachary Huang. How large-scale training stacks are put together.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=gHaNUcS1_O4"><img src="https://i.ytimg.com/vi/gHaNUcS1_O4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=gHaNUcS1_O4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://www.youtube.com/watch?v=gHaNUcS1_O4)**: Jared Casper, talk at @Scale. Author talk on the Megatron-LM cluster-training paper.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2104.04473"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473)**: Deepak Narayanan, Mohammad Shoeybi, Jared Casper et al. The standard paper on data, tensor and pipeline parallelism for LLM pretraining.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/1909.08053"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053)**: Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper and Bryan Catanzaro (NVIDIA). The 2019 paper that introduced Megatron-style intra-layer model parallelism.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/1806.03377"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[PipeDream: Fast and Efficient Pipeline Parallel DNN Training](https://arxiv.org/abs/1806.03377)**: Aaron Harlap, Deepak Narayanan, Amar Phanishayee, Vivek Seshadri, Nikhil Devanur, Greg Ganger and Phil Gibbons. Pipeline-parallel training paper, including the 1F1B schedule later used in large LLM training.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://aclanthology.org/2023.acl-long.134/"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Sequence Parallelism: Long Sequence Training from System Perspective](https://aclanthology.org/2023.acl-long.134/)**: Shenggui Li, Fuzhao Xue, Chaitanya Baranwal, Yongbin Li and Yang You. ACL 2023 paper on sequence (ring) parallelism for long-context training.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Efficiently Scale LLM Training Across a Large GPU Cluster with Alpa and Ray](https://developer.nvidia.com/blog/efficiently-scale-llm-training-across-a-large-gpu-cluster-with-alpa-and-ray/)**: Jiao Dong (Anyscale), Hao Zheng and Lianmin Zheng (UC Berkeley) and Phi Nguyen. How Alpa searches for a parallelism plan and Ray runs it across a cluster. Published on the NVIDIA Technical Blog.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://wrightfunctions.com/articles/training-on-16000-gpus/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[How Do You Train One Model on 16,000 GPUs?](https://wrightfunctions.com/articles/training-on-16000-gpus/)**: Konrad Wright. Practitioner account of large-scale training failures and coordination.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2511.17127"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Training Foundation Models on a Full-Stack AMD Platform: Compute, Networking, and System Design](https://arxiv.org/abs/2511.17127)**: Quentin Anthony, Yury Tokpanov, Skyler Szot et al. (Zyphra, IBM, AMD). Case study of large MoE pretraining on AMD MI300X, covering collectives, sizing and operations.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=yn4GGAtZ7QE"><img src="https://i.ytimg.com/vi/yn4GGAtZ7QE/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=yn4GGAtZ7QE"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[The Engineering Behind Training a 2 Trillion Parameter LLM](https://www.youtube.com/watch?v=yn4GGAtZ7QE)**: PY. The engineering of very large-scale LLM training.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=pDGI668pNg0"><img src="https://i.ytimg.com/vi/pDGI668pNg0/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=pDGI668pNg0"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[DeepSpeed: All the tricks to scale to gigantic models](https://www.youtube.com/watch?v=pDGI668pNg0)**: Mark Saroufim. DeepSpeed's methods for scaling training, including ZeRO and related techniques.

</td>
</tr>
</table>

#### Mixture of Experts

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/blog/moe"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Mixture of Experts Explained](https://huggingface.co/blog/moe)**: Omar Sanseviero, Lewis Tunstall, Philipp Schmid, Sourab Mangrulkar et al. (Hugging Face). Sparse expert routing, load balancing and Switch Transformers. Read before the handbook below.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/spaces/huggingface/moe-blogpost"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost)**: Nouamane Tazi, Leandro von Werra and Thomas Wolf (Hugging Face). Practical guide to training MoE models with Megatron-LM: routing, expert parallelism and communication. Also: [section 3.2, who selects](https://huggingface.co/spaces/huggingface/moe-blogpost#s-3-2-who-selects).

</td>
</tr>
</table>

#### GPUs and hardware

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://jax-ml.github.io/scaling-book/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[How To Scale Your Model](https://jax-ml.github.io/scaling-book/)**: Jacob Austin, Sholto Douglas, Roy Frostig, Anselm Levskaya et al. (Google DeepMind). Systems book on LLM training and inference: accelerators, roofline analysis, communication and parallelism.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://jax-ml.github.io/scaling-book/gpus/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[How to Think About GPUs](https://jax-ml.github.io/scaling-book/gpus/)**: Jacob Austin, Swapnil Patil, Adam Paszke et al. (Google DeepMind). The GPU chapter of How To Scale Your Model: architecture, networking and collectives.

</td>
</tr>
</table>

### Post-training (SFT, RLHF, RL)

#### Overviews and talks

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=5l3l9aEwHlo"><img src="https://i.ytimg.com/vi/5l3l9aEwHlo/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=5l3l9aEwHlo"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 42 Minutes, I'll Make LLM Post-Training Click Forever](https://www.youtube.com/watch?v=5l3l9aEwHlo)**: Zachary Huang. SFT and chat templates, RLHF with PPO and DPO, RLVR and GRPO, distillation and tool use.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=1pmyTnGOevU"><img src="https://i.ytimg.com/vi/1pmyTnGOevU/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=1pmyTnGOevU"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Introduction to LLM Post Training](https://www.youtube.com/watch?v=1pmyTnGOevU)**: Maxime Labonne. Compact post-training survey.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=Ud4sQz-5TOk"><img src="https://i.ytimg.com/vi/Ud4sQz-5TOk/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=Ud4sQz-5TOk"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Today's Most Impactful Post-Training Research Directions](https://www.youtube.com/watch?v=Ud4sQz-5TOk)**: Nathan Lambert, talk at Cornell University. Open problems in post-training, from character training to agentic RL and open RL environments.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=2oH6PWPrYFo"><img src="https://i.ytimg.com/vi/2oH6PWPrYFo/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=2oH6PWPrYFo"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CS336, Lecture 15: Mid/Post-Training](https://www.youtube.com/watch?v=2oH6PWPrYFo)**: Tatsunori Hashimoto (Stanford). Mid-training, SFT and RLHF.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.the-information-bottleneck.com/p/post-training-is-where-models-are-a6d484e3"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Post-Training Is Where Models Are Made Now](https://www.the-information-bottleneck.com/p/post-training-is-where-models-are-a6d484e3)**: Ravid Shwartz Ziv, podcast with Maxime Labonne. Conversation on SFT, RL and distillation, and why post-training now shapes most of a model's useful behavior.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2502.21321"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[LLM Post-Training: A Deep Dive into Reasoning Large Language Models](https://arxiv.org/abs/2502.21321)**: Komal Kumar, Tajamul Ashraf, Omkar Thawakar, Rao Muhammad Anwer et al. Survey of post-training methods for reasoning models.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=OkEGJ5G3foU"><img src="https://i.ytimg.com/vi/OkEGJ5G3foU/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=OkEGJ5G3foU"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Reinforcement Learning, Kernels, Reasoning, Quantization & Agents (Full Workshop)](https://www.youtube.com/watch?v=OkEGJ5G3foU)**: Daniel Han, workshop at AI Engineer. RL for LLMs including reward design, plus kernels and very low-bit quantization of models such as DeepSeek-R1.

</td>
</tr>
</table>

#### RLHF and preference learning

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=qPN_XZcJf_s"><img src="https://i.ytimg.com/vi/qPN_XZcJf_s/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=qPN_XZcJf_s"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Reinforcement Learning with Human Feedback (RLHF), Clearly Explained!!!](https://www.youtube.com/watch?v=qPN_XZcJf_s)**: Josh Starmer (StatQuest). First-principles explainer of RLHF.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://zenodo.org/records/23996511"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Reinforcement Learning: Mathematics and algorithms from MDPs to RLHF, InstructGPT, and DeepSeek-R1, with Python](https://zenodo.org/records/23996511)**: Dipesh Gautam. Free open textbook from MDPs to RLHF and reasoning-model RL. Also: [code](https://github.com/dipeshgautam2012/rl-book-project).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=y2aBgSgbsIk"><img src="https://i.ytimg.com/vi/y2aBgSgbsIk/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=y2aBgSgbsIk"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 12 Minutes, and DPO Will Click Forever](https://www.youtube.com/watch?v=y2aBgSgbsIk)**: Zachary Huang. Direct Preference Optimization.

</td>
</tr>
</table>

#### Reasoning, RL and fine-tuning

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=xT4jxQUl0X8"><img src="https://i.ytimg.com/vi/xT4jxQUl0X8/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=xT4jxQUl0X8"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[DeepSeek's GRPO (Group Relative Policy Optimization)](https://www.youtube.com/watch?v=xT4jxQUl0X8)**: Julia Turc. How Group Relative Policy Optimization works, the method behind much recent reasoning-model post-training.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=ebnX5Ur1hBk"><img src="https://i.ytimg.com/vi/ebnX5Ur1hBk/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=ebnX5Ur1hBk"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CS25 V5: Large Language Model Reasoning](https://www.youtube.com/watch?v=ebnX5Ur1hBk)**: Denny Zhou (Google DeepMind), on Stanford Online. Reasoning, decoding-time compute, and when RL with verifiers helps more than prompting or SFT.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://thinkingmachines.ai/blog/lora/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)**: John Schulman and Thinking Machines Lab. Shows carefully configured LoRA can match full fine-tuning on post-training workloads. Also: [TRL reproduction guide](https://huggingface.co/docs/trl/main/en/lora_without_regret).

</td>
</tr>
</table>

### Inference and Serving

#### Fundamentals

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)**: Shashank Verma and Neal Vaidya (NVIDIA). Prefill and decoding, KV cache, attention optimizations, batching, quantization and speculative decoding.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=cbEhkd4ZeKs"><img src="https://i.ytimg.com/vi/cbEhkd4ZeKs/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=cbEhkd4ZeKs"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[The Engineering Behind LLM Inference: Inside the GPU](https://www.youtube.com/watch?v=cbEhkd4ZeKs)**: PY. Why the GPU often waits on memory during token generation.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=jLDyJqAOrmQ"><img src="https://i.ytimg.com/vi/jLDyJqAOrmQ/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=jLDyJqAOrmQ"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[The Engineering Behind LLM Inference: Speculative Decoding and Long Context](https://www.youtube.com/watch?v=jLDyJqAOrmQ)**: PY. Follow-up on speculative decoding and long context.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=_xM8scs4_x4"><img src="https://i.ytimg.com/vi/_xM8scs4_x4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=_xM8scs4_x4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4)**: Caleb Writes Code. Short tour of llama.cpp, vLLM, SGLang, TensorRT-LLM and TGI.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=I2QhfZ0aVmk"><img src="https://i.ytimg.com/vi/I2QhfZ0aVmk/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=I2QhfZ0aVmk"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Give Me 1 Hour, I'll Make LLM Inference Engines Click Forever](https://www.youtube.com/watch?v=I2QhfZ0aVmk)**: Zachary Huang. How an inference engine runs, from the KV cache and continuous batching to PagedAttention, speculative decoding and parallelism.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://handbook.modular.com/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[LLM Inference Handbook](https://handbook.modular.com/)**: Modular. Handbook on the main ideas in LLM inference and serving.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://docs.modelplane.ai/guides/inference-guide/"><img src="assets/reading-list/documentation.svg" alt="Documentation" width="240" height="72"></a>
</td>
<td valign="middle">

**[An Open Field Guide to Inference Engineering](https://docs.modelplane.ai/guides/inference-guide/)**: Modelplane. Practical guide to designing and operating LLM inference systems.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[LLM Inference Benchmarking: Fundamental Concepts](https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/)**: Vinh Nguyen, Wenwen Gao, Emily Apsey, Ganesh Kudleppanavar, Neelay Shah and Elias Bermudez (NVIDIA). First post in a three-part series on latency and throughput metrics for LLM inference. Also: [GenAI-Perf and NIM](https://developer.nvidia.com/blog/llm-performance-benchmarking-measuring-nvidia-nim-performance-with-genai-perf/), [Performance Tuning with TensorRT-LLM](https://developer.nvidia.com/blog/llm-inference-benchmarking-performance-tuning-with-tensorrt-llm/).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=80bIUggRJf4"><img src="https://i.ytimg.com/vi/80bIUggRJf4/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=80bIUggRJf4"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[The KV Cache: Memory Usage in Transformers](https://www.youtube.com/watch?v=80bIUggRJf4)**: Efficient NLP. How the KV cache uses memory in transformers.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=9tvJ_GYJA-o"><img src="https://i.ytimg.com/vi/9tvJ_GYJA-o/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=9tvJ_GYJA-o"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Mastering LLM Inference Optimization From Theory to Cost Effective Deployment](https://www.youtube.com/watch?v=9tvJ_GYJA-o)**: Mark Moyou, talk at AI Engineer. Inference optimization from theory through cost-aware deployment.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=uV_aY2JDyc0"><img src="https://i.ytimg.com/vi/uV_aY2JDyc0/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=uV_aY2JDyc0"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Optimizing LLM Training and Inference Performance on GPUs (Workshop)](https://www.youtube.com/watch?v=uV_aY2JDyc0)**: Faradawn Yang, at the Optimized AI Conference. Workshop on GPU performance for both training and inference.

</td>
</tr>
</table>

#### vLLM and serving systems

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://docs.vllm.ai/en/latest/"><img src="assets/reading-list/documentation.svg" alt="Documentation" width="240" height="72"></a>
</td>
<td valign="middle">

**[vLLM documentation](https://docs.vllm.ai/en/latest/)**: vLLM project. Official documentation for the vLLM serving engine. Also: [Tool Calling](https://docs.vllm.ai/en/latest/features/tool_calling/), [Data Parallel Deployment](https://docs.vllm.ai/en/latest/serving/data_parallel_deployment/).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.aleksagordic.com/blog/vllm"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Inside vLLM: Anatomy of a High-Throughput LLM Inference System](https://www.aleksagordic.com/blog/vllm)**: Aleksa Gordić. How vLLM is built, from scheduling and PagedAttention to the serving path.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/blog/continuous_batching"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Continuous batching from first principles](https://huggingface.co/blog/continuous_batching)**: Rémi Ouazan Reboul and Luc Georges (Hugging Face). Derives continuous batching from attention and the KV cache.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://blog.shubhamtatvamasi.com/vllm-deep-dive-how-pagedattention-continuous-batching-and-the-v1-engine-serve-llms-in-production"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[vLLM Deep Dive: How PagedAttention, Continuous Batching and the V1 Engine Serve LLMs in Production](https://blog.shubhamtatvamasi.com/vllm-deep-dive-how-pagedattention-continuous-batching-and-the-v1-engine-serve-llms-in-production)**: Shubham Tatvamasi. Production-oriented look at PagedAttention, continuous batching and the V1 engine.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=7_h-024X7l8"><img src="https://i.ytimg.com/vi/7_h-024X7l8/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=7_h-024X7l8"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How NVIDIA Dynamo Speeds Up LLM Inference with Disaggregated Serving](https://www.youtube.com/watch?v=7_h-024X7l8)**: Nathan Sudhakar. Disaggregated prefill and decode with NVIDIA Dynamo.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[How to Reduce KV Cache Bottlenecks with NVIDIA Dynamo](https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo)**: NVIDIA Technical Blog. KV-cache bottlenecks and how Dynamo addresses them.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/scaling-large-moe-models-with-wide-expert-parallelism-on-nvl72-rack-scale-systems/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Scaling Large MoE Models with Wide Expert Parallelism on NVL72 Rack Scale Systems](https://developer.nvidia.com/blog/scaling-large-moe-models-with-wide-expert-parallelism-on-nvl72-rack-scale-systems/)**: Eduardo Alvarez, Chen Xiaoming, Jun Yang, Kaiyu Xie and Dongxu Yang (NVIDIA). How wide expert parallelism is used to serve and scale large MoE models on NVL72 racks.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Disaggregated Inference at Scale with PyTorch & vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/)**: Hongyi Jia, Jinghui Zhang, Lu Fang, Stephen Chen et al. (PyTorch). Disaggregated prefill and decode serving with PyTorch and vLLM.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.fast.ai/posts/2026-11-30-tutorials/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Interactive Tutorials on AI: Flow Matching, Diffusion, and Speculative Decoding](https://www.fast.ai/posts/2026-11-30-tutorials/)**: Tommy C, Erik Gaasedelen and Rachel Thomas (Answer.AI), with a tutorial by Lisa Dlima. Interactive tutorials; the speculative decoding material is the relevant part here.

</td>
</tr>
</table>

### Compression, Quantization and Distillation

#### Pruning and compression

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2407.14679"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679)**: Saurav Muralidharan, Sharath Turuvekere Sreenivas, Raviraj Joshi et al. Pruning followed by distillation, deriving 8B and 4B Minitron models from Nemotron-4 15B with far fewer tokens.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[LLM Model Pruning and Knowledge Distillation with NVIDIA NeMo Framework](https://developer.nvidia.com/blog/llm-model-pruning-and-knowledge-distillation-with-nvidia-nemo-framework/)**: Gomathy Venkata Krishnan, Vinh Nguyen, Shashank Verma and Asha Anoosheh (NVIDIA). Worked tutorial that prunes a Llama 3.1 8B teacher to 4B and distills it.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2502.01717"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Choose Your Model Size: Any Compression of Large Language Models Without Re-Computation](https://arxiv.org/abs/2502.01717)**: Martin Genzel, Patrick Putzky, Pengfei Zhao et al. (TMLR). ACIP: prune once, then cut a model to any size without re-running compression.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2601.22787"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Float8@2bits: Entropy Coding Enables Data-Free Model Compression](https://arxiv.org/abs/2601.22787)**: Patrick Putzky, Martin Genzel, Mattes Mollenhauer, Sebastian Schulze et al. Data-free compression using Float8 and entropy coding.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www2.statmt.org/wmt26/model-compression.html"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[WMT26 Shared Task: Model Compression](https://www2.statmt.org/wmt26/model-compression.html)**: WMT26 (EMNLP 2026). Shared task on compressing models for machine translation, a current public compression evaluation setting.

</td>
</tr>
</table>

#### Quantization

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=qoQJq5UwV1c"><img src="https://i.ytimg.com/vi/qoQJq5UwV1c/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=qoQJq5UwV1c"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How LLMs survive in low precision: Quantization Fundamentals](https://www.youtube.com/watch?v=qoQJq5UwV1c)**: Julia Turc. Integer and floating-point formats, PTQ versus QAT, scale, zero point and clipping.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Model Quantization: Concepts, Methods, and Why It Matters](https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/)**: Ruixiang Wang and Luca Spindler (NVIDIA). First post in a quantization series covering formats, PTQ versus QAT, and why quantization works. Also: [Post-Training Quantization Using NVIDIA Model Optimizer](https://developer.nvidia.com/blog/model-quantization-post-training-quantization-using-nvidia-model-optimizer/).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/optimizing-llms-for-performance-and-accuracy-with-post-training-quantization/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Optimizing LLMs for Performance and Accuracy with Post-Training Quantization](https://developer.nvidia.com/blog/optimizing-llms-for-performance-and-accuracy-with-post-training-quantization/)**: Eduardo Alvarez, Huizi Mao, Wei-Ming Chen and Omri Almog (NVIDIA). Post-training quantization for inference performance with limited accuracy loss.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit)**: NVIDIA Technical Blog. Native 4-bit training with NVFP4.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Introducing NVFP4 for Efficient and Accurate Low-Precision Inference](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)**: Eduardo Alvarez, Omri Almog, Eric Chung, Simon Layton, Dusan Stosic, Ronny Krashinsky and Kyle Aubrey (NVIDIA). NVFP4 for inference. Also: [NVFP4 Trains with Precision of 16-Bit and Speed and Efficiency of 4-Bit](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2507.04610"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[any4: Learned 4-bit Numeric Representation for LLMs](https://arxiv.org/abs/2507.04610)**: Mostafa Elhoushi and Jeff Johnson. Learned 4-bit weight format for LLM quantization. Also: [code](https://github.com/facebookresearch/any4).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2509.23500"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Beyond Outliers: A Study of Optimizers Under Quantization](https://arxiv.org/abs/2509.23500)**: Georgios Vlassis, Saleh Ashkboos, Alexandra Volkova, Torsten Hoefler and Dan Alistarh. How optimizer choice interacts with quantization.

</td>
</tr>
</table>

#### Distillation

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/blog/Kseniase/kd"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Everything You Need to Know about Knowledge Distillation](https://huggingface.co/blog/Kseniase/kd)**: Alyona Vert, edited by Ksenia Se. Teacher-student distillation, main variants, scaling laws and limits.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=JIPaWplqj_A"><img src="https://i.ytimg.com/vi/JIPaWplqj_A/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=JIPaWplqj_A"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[EfficientML.ai Lecture 9: Knowledge Distillation (MIT 6.5940, Fall 2026)](https://www.youtube.com/watch?v=JIPaWplqj_A)**: MIT HAN Lab. The distillation lecture of the 2026 course.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=msp69FR5NZs"><img src="https://i.ytimg.com/vi/msp69FR5NZs/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=msp69FR5NZs"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Build A Reasoning Model From Scratch 8: Distillation](https://www.youtube.com/watch?v=msp69FR5NZs)**: Sebastian Raschka. Distillation episode of the reasoning-model series.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2502.08606"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Distillation Scaling Laws](https://arxiv.org/abs/2502.08606)**: Dan Busbridge, Amitis Shidani, Floris Weers et al. How student quality scales with size, tokens and teacher loss, and when distillation beats training from scratch.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2602.20816"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Don't Ignore the Tail: Decoupling top-K Probabilities for Efficient Language Model Distillation](https://arxiv.org/abs/2602.20816)**: Sayantan Dasgupta, Trevor Cohn and Timothy Baldwin. Tail-aware distillation loss that avoids domination by the teacher's top modes.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2605.11513"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[A Study on Hidden Layer Distillation for Large Language Model Pre-Training](https://arxiv.org/abs/2605.11513)**: Maxime Guigon, Lucas Dixon and Michaël E. Sander. Hidden-state distillation during pretraining can lower perplexity relative to logit distillation, but does not show a reliable gain on downstream tasks.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://openreview.net/forum?id=IcVSKhVpKu"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Improving Language Model Distillation through Hidden State Matching](https://openreview.net/forum?id=IcVSKhVpKu)**: Sayantan Dasgupta and Trevor Cohn (ICLR 2025). Earlier hidden-state matching work for distillation.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/blog/sergiopaniego/mopd-trl"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[MOPD: how frontier labs merge RL experts into one model and how to do it using TRL](https://huggingface.co/blog/sergiopaniego/mopd-trl)**: Sergio Paniego. Multi-teacher on-policy distillation, with a TRL walkthrough.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2503.12067"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[A Comprehensive Survey on Knowledge Distillation](https://arxiv.org/abs/2503.12067)**: Amir M. Mansourian, Rozhan Ahmadi et al. 2025 survey of knowledge distillation, including LLM settings.

</td>
</tr>
</table>

### Agents

#### Concepts and design

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=nU2a2lm6vDE"><img src="https://i.ytimg.com/vi/nU2a2lm6vDE/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=nU2a2lm6vDE"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Stanford CME295 Transformers & LLMs, Lecture 6: AI Agents](https://www.youtube.com/watch?v=nU2a2lm6vDE)**: Afshine Amidi and Shervine Amidi (Stanford Online). The agents lecture from the Autumn 2026 series.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.anthropic.com/research/building-effective-agents"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Building effective agents](https://www.anthropic.com/research/building-effective-agents)**: Erik S. and Barry Zhang (Anthropic). Simple, composable agent patterns and when a workflow is enough.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses)**: Maarten Grootendorst. Illustrated guide to the tools, memory, context and orchestration around a model.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2506.02153"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Small Language Models are the Future of Agentic AI](https://arxiv.org/abs/2506.02153)**: Peter Belcak, Greg Heinrich, Shizhe Diao et al. (NVIDIA). Position paper arguing smaller specialized models often suit agent systems better.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=4biXYSNkn9Y"><img src="https://i.ytimg.com/vi/4biXYSNkn9Y/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=4biXYSNkn9Y"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Loop Engineering explained in 8min..](https://www.youtube.com/watch?v=4biXYSNkn9Y)**: Caleb Writes Code. Putting loops around the agent and its environment to handle wider scope.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=77hHgDkbtLI"><img src="https://i.ytimg.com/vi/77hHgDkbtLI/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=77hHgDkbtLI"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Weight-Space Programming explained in 10min..](https://www.youtube.com/watch?v=77hHgDkbtLI)**: Caleb Writes Code. An LLM inspecting and editing another model's weights.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=438fSpJ-FjE"><img src="https://i.ytimg.com/vi/438fSpJ-FjE/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=438fSpJ-FjE"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Ontologies as Guardrails for Agents](https://www.youtube.com/watch?v=438fSpJ-FjE)**: Frank Coyle (UC Berkeley), talk at AI Engineer. Using ontologies as guardrails for agent behavior.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=-TiET_K-E_g"><img src="https://i.ytimg.com/vi/-TiET_K-E_g/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=-TiET_K-E_g"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents](https://www.youtube.com/watch?v=-TiET_K-E_g)**: Cormac Brick (Google), talk at AI Engineer. Fine-tuning small models so they can act as on-device agents.

</td>
</tr>
</table>

#### Tool use and frameworks

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=s0S38lz6O7M"><img src="https://i.ytimg.com/vi/s0S38lz6O7M/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=s0S38lz6O7M"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[How AI Agents Use Tools: Function Calling & MCP (Stanford CS329Z Lecture 4)](https://www.youtube.com/watch?v=s0S38lz6O7M)**: Diyi Yang (Stanford Online). Function calling and the Model Context Protocol.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=q0Q-Hy8TTps"><img src="https://i.ytimg.com/vi/q0Q-Hy8TTps/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=q0Q-Hy8TTps"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[DSPy vs. LangGraph: AI Agent Frameworks Explained (Stanford CS329Z Lecture 5)](https://www.youtube.com/watch?v=q0Q-Hy8TTps)**: Michael Ryan (Stanford Online). Compares DSPy and LangGraph as agent frameworks.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=TlX_ft_PQIM"><img src="https://i.ytimg.com/vi/TlX_ft_PQIM/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=TlX_ft_PQIM"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Multi-Agent Systems: When More Agents Help or Hurt (Stanford CS329Z Lecture 8)](https://www.youtube.com/watch?v=TlX_ft_PQIM)**: Michael Ryan (Stanford Online). When multi-agent setups help and when they hurt.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=e_m99aR7_3Q"><img src="https://i.ytimg.com/vi/e_m99aR7_3Q/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=e_m99aR7_3Q"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Optimizing AI Agents: Prompts vs. Weights, GEPA and GRPO (Stanford CS329Z Lecture 9)](https://www.youtube.com/watch?v=e_m99aR7_3Q)**: Michael Ryan (Stanford Online). Optimizing agents through prompts or weights.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/OpenBMB/ToolBench"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[ToolBench](https://github.com/OpenBMB/ToolBench)**: OpenBMB. ICLR 2024 platform and benchmark for training, serving and evaluating tool-using LLMs.

</td>
</tr>
</table>

#### Harnesses

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2610.14224"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224)**: Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu, Bhavana Dalvi Mishra et al. (Google Cloud AI Research and Northwestern University). Improves an agent's prompts, tools, memory and skills with model weights fixed. Also: [code](https://github.com/google-research/harness2), [site](https://harness2.github.io).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=dHJxhvKIMlU"><img src="https://i.ytimg.com/vi/dHJxhvKIMlU/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=dHJxhvKIMlU"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Harness Engineering Full Course: Claude Code From First Principles](https://www.youtube.com/watch?v=dHJxhvKIMlU)**: Decoding AI. Free two-hour course on building a coding-agent harness.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=ajzjtJR9-uY"><img src="https://i.ytimg.com/vi/ajzjtJR9-uY/hqdefault.jpg" alt="Video thumbnail" width="240" height="135"></a><br>
<a href="https://www.youtube.com/watch?v=ajzjtJR9-uY"><img src="assets/reading-list/video.svg" alt="Play on YouTube" width="240" height="40"></a>
</td>
<td valign="middle">

**[Don't Train the Model, Evolve the Harness (ADK + Gemma 4, Part 3)](https://www.youtube.com/watch?v=ajzjtJR9-uY)**: Anusha Sabbineni. Improving the agent harness instead of the model weights.

</td>
</tr>
</table>

#### Training agents

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/playlist?list=PLo2EIpI_JMQvQZm-kVlz4wY1vWF0LBcf5"><img src="assets/reading-list/playlist.svg" alt="YouTube playlist" width="240" height="72"></a>
</td>
<td valign="middle">

**[Post-training Agents](https://www.youtube.com/playlist?list=PLo2EIpI_JMQvQZm-kVlz4wY1vWF0LBcf5)**: Hugging Face. Seven-video series on training agents, including [a workshop](https://www.youtube.com/watch?v=CKFUx7COIwQ) on training agents at the industry frontier.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://yifanzhang-pro.github.io/Skill2Env/"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Skill2Env: Reinforcing Agents with Collective Skills](https://yifanzhang-pro.github.io/Skill2Env/)**: Binfeng Xu, Jian Hu, Hao Zhang et al. (NVIDIA). Turns public Agent Skills into executable terminal environments for agentic RL. Also: [code](https://github.com/NVlabs/Skill2Env).

</td>
</tr>
</table>

### Books

#### Free books and online texts

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.baseten.co/inference-engineering"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Inference Engineering](https://www.baseten.co/inference-engineering)**: Philip Kiely (Baseten). A 256-page book on LLM inference engineering, with a free PDF on the site.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/rasbt/LLMs-from-scratch"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)**: Sebastian Raschka. Free code repository behind the book. Also: [book](https://www.manning.com/books/build-a-large-language-model-from-scratch) (paid).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://arxiv.org/abs/2501.09223"><img src="assets/reading-list/paper.svg" alt="Paper" width="240" height="72"></a>
</td>
<td valign="middle">

**[Foundations of Large Language Models](https://arxiv.org/abs/2501.09223)**: Tong Xiao and Jingbo Zhu. Free book-length introduction to LLM foundations and pretraining.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.manning.com/books/inference-engineering"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Inference Engineering (Manning)](https://www.manning.com/books/inference-engineering)**: Guglielmo Iozzia, Pere Martra, Vivek Kalyanarangan and Harshwardhan Fartale. A Manning eBook (ISBN 9781638358879, 187 pages, October 2026) that collects five chapters from other Manning books on speeding up and serving LLMs. The same eBook is offered free on the [Manning blog](https://blog.manning.com/free-ebook-inference-engineering).

</td>
</tr>
</table>

#### Published books (paid)

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://link.springer.com/book/10.1007/978-3-032-01402-3"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Agentic Design Patterns (paid)](https://link.springer.com/book/10.1007/978-3-032-01402-3)**: Antonio Gullí (Springer Nature, 2025). Hands-on guide to building agent systems, covering 21 design patterns. Also: [public table of contents and announcement](https://docs.google.com/document/d/1rsaK53T3Lg5KoGwvf8ukOUvbELRtH-V0LnOIFDxBryE/preview).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.oreilly.com/library/view/hands-on-llm-serving/9798341621480/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Hands-On LLM Serving and Optimization (paid)](https://www.oreilly.com/library/view/hands-on-llm-serving/9798341621480/)**: Chi Wang and Peiheng Hu (O'Reilly). Batching, KV cache, quantization, distributed serving and cost.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[LLM Engineer's Handbook (paid)](https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079/)**: Paul Iusztin and Maxime Labonne (Packt). Building, fine-tuning, aligning and deploying LLM systems. Also: [code](https://github.com/PacktPublishing/LLM-Engineers-Handbook).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.oreilly.com/library/view/designing-large-language/9781098150495/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Designing Large Language Model Applications (paid)](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)**: Suhas Pai (O'Reilly). Datasets, Transformer variants, fine-tuning, RAG and agents for LLM applications. Also: [companion repo](https://github.com/piesauce/llm-playbooks).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://ai-agents-book.com/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[An Illustrated Guide to AI Agents (paid)](https://ai-agents-book.com/)**: Maarten Grootendorst and Jay Alammar (O'Reilly). Illustrated guide to agent architecture, reasoning, memory, tools and evaluation. Also: [O'Reilly page](https://www.oreilly.com/library/view/an-illustrated-guide/9798341662681/).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.llm-book.com/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Hands-On Large Language Models (paid)](https://www.llm-book.com/)**: Jay Alammar and Maarten Grootendorst (O'Reilly). Illustrated book covering representations, RAG, multimodal models and fine-tuning. Also: [O'Reilly page](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.oreilly.com/library/view/generative-ai-design/9798341622654/"><img src="assets/reading-list/book.svg" alt="Book" width="240" height="72"></a>
</td>
<td valign="middle">

**[Generative AI Design Patterns (paid)](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)**: Valliappa Lakshmanan and Hannes Hapke (O'Reilly). Patterns for designing generative AI and LLM applications.

</td>
</tr>
</table>

### Tools and Libraries

#### Evaluation tools

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/EleutherAI/lm-evaluation-harness"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)**: EleutherAI. Standard open harness for few-shot and generation evals.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/harbor-framework/harbor"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Harbor](https://github.com/harbor-framework/harbor)**: Harbor / Laude Institute. Framework behind Terminal-Bench and related agent evaluations. Also: [Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/harbor-framework/terminal-bench-1"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Terminal-Bench 1](https://github.com/harbor-framework/terminal-bench-1)**: Harbor / Laude Institute. Benchmark for agents working in a terminal. Also: [Terminal-Bench 2](https://github.com/harbor-framework/terminal-bench-2).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA-NeMo/Skills"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[NVIDIA NeMo Skills](https://github.com/NVIDIA-NeMo/Skills)**: NVIDIA. Toolkit for LLM skill training and evaluation, including tool-calling evals. Also: [evaluation docs](https://nvidia-nemo.github.io/Skills/evaluation).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA-NeMo/Evaluator"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[NeMo Evaluator](https://github.com/NVIDIA-NeMo/Evaluator)**: NVIDIA. Open library for scalable, reproducible model and benchmark evaluation. The repository is in maintenance mode and is scheduled to be archived on 30 December 2026.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA/AutoFA"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[AutoFA: Towards Targeted AI Improvement](https://github.com/NVIDIA/AutoFA)**: NVIDIA. Automated failure analysis of eval runs. Also: [blog](https://huggingface.co/blog/nvidia/autofa).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/modelscope/evalscope"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[EvalScope](https://github.com/modelscope/evalscope)**: ModelScope. Open framework for evaluating LLMs, VLMs and related models, including performance benchmarks. Also: [extended benchmarks docs](https://evalscope.readthedocs.io/en/latest/third_party/index.html).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/confident-ai/deepeval"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[DeepEval](https://github.com/confident-ai/deepeval)**: Confident AI. Open LLM evaluation framework, often described as pytest for LLMs.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA-NeMo/eval-author"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[eval-author](https://github.com/NVIDIA-NeMo/eval-author)**: NVIDIA. Research-preview skills that help a coding assistant write evals for custom agents, review existing suites and find coverage gaps. Works with NeMo Gym and Harbor.

</td>
</tr>
</table>

#### Training and post-training

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA/Megatron-LM"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Megatron-LM](https://github.com/NVIDIA/Megatron-LM)**: NVIDIA. Framework for training transformer models at scale, including distributed MoE training. Also: [MoE token dispatcher](https://github.com/NVIDIA/Megatron-LM/blob/d6316eb45bf1bfbb6f1f848c0b56e55166564d80/megatron/core/transformer/moe/token_dispatcher.py#L652-L657).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA/TransformerEngine"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[TransformerEngine](https://github.com/NVIDIA/TransformerEngine)**: NVIDIA. Library for faster Transformer layers with FP8, MXFP8 and NVFP4 on NVIDIA GPUs, for PyTorch and JAX.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/deepseek-ai/DeepEP"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[DeepEP](https://github.com/deepseek-ai/DeepEP)**: DeepSeek. Expert-parallel communication library for large MoE training and inference.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/verl-project/verl"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[verl](https://github.com/verl-project/verl)**: verl-project. Open RL post-training framework (HybridFlow) for LLMs.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Model-Optimizer examples/gpt-oss](https://github.com/NVIDIA/Model-Optimizer/tree/main/examples/gpt-oss)**: NVIDIA. Quantization-aware training recipes for gpt-oss in MXFP4, plus conversion for TensorRT-LLM, vLLM and SGLang.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/docs/accelerate/en/index"><img src="assets/reading-list/documentation.svg" alt="Documentation" width="240" height="72"></a>
</td>
<td valign="middle">

**[Accelerate documentation](https://huggingface.co/docs/accelerate/en/index)**: Hugging Face. Official docs for PyTorch training across devices with mixed precision, FSDP and DeepSpeed.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://docs.pytorch.org/tutorials/beginner/dist_overview.html"><img src="assets/reading-list/documentation.svg" alt="Documentation" width="240" height="72"></a>
</td>
<td valign="middle">

**[PyTorch Distributed Overview](https://docs.pytorch.org/tutorials/beginner/dist_overview.html)**: PyTorch. Map of PyTorch's distributed APIs (DDP, FSDP, tensor parallel and pipeline parallel).

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA-NeMo/Megatron-Bridge"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Megatron-Bridge](https://github.com/NVIDIA-NeMo/Megatron-Bridge)**: NVIDIA. Training library for Megatron-based models with bidirectional conversion to and from Hugging Face. The repository is in maintenance mode and is scheduled to become a public archive on 21 December 2026.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://github.com/NVIDIA-NeMo/Automodel"><img src="assets/reading-list/repository.svg" alt="Repository or tool" width="240" height="72"></a>
</td>
<td valign="middle">

**[Automodel](https://github.com/NVIDIA-NeMo/Automodel)**: NVIDIA. PyTorch-distributed training library for LLMs and VLMs with first-class Hugging Face support.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/blog/torch-profiler"><img src="assets/reading-list/other.svg" alt="Article or resource" width="240" height="72"></a>
</td>
<td valign="middle">

**[Profiling in PyTorch (Part 1): A Beginner's Guide to torch.profiler](https://huggingface.co/blog/torch-profiler)**: Aritra Roy Gosthipaty, Sayak Paul, Sergio Paniego, Remi Ouazan Reboul and Pedro Cuenca (Hugging Face). Introduction to torch.profiler for finding training and inference bottlenecks.

</td>
</tr>
</table>

#### Data and templates

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/docs/datasets/en/index"><img src="assets/reading-list/documentation.svg" alt="Documentation" width="240" height="72"></a>
</td>
<td valign="middle">

**[Datasets documentation](https://huggingface.co/docs/datasets/en/index)**: Hugging Face. Official docs for loading, processing and streaming datasets.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://huggingface.co/docs/transformers/en/chat_templating"><img src="assets/reading-list/documentation.svg" alt="Documentation" width="240" height="72"></a>
</td>
<td valign="middle">

**[Chat templates](https://huggingface.co/docs/transformers/en/chat_templating)**: Hugging Face. How Transformers turns chat messages into model-specific token sequences.

</td>
</tr>
</table>

### Channels and Newsletters

<table>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://departmentofevals.substack.com/about"><img src="assets/reading-list/channel.svg" alt="Newsletter or channel" width="240" height="72"></a>
</td>
<td valign="middle">

**[Department of Evals](https://departmentofevals.substack.com/about)**: The Evals team at Braintrust. Substack on whether an AI system is good for its users, covering eval methodology and experiments that flopped.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/@mesanu1/videos"><img src="assets/reading-list/channel.svg" alt="Newsletter or channel" width="240" height="72"></a>
</td>
<td valign="middle">

**[mesanu](https://www.youtube.com/@mesanu1/videos)**: mesanu. YouTube channel with careful step-by-step visual explanations.

</td>
</tr>
<tr>
<td width="240" align="center" valign="middle">
<a href="https://www.youtube.com/@hu-po/streams"><img src="assets/reading-list/channel.svg" alt="Newsletter or channel" width="240" height="72"></a>
</td>
<td valign="middle">

**[hu-po](https://www.youtube.com/@hu-po/streams)**: hu-po. Livestreams on ML papers, coding and research, with a public Discord and GitHub.

</td>
</tr>
</table>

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
