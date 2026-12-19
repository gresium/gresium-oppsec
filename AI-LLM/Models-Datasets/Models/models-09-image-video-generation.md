# Models 09 — Image and Video Generation Models

Part of [Resources for Models](resources-for-models.md).

For anything commercial, use a checkpoint that is Apache-2.0 or MIT: Qwen-Image (best text inside images), Z-Image, FLUX.2 klein-4B, HiDream-O1 and Wan 2.2 for video. The best-known names (FLUX.2 dev, newer Wan versions) are either non-commercial or API-only, and licenses differ between checkpoints of the same family.

## Image generation and editing

| Model | Maker | Size | License | Commercial self-hosting | Notes |
| --- | --- | --- | --- | --- | --- |
| [Qwen-Image / Qwen-Image-Edit](https://huggingface.co/Qwen) | Alibaba | 20B | Apache-2.0 | Yes | Best multilingual text rendering; open line runs through the 2511 / 2512 releases; check whether newer 2.0 weights are released |
| Z-Image / Z-Image-Turbo | Alibaba (Tongyi) | Mid-size | Apache-2.0 | Yes | Fast, good photorealism; smaller ecosystem |
| [FLUX.2 [klein] 4B](https://huggingface.co/black-forest-labs) | Black Forest Labs | 4B | Apache-2.0 | Yes | The permissive FLUX.2 checkpoint |
| [FLUX.1 [schnell]](https://huggingface.co/black-forest-labs/FLUX.1-schnell) | Black Forest Labs | 12B | Apache-2.0 | Yes | Fast 1–4 step generation; huge LoRA ecosystem |
| HiDream-O1 | HiDream | 8B | MIT | Yes | Released May 2026; ranked near the top of open entries on the Artificial Analysis image arena |
| Sana | NVIDIA | 0.6B–4.8B | Check card | Check | Sharp images on an 8 GB GPU |
| [Stable Diffusion 3.5 Large / Medium](https://huggingface.co/stabilityai) | Stability AI | 8B / 2.5B | Stability Community License | Free under $1M yearly revenue | Biggest fine-tuning and tooling ecosystem |
| HunyuanImage 3.0 | Tencent | 80B | Tencent Hunyuan Community License | Check (territory limits) | Largest open image model; needs data-centre GPUs |
| FLUX.2 [dev] / [klein] 9B | Black Forest Labs | 32B / 9B | FLUX Non-Commercial | No (paid licence from BFL) | Top quality and editing; outputs may be used, the model may not be deployed commercially |

## Video generation

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Wan 2.2](https://huggingface.co/Wan-AI) | Alibaba | 5B and 14B (MoE) | Apache-2.0 | Text-to-video and image-to-video; 5B runs on ≈8 GB; Wan 2.5 and later are API-only |
| [LTX-Video](https://huggingface.co/Lightricks) | Lightricks | 2B–13B | LTX open-weights license (check card) | Fastest open video model |
| [HunyuanVideo](https://huggingface.co/tencent) | Tencent | 8B–13B | Tencent Hunyuan Community License | High quality; check territory terms |
| [Mochi 1](https://huggingface.co/genmo) | Genmo | 10B | Apache-2.0 | Older but permissive |

## Tools

| Tool | What it does |
| --- | --- |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | Node-based UI that supports nearly every image and video model |
| [diffusers](https://github.com/huggingface/diffusers) | Python library for running and fine-tuning diffusion models |

Do not generate images of real people without consent, and check the license line by line before you put any of these in a paid product.

Sources: [Open-source image model license matrix, Aug 2026 (InVideo)](https://invideo.io/blog/open-source-image-models-licenses/), [Best open-source image generation models 2026 (Thunder Compute)](https://thundercompute.com/blog/best-open-source-image-generation-models), [Local image generation (PromptQuorum)](https://www.promptquorum.com/power-local-llm/local-ai-image-generation-vs-cloud), [Top open-source image generators (Second Talent)](https://www.secondtalent.com/resources/top-open-source-ai-image-generators/).

---

<div align="center">

**Author / Gresa Hisa**

</div>
