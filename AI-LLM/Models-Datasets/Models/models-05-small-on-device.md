# Models 05 — Small and On-Device Models (under ≈10B)

Part of [Resources for Models](resources-for-models.md).

Gemma 4 E2B / E4B and the Qwen3.5 small series are the strongest small models of 2026, and both handle images (Gemma 4 small models also audio). These run on a phone, a Raspberry Pi-class board or a normal laptop, and they are the cheapest models to fine-tune for one specific job.

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Gemma 4 E2B / E4B](https://huggingface.co/google) | Google DeepMind | ≈2.3B / ≈4.5B effective (≈5B / ≈8B total) | Apache-2.0 | Text, image and audio input; 128K context; ≈5 GB RAM at 4-bit |
| [Qwen3.5 0.8B / 2B / 4B / 9B](https://huggingface.co/Qwen) | Alibaba | 0.8B–9B | Apache-2.0 | Released Mar 2026; multimodal; 200+ languages; 9B is the strongest reasoner under 10B |
| [Qwen3 0.6B / 1.7B / 4B / 8B](https://huggingface.co/Qwen) | Alibaba | 0.6B–8B | Apache-2.0 | Huge fine-tuning ecosystem; 0.6B runs where almost nothing else fits |
| [Phi-4-mini / Phi-4-mini-flash-reasoning](https://huggingface.co/microsoft) | Microsoft | 3.8B | MIT | 128K context; strong math and reasoning for its size |
| [Granite 4.x](https://huggingface.co/ibm-granite) | IBM | Up to ≈8B | Apache-2.0 | Business-friendly, good at tool calling and RAG |
| [SmolLM3 / SmolLM2](https://huggingface.co/HuggingFaceTB) | Hugging Face | 3B; 135M–1.7B | Apache-2.0 | Fully open; 135M/360M run in a browser or on microcontroller-class hardware |
| [Apertus 1.5 8B](https://huggingface.co/swiss-ai) | Swiss AI Initiative | 8B | Apache-2.0 | Best small option for Swiss German and Romansh |
| [MiniCPM5 1B / 2B](https://huggingface.co/openbmb) | OpenBMB | 1B, 2B | Check card | Released Aug–Sep 2026 with open agent SFT data |
| [LFM2](https://huggingface.co/LiquidAI) | Liquid AI | ≈0.35B–2.6B | LFM Open License (check revenue terms) | Hybrid architecture built for fast on-device inference |
| [Gemma 3n E2B](https://huggingface.co/google) | Google DeepMind | ≈2B effective | Gemma Terms of Use | Older mobile-first model; Gemma 4 E2B replaces it for new work |

## Runtimes for small models

| Where it runs | Use |
| --- | --- |
| Laptop / desktop | [Ollama](https://ollama.com), [LM Studio](https://lmstudio.ai), [llama.cpp](https://github.com/ggml-org/llama.cpp) |
| Apple Silicon | [MLX](https://github.com/ml-explore/mlx) / `mlx-lm` |
| Browser | [Transformers.js](https://github.com/huggingface/transformers.js), [WebLLM](https://github.com/mlc-ai/web-llm) |
| Phone / embedded | [ExecuTorch](https://github.com/pytorch/executorch), [MLC LLM](https://github.com/mlc-ai/mlc-llm), llama.cpp on Android / Raspberry Pi |

A fine-tuned 1–4B model often beats a 70B general model on one narrow task (classification, extraction, a fixed format). Fine-tune with [Unsloth](https://github.com/unslothai/unsloth) on a free Colab or Kaggle GPU.

Sources: [Small language models guide (BentoML)](https://bentoml.com/blog/the-best-open-source-small-language-models), [Small LLMs for local deployment (Ertas)](https://www.ertas.ai/best/best-small-llm-for-local-deployment), [Small models under 10B (Labellerr)](https://www.labellerr.com/blog/best-small-language-models-under-10b-parameters/), [SLM business guide (Digital Applied)](https://www.digitalapplied.com/blog/small-language-models-business-guide-gemma-phi-qwen).

---

<div align="center">

**Author / Gresa Hisa**

</div>
