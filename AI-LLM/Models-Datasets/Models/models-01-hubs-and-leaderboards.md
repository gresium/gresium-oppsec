# Models 01 — Where to Find Models and How to Choose

Part of [Resources for Models](resources-for-models.md).

Download almost everything from Hugging Face, run it locally with Ollama or llama.cpp, and pick between candidates with Artificial Analysis and LMArena, then test on your own data. Hugging Face's old Open LLM Leaderboard is archived, so ignore guides that still quote its scores.

## Where to download models

| Source | Best for | Notes |
| --- | --- | --- |
| [Hugging Face Models](https://huggingface.co/models) | Almost every open model: LLMs, vision, speech, embeddings, diffusion | Filter by task, license, size, library. Official orgs: `Qwen`, `deepseek-ai`, `google`, `mistralai`, `nvidia`, `allenai`, `swiss-ai`, `meta-llama` |
| [ModelScope](https://modelscope.cn/models) | Chinese labs (Qwen, DeepSeek, GLM, Kimi) | Same weights as Hugging Face, often faster mirrors for these orgs |
| [Ollama library](https://ollama.com/library) | Running quantized models locally with one command | `ollama run gemma4` style; good default for a laptop |
| [LM Studio](https://lmstudio.ai) | Desktop app to browse, download and chat with GGUF / MLX models | Easiest GUI for testing models locally |
| [Kaggle Models](https://www.kaggle.com/models) | Gemma and former TensorFlow Hub models | Free notebooks with GPUs to try them |
| [NVIDIA NGC](https://catalog.ngc.nvidia.com) and [build.nvidia.com](https://build.nvidia.com) | NVIDIA-optimized models and containers (NIM) | Free hosted endpoints to try models before self-hosting |
| Quantized repos on Hugging Face (`unsloth`, `bartowski`, `mlx-community`) | Ready-made GGUF / AWQ / MLX versions of popular models | Saves you quantizing yourself; check they match the official release |
| [timm on Hugging Face](https://huggingface.co/timm) | Image backbones (ViT, ConvNeXt, EfficientNet, DINO, SigLIP) | One-line loading for computer vision |

## Leaderboards for choosing

| Leaderboard | What it measures | Use it for |
| --- | --- | --- |
| [Artificial Analysis](https://artificialanalysis.ai) | Intelligence Index (composite of 10 evals), speed, price; has an open-weights filter | First screen for LLMs |
| [LMArena](https://lmarena.ai) | Human preference votes (Elo), with style-controlled and category views | How a chat model "feels" to users |
| [paperswithcode.co](https://paperswithcode.co) | State of the art per task, linked to papers and code | Non-LLM tasks (detection, ASR, forecasting) |
| [SWE-bench](https://www.swebench.com) | Fixing real GitHub issues | Coding models and agents |
| [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) | Embedding quality across retrieval, clustering, classification | Embedding models (see file 06) |
| [Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard) | Word error rate and speed on 8+ English test sets | Speech recognition (see file 08) |
| [GIFT-Eval](https://huggingface.co/spaces/Salesforce/GIFT-Eval) | Zero-shot forecasting accuracy | Time series models (see file 10) |
| [Roboflow Playground](https://playground.roboflow.com) | Side-by-side vision model comparisons | Detection and segmentation (see file 07) |

Leaderboards disagree with each other and some models are tuned for them. Always run 20–50 of your own real prompts or samples before choosing.

## Tools to run and fine-tune

| Tool | What it does |
| --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Fast CPU/GPU inference for GGUF models; base of Ollama and LM Studio |
| [Ollama](https://ollama.com) | Simple local model server with an OpenAI-compatible API |
| [vLLM](https://github.com/vllm-project/vllm) / [SGLang](https://github.com/sgl-project/sglang) | High-throughput GPU serving for production |
| [MLX](https://github.com/ml-explore/mlx) | Running and fine-tuning on Apple Silicon Macs |
| [Transformers](https://github.com/huggingface/transformers) | Standard Python library to load almost any model |
| [Unsloth](https://github.com/unslothai/unsloth) / [TRL](https://github.com/huggingface/trl) | Fine-tuning (LoRA / QLoRA, SFT, DPO, GRPO) on one GPU |

## Memory rule of thumb

Memory needed ≈ parameters × bytes per parameter, plus 10–30% for context (KV cache).

| Precision | Bytes per parameter | 8B model | 27B model | 70B model |
| --- | --- | --- | --- | --- |
| FP16 / BF16 | 2 | ≈16 GB | ≈54 GB | ≈140 GB |
| 8-bit | 1 | ≈8 GB | ≈27 GB | ≈70 GB |
| 4-bit (Q4) | ≈0.55 | ≈5 GB | ≈15 GB | ≈40 GB |

For Mixture-of-Experts (MoE) models like "35B-A3B": the **total** size (35B) decides how much memory you need, the **active** size (3B) decides how fast it runs.

## Licenses in one minute

- **Apache-2.0 / MIT:** use, modify and sell freely (keep the license file).
- **Custom "community" licenses** (Llama, Kimi, Gemma before v4, some Qwen checkpoints): usually commercial use is fine with conditions; read them.
- **Revenue-capped** (Devstral 2 123B, Timestral, Stability Community): free below a revenue threshold.
- **Non-commercial** (FLUX.2 dev, TimesFM 3.0, TabPFN-2.5, NV-Embed-v2, Moirai 2.0): research and personal use only.
- Licenses attach to the **checkpoint**, not the family. Two models with the same name can have different licenses.

Sources: [LLM leaderboards compared (Tech Insider)](https://tech-insider.org/llm-leaderboard-lmarena-vs-artificial-analysis-2026/), [Hugging Face leaderboards docs](https://huggingface.co/docs/leaderboards), [paperswithcode.co relaunch](https://reddit.sentinel-team.org/posts/1tmawv5/snapshots/2026-05-25T21%3A09%3A25.753394Z).

---

<div align="center">

**Author | Gresa Hisa**

</div>
