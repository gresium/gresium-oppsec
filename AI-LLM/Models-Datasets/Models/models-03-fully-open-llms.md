# Models 03 — Fully Open LLMs (Weights + Data + Code)

Part of [Resources for Models](resources-for-models.md).

"Open weights" only means you can download the model. "Fully open" means the training data, training code and intermediate checkpoints are public too, so you can study, reproduce or continue training it. If you want to learn how LLMs are actually built, start here, not with the bigger open-weight models.

| Model | Maker | Sizes | What's open | License | Why use it |
| --- | --- | --- | --- | --- | --- |
| [OLMo 3 / 3.1](https://huggingface.co/allenai) | Ai2 | 7B, 32B (Base, Instruct, Think, RL-Zero) | Weights, Dolma 3 pretraining data, Dolci post-training data, code, every stage's checkpoints, training logs | Apache-2.0 | Most complete open "model flow"; OlmoTrace links outputs back to training data |
| [Apertus 1.5](https://huggingface.co/swiss-ai) | Swiss AI Initiative (EPFL, ETH Zurich, CSCS) | 8B, 70B | Weights, data pipeline, training code, documentation; trained on ≈15T tokens on the Alps supercomputer | Apache-2.0 | Swiss, 1,000+ languages incl. Swiss German; built with EU AI Act and Swiss data law in mind |
| [SmolLM3](https://huggingface.co/HuggingFaceTB) | Hugging Face | 3B (plus SmolLM2 135M–1.7B) | Weights, full data mixture and training recipe | Apache-2.0 | Small enough to fine-tune or even retrain parts on one GPU |
| [Nemotron 3 / 3.5](https://huggingface.co/nvidia) | NVIDIA | Nano to Ultra | Weights plus 10T+ pretraining tokens, ≈50M post-training samples, ≈2M RL tasks, RL environments | NVIDIA open license / OpenMDW | Biggest open data release from a large company; commercially usable |
| [K2 (LLM360 / IFM)](https://huggingface.co/LLM360) | MBZUAI Institute of Foundation Models | 65B (K2 Diamond) and newer K2 releases | Weights, data, code, checkpoints; K2 Horizon pretraining data (13T tokens) released Oct 2026 | Apache-2.0 (check each) | Large fully reproducible model |
| [Comma v0.1](https://huggingface.co/common-pile) | EleutherAI and partners | 7B (trained on 1T and 2T tokens) | Weights, the Common Pile training data (openly licensed text only), code | Apache-2.0 | Proof that a model can be trained only on openly licensed data |
| [Pythia](https://github.com/EleutherAI/pythia) | EleutherAI | 70M–12B, 154 checkpoints each | Weights at every checkpoint, data order, code | Apache-2.0 | Classic for research on how models learn over training (interpretability) |

## Learn by training your own

| Project | What you get |
| --- | --- |
| [nanoGPT](https://github.com/karpathy/nanoGPT) | Minimal GPT training code; train a small model on one GPU in hours |
| [nanochat](https://github.com/karpathy/nanochat) | End-to-end small ChatGPT-style pipeline (tokenizer, pretraining, SFT, RL, chat UI) on a rented GPU node |
| [OLMo-core](https://github.com/allenai/OLMo-core) and [Open Instruct](https://github.com/allenai/open-instruct) | Ai2's real pretraining and post-training code |
| [datatrove](https://github.com/huggingface/datatrove) | The data-processing library behind FineWeb |

Pair these with the datasets in "Resources for Datasets" (FineWeb-Edu, Dolma 3, Tulu 3 / Dolci) to train end to end.

Sources: [OLMo 3 technical report](https://arxiv.org/pdf/2512.13961), [Apertus 1.5 (CSCS)](https://www.cscs.ch/science/computer-science-hpc/2026/apertus-15-building-the-next-generation-of-open-ai-infrastructure), [Apertus (Wikipedia)](https://en.wikipedia.org/wiki/Apertus_(LLM)), [NVIDIA Nemotron LLM info](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/llm-info/), [K2 Horizon data release (IFM)](https://x.com/IFM_AI/status/2113677853355295200), [Common Pile paper](https://arxiv.org/abs/2506.05209).

---

<div align="center">

**Author | Gresa Hisa**

</div>
