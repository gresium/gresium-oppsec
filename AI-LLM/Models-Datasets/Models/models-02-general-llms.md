# Models 02 — General Open-Weight LLMs (Chat, Reasoning, Agents)

Part of [Resources for Models](resources-for-models.md).

The strongest open-weight models right now are Kimi K3, DeepSeek V4 / V4.1, GLM-5.x, Qwen3.x and MiniMax M3, but they need multi-GPU servers. For one GPU or a laptop, the practical picks are Qwen3.6 / 3.8 27B, Gemma 4 and gpt-oss. Most current models have a "thinking" (reasoning) mode you can switch on or off.

## Frontier-scale open weights (multi-GPU servers)

| Model | Maker | Size (total / active) | Context | License | Notes |
| --- | --- | --- | --- | --- | --- |
| Kimi K3 | Moonshot AI | ≈2.8T MoE | ≈1M | Kimi K3 License (custom) | Leads several open-weight rankings in Nov 2026; strong for long-running agents |
| [DeepSeek V4 Pro / V4 Flash](https://huggingface.co/deepseek-ai) | DeepSeek | 1.6T / 49B and 284B / 13B | 1M | MIT | Released 24 Apr 2026; V4.1 Flash (Oct 2026 snapshot) is a top value pick for coding and agents |
| GLM-5.2 / GLM-5.3 (+ Flash) | Z.ai (Zhipu) | Large MoE | ≈1M | MIT (check card) | Ranked #1 open-weight on Artificial Analysis at points in 2026; long-horizon agentic coding |
| [Qwen3.5-397B-A17B](https://huggingface.co/Qwen) | Alibaba | 397B / 17B | 262K | Apache-2.0 | Open flagship from Feb 2026; very multilingual |
| MiniMax M3 | MiniMax | Large MoE | Long | Check card | Multimodal agent model |
| MiMo-V2.6-Pro | Xiaomi | Large MoE | Long | MIT | Newer permissive entry near the top of rankings |
| [Mistral Small 4](https://huggingface.co/mistralai) | Mistral AI (France) | 119B / ≈6B | 262K | Apache-2.0 | Released 16 Mar 2026; one model for chat, reasoning, vision and coding; needs ≈4× H100 |
| [Nemotron 3 / 3.5 (Super, Ultra)](https://huggingface.co/nvidia) | NVIDIA | Hybrid Mamba-Transformer MoE | Up to 1M | NVIDIA open license / OpenMDW | Comes with most of its training data open |
| [Llama 4 Scout / Maverick](https://huggingface.co/meta-llama) | Meta | 109B / 17B and 400B / 17B | 10M / 1M | Llama 4 Community License | From Apr 2025; Meta's newer frontier models are mostly closed |

## Single-GPU and workstation models

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B) | Alibaba | 27B dense | Apache-2.0 | Released Apr 2026; strong coding, multimodal, 262K context; fits a 24 GB GPU at 4-bit |
| [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | Alibaba | 35B / 3B MoE | Apache-2.0 | Very fast for its quality because only 3B is active |
| Qwen3.8-27B | Alibaba | 27B dense | Apache-2.0 | Newest Qwen dense model; some larger Qwen3.8 checkpoints use a custom license |
| [Gemma 4 31B / 26B MoE](https://huggingface.co/google) | Google DeepMind | 31B dense; 26B with ≈4B active | Apache-2.0 | Released 2 Apr 2026; first Gemma under Apache-2.0; multimodal; 140+ languages |
| [gpt-oss-120b / gpt-oss-20b](https://huggingface.co/openai) | OpenAI | 117B / 5.1B and 21B / 3.6B | Apache-2.0 | Reasoning models; 120b fits one 80 GB GPU, 20b fits 16 GB |
| [Apertus 1.5 70B / 8B](https://huggingface.co/swiss-ai) | Swiss AI Initiative (EPFL, ETH Zurich, CSCS) | 70B and 8B dense | Apache-2.0 | Swiss, fully open (data + code); 1,000+ languages incl. Swiss German and Romansh; 1.5 released 24 Jul 2026 with a thinking mode |
| [OLMo 3.1 32B](https://huggingface.co/allenai) | Ai2 | 32B dense | Apache-2.0 | Fully open; best choice if you want to study how a model was trained (see file 03) |

## Pick by hardware

| Your hardware | Try first |
| --- | --- |
| Laptop, 16 GB RAM | Gemma 4 E4B, Qwen3.5-9B, Apertus 8B (all 4-bit) |
| Gaming GPU, 24 GB VRAM (RTX 3090/4090) | Qwen3.6-27B or Gemma 4 31B at 4-bit, gpt-oss-20b, Qwen3.6-35B-A3B |
| One 80 GB GPU | gpt-oss-120b, Qwen3.8-27B in full precision |
| Multi-GPU server | DeepSeek V4 Flash, GLM-5.3-Flash, Mistral Small 4, Qwen3.5-397B |
| No GPU at all | Use the hosted API of the same open model (DeepSeek, Qwen, Mistral) or a free [build.nvidia.com](https://build.nvidia.com) endpoint |

Rankings in this space change every few weeks. Re-check [Artificial Analysis](https://artificialanalysis.ai) (open-weights filter) before committing to one.

Sources: [Best open-source LLMs Nov 2026 (geotoolbox)](https://geotoolbox.ai/blog/best-open-source-llms), [Open-weight LLMs for enterprise (sysart)](https://sysart.consulting/insights/best-open-weight-llms-2026/), [DeepSeek V4 (Lambda)](https://lambda.ai/blog/deepseek-v4-the-most-expected-open-source-model), [Qwen3.6 open release](https://docs.apiyi.com/en/news/qwen-3-6-opensource-launch), [Gemma 4 (SiliconANGLE)](https://siliconangle.com/?p=737125), [Mistral Small 4 (llm-stats)](https://llm-stats.com/models/mistral-small-latest), [Apertus 1.5 (CSCS)](https://www.cscs.ch/science/computer-science-hpc/2026/apertus-15-building-the-next-generation-of-open-ai-infrastructure).

---

<div align="center">

**Author | Gresa Hisa**

</div>
