# Models 06 — Embedding and Reranker Models (Search, RAG, Clustering)

Part of [Resources for Models](resources-for-models.md).

For self-hosted search or RAG, Qwen3-Embedding is the strongest open option (and leads MTEB multilingual and code), BGE-M3 is the best all-rounder if you want hybrid dense + sparse search from one model, and a reranker on top usually improves results more than switching embedding models.

## Embedding models

| Model | Maker | Size | Dimensions | Max input | License | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen3-Embedding 0.6B / 4B / 8B](https://huggingface.co/Qwen) | Alibaba | 0.6B–8B | 32–4096 (flexible) | 32K tokens | Apache-2.0 | 8B ranked #1 on MTEB multilingual (70.58) and leads MTEB-Code; 0.6B for CPUs |
| [BGE-M3](https://huggingface.co/BAAI/bge-m3) | BAAI | 568M | 1024 | 8K | MIT | Dense + sparse + multi-vector (ColBERT) in one; 100+ languages |
| [Snowflake Arctic-Embed-L v2.0](https://huggingface.co/Snowflake) | Snowflake | 568M | 1024 | 8K | Apache-2.0 | Strong leaderboard score at small size, multilingual |
| [nomic-embed-text-v1.5](https://huggingface.co/nomic-ai) | Nomic | 137M | 768 (Matryoshka) | 8K | Apache-2.0 | Small and fast; can truncate vectors to save space |
| [multilingual-e5-large](https://huggingface.co/intfloat/multilingual-e5-large) | Microsoft | 560M | 1024 | 512 | MIT | Reliable multilingual baseline incl. German |
| [bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) | BAAI | 33M | 384 | 512 | MIT | Minimum footprint, English only |
| [EmbeddingGemma](https://huggingface.co/google) | Google | 300M | 768 (Matryoshka) | 2K | Gemma Terms of Use | Built for on-device RAG |
| [NV-Embed-v2](https://huggingface.co/nvidia/NV-Embed-v2) | NVIDIA | 7.85B | 4096 | 32K | CC-BY-NC-4.0 (non-commercial) | Top English MTEB scores, but research use only |

## Rerankers

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Qwen3-Reranker 0.6B / 4B / 8B](https://huggingface.co/Qwen) | Alibaba | 0.6B–8B | Apache-2.0 | Pairs with Qwen3-Embedding |
| [bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) | BAAI | 568M | Apache-2.0 | Multilingual cross-encoder, fast |

## Tools

| Tool | What it does |
| --- | --- |
| [sentence-transformers](https://github.com/UKPLab/sentence-transformers) | Load, use and fine-tune embedding and reranker models in Python |
| [Text Embeddings Inference](https://github.com/huggingface/text-embeddings-inference) | Fast production server for embedding models |
| [FAISS](https://github.com/facebookresearch/faiss), [Qdrant](https://github.com/qdrant/qdrant), [pgvector](https://github.com/pgvector/pgvector) | Vector search libraries / databases |

Check the live [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) and filter by language and task: the overall average hides big differences, and a model that is best for English retrieval may be mediocre for German.

Sources: [Best embedding models for RAG 2026 (Techsy)](https://techsy.io/en/blog/best-embedding-models-for-rag), [Embedding models compared (Datallmlab)](https://www.datallmlab.com/blog/best-embedding-models.html), [Best embedding models 2026 (FutureAGI)](https://futureagi.com/blogs/best-embedding-models-2025).

---

<div align="center">

**Author | Gresa Hisa**

</div>
