# Models 04 — Code and Coding-Agent Models

Part of [Resources for Models](resources-for-models.md).

For a coding agent you can run on one 24 GB GPU, start with Qwen3.6-27B or Devstral Small 2. On a server, DeepSeek V4 / V4.1 Flash is the strongest permissively licensed option. For IDE tab-autocomplete (fill-in-the-middle), a small base model like Qwen2.5-Coder-7B is still the usual pick.

| Model | Maker | Size (total / active) | Context | License | Notes |
| --- | --- | --- | --- | --- | --- |
| [DeepSeek V4 Pro / V4.1 Flash](https://huggingface.co/deepseek-ai) | DeepSeek | 1.6T / 49B; 284B / 13B | 1M | MIT | V4 Pro ≈80.6% SWE-bench Verified; Flash is the value pick for agents |
| Kimi K3 / K2.7-Code | Moonshot AI | ≈2.8T MoE | ≈1M | Custom | Top Terminal-Bench scores; custom terms |
| GLM-5.3 | Z.ai | Large MoE | ≈1M | MIT (check card) | Long-horizon agentic coding |
| [Qwen3-Coder-480B-A35B / 30B-A3B](https://huggingface.co/Qwen) | Alibaba | 480B / 35B; 30B / 3B | 256K (to 1M) | Apache-2.0 | Dedicated agentic coding models; the 30B-A3B is fast on a single GPU |
| [Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B) / Qwen3.8-27B | Alibaba | 27B dense | 262K | Apache-2.0 | Best single-GPU coding models in 2026 |
| [Devstral 2 / Devstral Small 2](https://huggingface.co/mistralai) | Mistral AI | 123B; 24B | 256K | 123B: modified MIT (revenue cap ≈$20M/month); 24B: Apache-2.0 | Small 2 ≈68% SWE-bench Verified; fits a 4090 or 32 GB Mac |
| [Mistral Small 4](https://huggingface.co/mistralai) | Mistral AI | 119B / ≈6B | 262K | Apache-2.0 | Includes Devstral-style agentic coding in a general model |
| [gpt-oss-120b / 20b](https://huggingface.co/openai) | OpenAI | 117B / 5.1B; 21B / 3.6B | 128K | Apache-2.0 | Good reasoning + tool use for scripts and analysis |
| [Qwen2.5-Coder-7B (base)](https://huggingface.co/Qwen/Qwen2.5-Coder-7B) | Alibaba | 7B | 128K | Apache-2.0 | Fill-in-the-middle autocomplete in VS Code (Continue, Tabby) |
| [StarCoder2](https://huggingface.co/bigcode) | BigCode | 3B, 7B, 15B | 16K | BigCode OpenRAIL-M | Fully open training data (The Stack v2); good for research |
| Codestral | Mistral AI | 22B | 32K | Mistral Non-Production License | Personal / research only, not for work use |

## Tools that use these models

| Tool | What it is |
| --- | --- |
| [OpenHands](https://github.com/All-Hands-AI/OpenHands) | Open-source autonomous coding agent (works with any OpenAI-compatible endpoint) |
| Mistral Vibe CLI | Mistral's terminal coding agent (Apache-2.0), released with Devstral 2 |
| [Continue](https://github.com/continuedev/continue) | VS Code / JetBrains assistant with local models via Ollama |
| [Aider](https://github.com/Aider-AI/aider) | Pair-programming in the terminal with git commits |

Check the coding leaderboards (SWE-bench Verified, Terminal-Bench, LiveCodeBench) for the latest numbers; vendor-reported scores are usually higher than independent ones.

Sources: [Best open-weight LLMs for coding 2026 (Hashnode)](https://hashnode.com/blog/best-open-weight-llms), [DeepSeek V4 vs Qwen3-Coder vs Devstral 2 (Tech Insider)](https://tech-insider.org/ca/?p=1538), [Devstral 2 review](https://localaimaster.com/models/devstral), [Best local LLM for coding](https://bestllmfor.com/guide/meilleur-llm-local-pour-coder-2026-devstral-qwen3-coder/).

---

<div align="center">

**Author / Gresa Hisa**

</div>
