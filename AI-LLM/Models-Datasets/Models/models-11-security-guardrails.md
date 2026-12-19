# Models 11 — Cybersecurity Models and Guardrails

Part of [Resources for Models](resources-for-models.md).

For security-specific language tasks (threat intel, CWE mapping, log and alert triage), Cisco's Foundation-Sec-8B family is the main open option and runs on one GPU. For filtering what goes into and out of your own LLM app, Qwen3Guard had the best recall in independent 2026 tests, and Llama Prompt Guard 2 is small enough to screen every request for prompt injection.

## Security-specialised LLMs

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Foundation-Sec-8B](https://huggingface.co/fdtn-ai/Foundation-Sec-8B) | Cisco Foundation AI | 8B | Apache-2.0 | Llama 3.1 8B with continued pretraining on a cybersecurity corpus; matches much larger models on some security tasks |
| Foundation-Sec-8B-Instruct | Cisco Foundation AI | 8B | Apache-2.0 | Chat version for security Q&A and analysis |
| [Foundation-Sec-8B-Reasoning](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning) | Cisco Foundation AI | 8B | Check card | Released Jan 2026; first open reasoning model for security (SFT + RLVR) |
| [Primus models](https://huggingface.co/trendmicro-ailab) | Trend Micro | 8B (Llama-based) | Check card | Trained on the Primus security datasets (pretraining, instruct, reasoning) |
| RedSage | Academic | Small | Check card | Open, locally deployable cybersecurity assistant evaluated on CTIBench, CyberMetric, SECURE |

Evaluate them with CTIBench, CyberMetric and Cybench (see the benchmarks section of "Resources for Datasets").

## Guardrail and safety classifiers

Recall and F1 below are from an independent benchmark of 14 open guard models (79K samples, 8 NIST risk categories, ICLR 2026 workshop), as compiled by Presenc. Higher recall = fewer harmful messages missed.

| Model | Maker | Size | Recall | F1 | License | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen3Guard](https://huggingface.co/Qwen) | Alibaba | 0.6B, 4B, 8B | 0.840 (4B) | 0.756 | Apache-2.0 | Safe / controversial / unsafe labels; Stream version checks text as it is generated |
| Nemotron Safety Guard 8B v3 | NVIDIA | 8B | 0.773 | 0.761 | Check card | Strong balance of recall and precision |
| [Granite Guardian](https://huggingface.co/ibm-granite) | IBM | 2B–8B | 0.688 (3.3) | 0.726 | Apache-2.0 | Also checks RAG answers for hallucination / groundedness |
| ShieldGemma | Google | 2B+ | 0.455 | 0.586 | Gemma Terms of Use | ShieldGemma 2 classifies images only |
| [Llama Guard 4](https://huggingface.co/meta-llama) | Meta | 12B | 0.333 | 0.468 | Llama 4 license | Multimodal; conservative (few false alarms, many misses) |
| [gpt-oss-safeguard](https://huggingface.co/openai) | OpenAI | 20B, 120B | 0.249 (20B) | 0.380 | Apache-2.0 | You write the policy as text at inference time; scores depend heavily on that policy |
| Shieldstral 1.0 | Mistral AI | — | — | — | Apache-2.0 | Custom policy as text; newer than the test above |
| [Llama Prompt Guard 2](https://huggingface.co/meta-llama) | Meta | 22M, 86M | — | — | Llama license | Detects prompt injection and jailbreaks, not harmful content; runs on CPU |

Use two layers in practice: a tiny prompt-injection filter on every input, plus a content classifier on inputs and outputs. Test both with your own attack prompts, since rankings change with the dataset.

Sources: [Foundation-Sec-8B-Reasoning paper](https://arxiv.org/html/2601.21051v1), [Foundation-Sec-8B paper](https://huggingface.co/papers/2504.21039), [Cisco Foundation-sec (SC World)](https://www.scworld.com/brief/cisco-meta-push-open-source-ai-for-cybersecurity), [Benchmarking open-source guard models (arXiv)](https://arxiv.org/abs/2605.28830), [Best open-weight guardrail models 2026 (Presenc)](https://presenc.ai/research/best-open-weight-guardrail-and-safety-models-2026), [Qwen3Guard report](https://arxiv.org/abs/2510.14276v1).

---

<div align="center">

**Author / Gresa Hisa**

</div>
