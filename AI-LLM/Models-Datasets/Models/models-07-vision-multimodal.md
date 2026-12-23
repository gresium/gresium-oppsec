# Models 07 — Vision and Multimodal Models

Part of [Resources for Models](resources-for-models.md).

For "chat about an image or document", most new general LLMs (Qwen3.5/3.6, Gemma 4, Mistral Small 4) are already multimodal. For classic vision tasks, use RF-DETR for real-time detection (Apache-2.0), SAM 3 for text-prompted segmentation, and DINOv3 or SigLIP 2 as a backbone. Watch licenses: YOLO is AGPL-3.0, and SAM 3 / DINOv3 use custom Meta terms.

## Vision-language models (image + text in, text out)

| Model | Maker | Sizes | License | Notes |
| --- | --- | --- | --- | --- |
| [Qwen3-VL](https://huggingface.co/Qwen) | Alibaba | 2B–235B (Instruct and Thinking) | Apache-2.0 | Strong OCR, documents, video, GUI agents |
| Qwen3.5 / Qwen3.6 | Alibaba | 0.8B–397B | Apache-2.0 | Natively multimodal general models |
| [Gemma 4](https://huggingface.co/google) | Google DeepMind | E2B–31B | Apache-2.0 | Images (and audio on small sizes) on a laptop or phone |
| [Mistral Small 4](https://huggingface.co/mistralai) | Mistral AI | 119B / ≈6B | Apache-2.0 | Includes the former Pixtral vision line |
| DeepSeek-V4-Flash-Vision-Exp | DeepSeek | 305B | MIT | Experimental vision version of V4 Flash, weights released 31 Aug 2026 |
| Nemotron 3.5 Super-VL | NVIDIA | Large | Permissive (check card) | Released Oct 2026 with open post-training data |
| [Molmo (Ai2)](https://huggingface.co/allenai) | Ai2 | 1B–72B | Apache-2.0 | Fully open incl. PixMo training data; good at pointing / counting |
| [SmolVLM2](https://huggingface.co/HuggingFaceTB) | Hugging Face | 256M–2.2B | Apache-2.0 | Tiny VLM for edge devices and video |

## Detection, segmentation and backbones

| Model | Maker | Task | License | Notes |
| --- | --- | --- | --- | --- |
| [RF-DETR](https://github.com/roboflow/rf-detr) | Roboflow | Real-time detection, segmentation, keypoints | Apache-2.0 (XL / 2XL under a separate license) | Best permissive real-time detector |
| [YOLO26](https://github.com/ultralytics/ultralytics) | Ultralytics | Detection, segmentation, pose, oriented boxes | AGPL-3.0 (enterprise license for closed products) | Huge ecosystem; AGPL means sharing your source if you ship it |
| [SAM 3](https://github.com/facebookresearch/sam3) | Meta | Text-prompted segmentation + video tracking | Custom SAM License | "Segment every shipping container" from a text prompt; great for auto-labelling |
| [SAM 2](https://github.com/facebookresearch/sam2) | Meta | Click/box-prompted segmentation, video | Apache-2.0 | Permissive alternative to SAM 3 |
| [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) | IDEA Research | Zero-shot boxes from text | Apache-2.0 | Detect classes you never trained on |
| [DINOv3](https://github.com/facebookresearch/dinov3) | Meta | Self-supervised image features | Custom DINOv3 License | Strongest general backbone for fine-tuning |
| [SigLIP 2](https://huggingface.co/google) | Google | Image–text embeddings, backbone | Apache-2.0 | Permissive CLIP successor |
| [OpenCLIP](https://github.com/mlfoundations/open_clip) | Community | Image–text embeddings | MIT | Image search, zero-shot classification |
| [Florence-2](https://huggingface.co/microsoft) | Microsoft | Captioning, OCR, detection | MIT | Small multi-task model |
| Depth Anything 3 | ByteDance | Monocular depth | Check card | Depth from a single photo |

## OCR and document parsing

| Model / tool | License | Notes |
| --- | --- | --- |
| [olmOCR](https://github.com/allenai/olmocr) (Ai2) | Apache-2.0 | PDF → clean text with a VLM; used to build Dolma 3 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Apache-2.0 | Classic multilingual OCR toolkit |
| [Docling](https://github.com/docling-project/docling) (IBM) | MIT | Converts PDFs, DOCX, slides to Markdown/JSON for RAG |

Sources: [Best open-source computer vision models (Roboflow)](https://blog.roboflow.com/best-open-source-computer-vision-models/), [SAM 3 vs YOLO26 (Roboflow Playground)](https://playground.roboflow.com/models/compare/sam-3-vs-yolo26), [DeepSeek V4 vision weights (RuntimeWire)](https://runtimewire.com/article/deepseek-publishes-v4-flash-vision-open-weights).

---

<div align="center">

**Author | Gresa Hisa**

</div>
