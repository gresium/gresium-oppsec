# Resources for Datasets

Medium to large datasets for ML and LLM building.

## How to use this list

Start at Hugging Face for anything LLM-related and at Kaggle or OpenML for classic ML; the sections below go from general hubs to specific corpora. "Medium" here means roughly 1–100 GB or millions of rows; "large" means 100 GB+ or billions of tokens. Sizes below are approximate (≈) and change as datasets get new versions.

| If you want to… | Start here |
| --- | --- |
| Pretrain a small LLM from scratch | FineWeb-Edu, DCLM, Dolma (section 3) |
| Train a code model | The Stack v2, StarCoderData (section 4) |
| Fine-tune a chat / instruct model | Tulu 3 SFT mix, SmolTalk, OpenHermes (section 5) |
| Do DPO / RLHF or reasoning training | UltraFeedback, HelpSteer, OpenThoughts, NuminaMath (section 6) |
| Benchmark a model | MMLU-Pro, GPQA, HumanEval, SWE-bench (section 7) |
| Classic ML practice (tabular, vision, audio) | Kaggle, OpenML, UCI, COCO, Common Voice (sections 2, 8) |
| Security ML (intrusion, malware, phishing) | CIC datasets, UNSW-NB15, EMBER (section 9) |

**Check the license before you build anything you'll sell.** Common ones: Apache-2.0, MIT, CC-BY and ODC-By allow commercial use with attribution; CC-BY-NC and "research only" do not. Many instruction datasets were generated with a commercial model, and that model's terms can add restrictions on top of the dataset license.

## General dataset hubs and search engines

Hugging Face is the default for LLM data; Kaggle and OpenML are the default for classic ML. The rest are where you go when those don't have it.

| Source | Best for | Notes |
| --- | --- | --- |
| [Hugging Face Datasets](https://huggingface.co/datasets) | Everything LLM: pretraining, SFT, preference, eval, plus vision/audio | Filter by size, task, license, language. Stream huge sets with `load_dataset(..., streaming=True)` instead of downloading |
| [Kaggle Datasets](https://www.kaggle.com/datasets) | Tabular, vision, NLP, competition data | Free notebooks with GPU; check each dataset's license, quality varies a lot |
| [OpenML](https://www.openml.org) | Tabular benchmarks with metadata and baselines | Python API pulls data directly into pandas / scikit-learn |
| [UCI ML Repository](https://archive.ics.uci.edu) | Classic small–medium tabular sets | Good for learning, rarely large |
| [Google Dataset Search](https://datasetsearch.research.google.com) | Searching across thousands of repositories at once | A search engine, not a host; it links out |
| [Papers with Code (revived)](https://paperswithcode.co) | Finding which dataset a paper or benchmark uses | Relaunched by a Hugging Face engineer in May 2026 after the original site shut down in July 2025 ([announcement](https://reddit.com/r/MachineLearning/comments/1tmawv5/paperswithcode_new_features_week_1_p/)) |
| [Registry of Open Data on AWS](https://registry.opendata.aws) | Very large public sets hosted in S3 (Common Crawl, satellite, genomics) | Many can be read without an AWS account using `aws s3 ls --no-sign-request` |
| [Google Cloud Public Datasets](https://cloud.google.com/datasets) | Large sets queryable in BigQuery (GitHub, Stack Overflow, Wikipedia) | Query with SQL, export only what you need; free tier is 1 TB of queries/month |
| [Zenodo](https://zenodo.org) and [Harvard Dataverse](https://dataverse.harvard.edu) | Research datasets with a DOI | Where academic papers deposit their data |
| [Academic Torrents](https://academictorrents.com) | Multi-TB sets distributed via BitTorrent | Useful when HTTP downloads are too slow |
| [TensorFlow Datasets](https://www.tensorflow.org/datasets/catalog/overview) and [torchvision datasets](https://pytorch.org/vision/stable/datasets.html) | Ready-to-load standard benchmarks | One line to load MNIST, CIFAR, ImageNet (with your own copy), etc. |
| [awesome-public-datasets](https://github.com/awesomedata/awesome-public-datasets) | Browsing by domain | Big curated link list on GitHub, some links are dead |
| [Data Provenance Explorer](https://www.dataprovenance.org) | Checking the real license of fine-tuning datasets | Audits where instruction datasets actually came from |

## LLM pretraining corpora

For a small model (under ≈1B parameters) you need tens of billions of tokens, so start with FineWeb-Edu or a DCLM sample rather than raw Common Crawl. If you need clean licensing for a commercial model, use Common Pile or Common Corpus. Token counts are approximate.

| Dataset | Size | What's in it | License |
| --- | --- | --- | --- |
| [K2 Horizon pretraining data (IFM)](https://x.com/IFM_AI/status/2113677853355295200) | ≈13T tokens | 5 datasets, 24 subsets, over 10T tokens of synthetic math, code and reasoning text; released Oct 2026 | Check each subset |
| [Dolma 3 (Ai2)](https://huggingface.co/datasets/allenai/dolma3_pool/blob/main/README.md) | ≈9.3T tokens full pool; ≈5.9T in the training mix | Web, scientific PDFs, code, math, Wikipedia; used for OLMo 3. Full pool: `allenai/dolma3_pool`; actual training mix: `allenai/dolma3_mix-6T-1025`. Smaller sample mixes exist for small budgets | ODC-By |
| [FineWeb (Hugging Face)](https://huggingface.co/datasets/HuggingFaceFW/fineweb) | ≈15T tokens | Cleaned, deduplicated English Common Crawl | ODC-By |
| [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu) | ≈1.3T tokens | FineWeb filtered for educational quality; best value per token for small models | ODC-By |
| [FineWeb2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) | ≈8 TB compressed | FineWeb extended to 1,000+ languages (German, Albanian, Dutch included) | ODC-By |
| [FinePDFs](https://huggingface.co/datasets/HuggingFaceFW/finepdfs) | ≈3T tokens | Text extracted from 475M PDFs in 1,733 languages; long documents, good for long context. Edu-filtered version: FinePDFs-Edu | ODC-By |
| [Nemotron-CC v2 and Nemotron pretraining sets (NVIDIA)](https://huggingface.co/datasets/nvidia/Nemotron-CC-v2) | 6T+ tokens across the collection | Rephrased Common Crawl, Nemotron-CC-Math (133B tokens), code, synthetic SFT-style text | NVIDIA open data license, gated (accept terms) |
| [DCLM-Baseline](https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0) | ≈4T tokens | Common Crawl filtered with a quality classifier | CC-BY-4.0 |
| [Common Pile v0.1 (EleutherAI)](https://huggingface.co/collections/common-pile/common-pile-v01-filtered-data-68300bb0a946d10dda697663) | ≈8 TB | Only public domain and openly licensed text from 30 sources: papers, code, government docs, books, transcripts | Open licenses only |
| [Common Corpus (Pleias)](https://huggingface.co/datasets/PleIAs/common_corpus) | ≈2T tokens | Permissively licensed, multilingual, with provenance per document; built with EU AI Act compliance in mind | Open licenses only |
| [RedPajama-Data-V2](https://huggingface.co/datasets/togethercomputer/RedPajama-Data-V2) | ≈30T tokens (raw, with quality signals) | Common Crawl in 5 languages plus 40+ quality annotations so you filter it yourself | Common Crawl terms |
| [Common Crawl](https://commoncrawl.org) | Petabytes, new crawl roughly monthly | Raw web archive everything above is built from | Common Crawl terms of use |
| [Wikipedia dumps](https://dumps.wikimedia.org) / [FineWiki](https://huggingface.co/datasets/HuggingFaceFW/finewiki) | ≈20 GB English text; 300+ languages | Encyclopedic text; FineWiki is a cleaner extraction | CC-BY-SA |
| [The Pile](https://pile.eleuther.ai) and [C4](https://huggingface.co/datasets/allenai/c4) | ≈825 GB / ≈750 GB | Older classics, still fine for experiments and comparisons | Mixed (Pile) / ODC-By (C4) |
| [peS2o](https://huggingface.co/datasets/allenai/peS2o) and [arXiv on S3](https://info.arxiv.org/help/bulk_data_s3.html) | ≈40B+ tokens / TBs of sources | Scientific papers | Mixed; check per paper for arXiv |
| [Project Gutenberg](https://www.gutenberg.org) | ≈70,000 books | Public domain books (mostly pre-1929) | Public domain (US) |

Sources: [Common Pile paper](https://arxiv.org/abs/2506.05209), [Common Corpus paper](https://arxiv.org/html/2506.01732v3), [OLMo 3 technical report](https://arxiv.org/pdf/2512.13961), [FinePDFs (InfoQ)](https://infoq.com/news/2025/09/finepdfs/), [Nemotron Nano 2 report](https://arxiv.org/html/2508.14444v3).

## Code datasets

The Stack v2 is the big one, but it ships file IDs only and you fetch the actual code from Software Heritage's S3 bucket; for a first code model, Stack-Edu or StarCoderData is far easier to handle.

| Dataset | Size | What's in it | Access / license |
| --- | --- | --- | --- |
| [The Stack v2 (BigCode)](https://huggingface.co/datasets/bigcode/the-stack-v2) | 67.5 TB raw, ≈900B training tokens | 3B+ files in 600+ languages from the Software Heritage archive. Versions: full, dedup, train-full-ids, train-smol-ids (17 languages) | Gated; code keeps its original licenses; contents downloaded from Software Heritage S3 |
| [Stack-Edu](https://huggingface.co/datasets/HuggingFaceTB/stack-edu) | ≈125B tokens | The Stack v2 filtered for educational, well-written code; used for SmolLM | Same terms as The Stack v2 |
| [StarCoderData](https://huggingface.co/datasets/bigcode/starcoderdata) | ≈250B tokens | 86 languages plus GitHub issues, Jupyter notebooks and commits | Gated; original licenses |
| [Nemotron-Pretraining-Code-v1 (NVIDIA)](https://research.nvidia.com/labs/adlr/NVIDIA-Nemotron-Nano-2) | Large (part of the 6T+ Nemotron collection) | GitHub code with multi-stage dedup, license filtering and quality checks | Gated, NVIDIA open data license |
| [GitHub repos in BigQuery](https://console.cloud.google.com/marketplace/product/github/github-repos) | ≈3 TB | Snapshot of open-source GitHub repos, queryable with SQL | Free tier queries; original licenses |
| [CodeSearchNet](https://huggingface.co/datasets/code-search-net/code_search_net) | ≈2M functions | Functions paired with docstrings in 6 languages; good for code search / embeddings | Mixed open source |
| [Stack Exchange data dump](https://stackoverflow.com/help/data-dumps) | ≈100 GB+ | Q&A from Stack Overflow and all Stack Exchange sites | CC-BY-SA; access rules changed in 2024, read current terms first |

Sources: [The Stack v2 dataset card](https://huggingface.co/datasets/bigcode/the-stack-v2), [StarCoder2 announcement](https://www.servicenow.com/blogs/2024/announcing-starcoder2-stack-v2).

## Instruction tuning / SFT / chat datasets

For fine-tuning a base model into a chat model, a ready-made mixture (Dolci, Tulu 3, SmolTalk) beats stitching together single datasets yourself. You need far less data here than for pretraining: 10K–1M good examples is the normal range.

| Dataset | Size | What's in it | License |
| --- | --- | --- | --- |
| [Dolci SFT (Ai2)](https://huggingface.co/allenai/Olmo-3-7B-Think) | Large mixes | OLMo 3's post-training suite: Dolci-Think-SFT (with reasoning traces) and Dolci-Instruct-SFT; math, code, chat, general knowledge | Check card; Ai2 mostly uses ODC-By |
| [Tulu 3 SFT mixture (Ai2)](https://huggingface.co/datasets/allenai/tulu-3-sft-mixture) | ≈940K examples | Curated mix of public and synthetic instruction data with a documented recipe | ODC-By (subsets keep their own terms) |
| [SmolTalk / SmolTalk2](https://huggingface.co/datasets/HuggingFaceTB/smoltalk) | ≈1M+ examples | Hugging Face's SFT mix for SmolLM; good for small models | Apache-2.0 |
| [Llama-Nemotron Post-Training Dataset](https://developer.nvidia.com/blog/build-custom-reasoning-models-with-advanced-open-post-training-datasets/) | Tens of millions of samples | NVIDIA's SFT + RL data for math, code, science, chat, tool use; newer Nemotron 3 / 3.5 post-training sets also on the nvidia HF org | Mostly CC-BY-4.0; check each set |
| [WildChat-4.8M](https://huggingface.co/datasets/allenai/WildChat-4.8M) | ≈3.2M conversations (4.7M in the gated Full version) | Real user conversations with ChatGPT up to Aug 2025, with country and hashed-IP metadata | ODC-By |
| [LMSYS-Chat-1M](https://huggingface.co/datasets/lmsys/lmsys-chat-1m) | 1M conversations | Real user chats with 25 different LLMs from Chatbot Arena | Gated, custom license |
| [OpenHermes-2.5](https://huggingface.co/datasets/teknium/OpenHermes-2.5) | ≈1M conversations | Mostly GPT-4-generated instruction data; very popular for fine-tunes | Check card; source-model terms apply |
| [UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) | ≈200K dialogues | Filtered multi-turn synthetic chats; used for Zephyr | MIT |
| [OpenAssistant OASST2](https://huggingface.co/datasets/OpenAssistant/oasst2) | ≈130K+ messages | Human-written conversation trees with quality ratings, many languages | Apache-2.0 |
| [Aya Dataset (Cohere)](https://huggingface.co/datasets/CohereForAI/aya_dataset) | ≈200K examples | Human-written prompts and answers in 65 languages | Apache-2.0 |
| [Dolly 15k](https://huggingface.co/datasets/databricks/databricks-dolly-15k) | 15K | Human-written by Databricks employees; small but clean for commercial use | CC-BY-SA-3.0 |
| [Alpaca](https://huggingface.co/datasets/tatsu-lab/alpaca) | 52K | Classic small synthetic set, good for a first fine-tuning test | CC-BY-NC-4.0 (no commercial use) |
| [xLAM function-calling-60k](https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k) | 60K | Verified tool / function-calling examples | Gated, CC-BY-4.0 |
| [UltraData-SFT-Agent-2609 (OpenBMB)](https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609) | ≈484K trajectories | Agent trajectories (code, search, general agents) incl. error recovery; released Sep 2026 | Check card |

Sources: [WildChat card](https://huggingface.co/datasets/allenai/WildChat), [OLMo 3 model card](https://huggingface.co/allenai/Olmo-3-7B-Think/blob/main/README.md), [UltraData-SFT-Agent card](https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609).

## Preference, RLHF and reasoning datasets

Use preference pairs (chosen vs. rejected answer) for DPO or reward models, reasoning traces for "thinking" SFT, and problems with checkable answers for RL with verifiable rewards (RLVR).

### Preference / reward modeling

| Dataset | Size | What's in it | License |
| --- | --- | --- | --- |
| [HelpSteer3 (NVIDIA)](https://huggingface.co/datasets/nvidia/HelpSteer3) | 40K+ samples | Human-annotated preferences across STEM, code and multilingual tasks; trained top reward models | CC-BY-4.0 |
| [UltraFeedback](https://huggingface.co/datasets/openbmb/UltraFeedback) / [binarized](https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized) | ≈64K prompts, ≈256K rated responses | AI-rated responses; the binarized version is ready for DPO | MIT |
| [Anthropic HH-RLHF](https://huggingface.co/datasets/Anthropic/hh-rlhf) | ≈160K pairs | Human preferences for helpfulness and harmlessness | MIT |
| [Skywork-Reward-Preference-80K](https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2) | ≈80K pairs | Curated, deduplicated mix of public preference data | Check card |
| Dolci DPO (Ai2) | Large | OLMo 3's DPO sets: Dolci-Think-DPO, Dolci-Instruct-DPO ([model card](https://huggingface.co/allenai/Olmo-3-7B-Think/blob/main/README.md)) | Check card |

### Reasoning traces (long chain-of-thought SFT)

| Dataset | Size | What's in it | License |
| --- | --- | --- | --- |
| [OpenThoughts3-1.2M](https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M) | 1.2M examples, ≈28 GB | 850K math, 250K code, 100K science; traces from QwQ-32B. Trained OpenThinker3-7B | Check card |
| [Logics-STEM-SFT-Open-1.6M](https://huggingface.co/datasets/Logics-MLLM/Logics-STEM-SFT-Dataset-Open-1.6M) | 1.6M | Curated long-CoT STEM reasoning; released Jan 2026 | Check card |
| [OpenR1-Math-220k](https://huggingface.co/datasets/open-r1/OpenR1-Math-220k) | 220K problems | Math problems with verified-correct reasoning traces | Apache-2.0 |
| [NuminaMath-1.5](https://huggingface.co/datasets/AI-MO/NuminaMath-1.5) | ≈900K problems | Competition math with worked solutions | Apache-2.0 |
| [OpenMathReasoning](https://huggingface.co/datasets/nvidia/OpenMathReasoning) and [OpenCodeReasoning](https://huggingface.co/datasets/nvidia/OpenCodeReasoning) (NVIDIA) | Millions of solutions | Large math and code reasoning traces | CC-BY-4.0 |
| [Medical-Reasoning-SFT-Mega (OpenMed)](https://huggingface.co/datasets/OpenMed/Medical-Reasoning-SFT-Mega) | ≈1.56B reasoning tokens | Medical reasoning traces from 7 models, deduplicated | Check card |

### RL with verifiable rewards

| Dataset | Size | What's in it | License |
| --- | --- | --- | --- |
| Dolci RL (Ai2) | Large | Dolci-Think-RL and Dolci-Instruct-RL: math, code, instruction-following and chat prompts with verifiers | Check card |
| [NVIDIA Nemotron RL data](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/llm-info/) | ≈2M RL tasks, 55 RL environments | Published alongside Nemotron 3 / 3.5 on the nvidia HF org | Check each set |
| [GSM8K](https://huggingface.co/datasets/openai/gsm8k) and [MATH](https://huggingface.co/datasets/EleutherAI/hendrycks_math) train splits | 7.5K each | Classic checkable math problems; fine for a first RLVR experiment | MIT |

Sources: [HelpSteer3 paper](https://arxiv.org/abs/2505.11475), [OpenThoughts paper](https://arxiv.org/abs/2506.04178), [Logics-STEM card](https://huggingface.co/datasets/Logics-MLLM/Logics-STEM-SFT-Dataset-Open-1.6M).

## Evaluation benchmarks for LLMs

Never train on these: they are for measuring. Run them through a harness ([lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness), [lighteval](https://github.com/huggingface/lighteval) or Ai2's OLMES) instead of writing your own scoring, and check [paperswithcode.co](https://paperswithcode.co) for current leaderboards.

| Skill | Benchmarks | Good for |
| --- | --- | --- |
| General knowledge | [MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro), [MMLU](https://huggingface.co/datasets/cais/mmlu) | Any model; MMLU is saturated for big models, still useful for small ones |
| Hard reasoning | [GPQA Diamond](https://huggingface.co/datasets/Idavidrein/gpqa), [Humanity's Last Exam](https://huggingface.co/datasets/cais/hle) | Frontier-level models |
| Math | [GSM8K](https://huggingface.co/datasets/openai/gsm8k), [MATH-500](https://huggingface.co/datasets/HuggingFaceH4/MATH-500), AIME (yearly problem sets) | GSM8K for small models, AIME for reasoning models |
| Code | [HumanEval](https://huggingface.co/datasets/openai/openai_humaneval), [MBPP](https://huggingface.co/datasets/google-research-datasets/mbpp), [LiveCodeBench](https://livecodebench.github.io) | LiveCodeBench keeps adding new problems, so it is harder to contaminate |
| Software engineering / agents | [SWE-bench Verified](https://www.swebench.com), [Terminal-Bench](https://www.tbench.ai), [τ-bench](https://github.com/sierra-research/tau-bench) | Agentic coding and tool-using agents |
| Instruction following | [IFEval](https://huggingface.co/datasets/google/IFEval) | Checkable format constraints ("answer in 3 bullets") |
| Tool / function calling | [BFCL (Berkeley Function Calling Leaderboard)](https://gorilla.cs.berkeley.edu/leaderboard.html) | Function-calling accuracy |
| Chat quality | [Arena-Hard](https://github.com/lmarena/arena-hard-auto), [AlpacaEval 2](https://github.com/tatsu-lab/alpaca_eval), MT-Bench | LLM-as-judge scores against a reference model |
| Small / base models | [HellaSwag](https://huggingface.co/datasets/Rowan/hellaswag), [ARC](https://huggingface.co/datasets/allenai/ai2_arc), [PIQA](https://huggingface.co/datasets/ybisk/piqa), [WinoGrande](https://huggingface.co/datasets/allenai/winogrande) | Tracking progress during pretraining runs |
| Truthfulness / safety | [TruthfulQA](https://huggingface.co/datasets/truthfulqa/truthful_qa), [HarmBench](https://www.harmbench.org) | Hallucination and refusal behaviour |
| Multilingual | [Global-MMLU](https://huggingface.co/datasets/CohereForAI/Global-MMLU), [Belebele](https://huggingface.co/datasets/facebook/belebele) | Includes German, Albanian, Dutch |
| Security knowledge | [CyberMetric](https://github.com/cybermetric/CyberMetric), [CTIBench](https://huggingface.co/datasets/AI4Sec/cti-bench), [Cybench](https://cybench.github.io) | Security Q&A, threat-intel tasks, CTF-style challenges |

## Classic ML: vision, audio, multimodal, tabular

Note one big change: since October 2025, Mozilla Common Voice is only downloadable through Mozilla Data Collective (account + terms), not Hugging Face.

| Area | Dataset | Size | Notes |
| --- | --- | --- | --- |
| Vision | [ImageNet-1k](https://www.image-net.org) | 1.28M images, 1,000 classes | Free account, non-commercial research terms |
| Vision | [COCO](https://cocodataset.org) | ≈330K images | Detection, segmentation, captions; CC-BY |
| Vision | [Open Images V7](https://storage.googleapis.com/openimages/web/index.html) | ≈9M images | Boxes, segmentation, relationships |
| Vision | [ADE20K](https://ade20k.csail.mit.edu) / [Cityscapes](https://www.cityscapes-dataset.com) | 25K / 5K finely labelled | Semantic segmentation; Cityscapes needs registration |
| Vision | [CIFAR-10/100](https://www.cs.toronto.edu/~kriz/cifar.html), [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist) | 60K / 70K | Small, for quick experiments |
| Image–text (pretraining) | [DataComp](https://www.datacomp.ai), [Re-LAION-5B](https://laion.ai/blog/relaion-5b/) | Up to billions of pairs | URL + caption lists; Re-LAION is the cleaned re-release of LAION-5B |
| Vision-language (SFT) | [FineVision (Hugging Face)](https://huggingface.co/datasets/HuggingFaceM4/FineVision) | 24M samples, 17M images, ≈5 TB | 200+ sources unified into chat format, decontaminated against 66 benchmarks |
| Vision-language (SFT) | [The Cauldron](https://huggingface.co/datasets/HuggingFaceM4/the_cauldron), [LLaVA-OneVision data](https://huggingface.co/datasets/lmms-lab/LLaVA-OneVision-Data) | Millions of samples | Older but widely used VLM mixes |
| Speech | [Common Voice (via Mozilla Data Collective)](https://datacollective.mozillafoundation.org) | 100+ languages, thousands of hours | CC0; download per language after creating an account |
| Speech | [LibriSpeech](https://www.openslr.org/12) / [Multilingual LibriSpeech](https://www.openslr.org/94) | ≈1,000 h / ≈50K h | Read audiobooks; MLS includes German and Dutch |
| Speech | [People's Speech](https://huggingface.co/datasets/MLCommons/peoples_speech) | ≈30,000 h | English, CC-BY / CC-BY-SA |
| Speech (Swiss German) | [STT4SG-350](https://arxiv.org/pdf/2305.18855v1.pdf), [SDS-200](https://aclanthology.org/people/michel-pluss) | 343 h / 200 h | Swiss German speech with Standard German text, all dialect regions (FHNW / ZHAW) |
| Audio events | [AudioSet](https://research.google.com/audioset/) | ≈2M 10-second clips | Labels + YouTube IDs, you fetch audio yourself |
| Video | [Kinetics-700](https://github.com/cvdfoundation/kinetics-dataset), [FineVideo](https://huggingface.co/datasets/HuggingFaceFV/finevideo) | ≈650K clips / ≈43K videos | Action recognition / video understanding |
| Tabular | [OpenML-CC18](https://www.openml.org/search?type=benchmark&study_type=task&id=99) | 72 datasets | Standard benchmark suite for tabular models |
| Tabular (large) | [NYC Taxi trips](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) | Billions of rows since 2009 | Parquet files by month; great for big-data practice |
| Recommenders | [MovieLens](https://grouplens.org/datasets/movielens/), [Amazon Reviews 2023](https://amazon-reviews-2023.github.io) | 32M ratings / ≈570M reviews | Classic and very large rec-sys data |
| Ads / CTR | [Criteo 1TB Click Logs](https://ailab.criteo.com/criteo-1tb-click-logs-dataset/) | ≈4B rows | Industry-scale click prediction |
| Time series | [M4](https://github.com/Mcompetitions/M4-methods) / [M5](https://www.kaggle.com/competitions/m5-forecasting-accuracy) | 100K series / Walmart sales | Forecasting benchmarks |

Sources: [FineVision paper](https://arxiv.org/pdf/2510.17269), [Common Voice move to MDC](https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0), [STT4SG-350 paper](https://arxiv.org/pdf/2305.18855v1.pdf).

## Cybersecurity and domain-specific datasets

For security ML, the CIC datasets and UNSW-NB15 are the standard intrusion-detection sets and EMBER2024 is the standard malware set. Older IDS sets have known labelling errors, so prefer cleaned versions or test on more than one.

### Security

| Dataset | Size | What's in it | Access |
| --- | --- | --- | --- |
| [EMBER2024](https://github.com/futurecomputing4ai/ember2024) | 3.2M+ files, 6 file formats | Hashes, metadata, feature vectors and labels for 7 tasks (detection, family, behaviour); includes a "challenge" set of malware that antivirus initially missed | Open; [paper](https://arxiv.org/abs/2506.05074) |
| [SOREL-20M (Sophos / ReversingLabs)](https://github.com/sophos/SOREL-20M) | ≈20M Windows PE samples | Features, metadata and disarmed binaries | Public S3 bucket |
| [CIC-IDS2017](https://www.unb.ca/cic/datasets/ids-2017.html) / [CSE-CIC-IDS2018](https://registry.opendata.aws/cse-cic-ids2018/) | ≈2.8M flows / hundreds of GB of PCAP | Labelled network traffic: DoS, DDoS, brute force, web attacks, botnet, infiltration | Free; 2018 set hosted on AWS |
| [CIC-DDoS2019](https://www.unb.ca/cic/datasets/ddos-2019.html), [CIC-IoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html) | Millions of flows | DDoS variants; IoT attack traffic from 100+ devices | Free registration |
| [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) | ≈2.5M records, 49 features | 9 attack families plus normal traffic | Free |
| [TON_IoT](https://research.unsw.edu.au/projects/toniot-datasets) | Large | IoT / IIoT telemetry, network traffic, Windows and Linux logs | Free |
| [CTU-13 (Stratosphere Lab)](https://www.stratosphereips.org/datasets-ctu13) | 13 captures | Real botnet traffic mixed with normal traffic | Free |
| [Loghub](https://github.com/logpai/loghub) | 16+ system log sets, up to GBs each | HDFS, BGL, Linux, OpenSSH etc. for log anomaly detection | Free for research |
| [CVE List V5](https://github.com/CVEProject/cvelistV5) + [NVD API](https://nvd.nist.gov/developers) | All CVEs | Every CVE record as JSON; NVD adds CVSS scores and CPEs | Free; NVD API key recommended |
| [MITRE ATT&CK STIX data](https://github.com/mitre-attack/attack-stix-data) | Full framework | Tactics, techniques, groups, software as structured data; good for RAG and classification | Free |
| [DiverseVul](https://github.com/wagner-group/diversevul) / [CVEfixes](https://github.com/secureIT-project/CVEfixes) | ≈19K vulnerable + ≈330K safe functions / thousands of fix commits | C/C++ vulnerable code and the commits that fixed it; for vulnerability detection models | Free |
| [Primus (Trend Micro)](https://huggingface.co/trendmicro-ailab) | Billions of tokens | Cybersecurity text for LLM pretraining, instruction and reasoning tuning | Check cards |

### Finance and markets

| Dataset | What's in it | Access |
| --- | --- | --- |
| [SEC EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | All US company filings (10-K, 10-Q, 8-K) plus XBRL financial data | Free API; set a User-Agent, max ≈10 requests/s |
| [FRED](https://fred.stlouisfed.org) | 800K+ economic time series | Free API key |
| [Binance public data](https://data.binance.vision) | Historical klines, trades and aggTrades for spot and futures | Free bulk download, no account |
| [SNB data portal](https://data.snb.ch) | Swiss National Bank rates, FX, monetary and banking statistics | Free |
| [FinanceBench](https://huggingface.co/datasets/PatronusAI/financebench) / [FinQA](https://github.com/czyssrs/FinQA) | Financial question answering over real filings | Free (evaluation) |

### Public, legal, science and medical

| Dataset | What's in it | Access |
| --- | --- | --- |
| [opendata.swiss](https://opendata.swiss) | 10,000+ datasets from the Confederation, cantons (incl. Aargau) and communes; BFS statistics, transport, geodata | Free, mostly open licenses |
| [Fedlex](https://www.fedlex.admin.ch) | Swiss federal law in DE / FR / IT | Free |
| [data.europa.eu](https://data.europa.eu) / [Eurostat](https://ec.europa.eu/eurostat/data/database) | EU-wide open data and statistics | Free |
| [data.gov](https://data.gov) / [World Bank Open Data](https://data.worldbank.org) | US government data / global development indicators | Free |
| [Pile of Law](https://huggingface.co/datasets/pile-of-law/pile-of-law) / [MultiLegalPile](https://huggingface.co/datasets/joelniklaus/Multi_Legal_Pile) | ≈256 GB US legal text / legal text in 24 languages incl. German | Check cards |
| [OpenAlex](https://openalex.org) | Catalogue of ≈250M scholarly works, authors, citations | Free API and snapshot (CC0) |
| [PMC Open Access subset](https://pmc.ncbi.nlm.nih.gov/tools/openftlist/) | Millions of full-text biomedical papers | Free; licenses per article |
| [MIMIC-IV (PhysioNet)](https://physionet.org/content/mimiciv/) | De-identified hospital records | Credentialed access (training course required) |
| [OpenStreetMap planet](https://planet.openstreetmap.org) | Full world map data, ≈80 GB+ compressed | ODbL |

Sources: [EMBER2024 (CrowdStrike)](https://www.crowdstrike.com/en-us/blog/ember-2024-advancing-cybersecurity-ml-training-on-evasive-malware/).

## Practical tips: downloading, processing, licensing

Rule of thumb for planning disk space: 1B tokens of English text is roughly 4 GB raw, about half that as compressed Parquet.

1. **Start with a sample.** Most big corpora ship sample configs (FineWeb and FineWeb-Edu have `sample-10BT`, `sample-100BT`, `sample-350BT`; Dolma 3 has small sample mixes). Prove your pipeline on 10B tokens before touching terabytes.
2. **Stream instead of downloading** when you only need to iterate once:

    ```python
    from datasets import load_dataset
    ds = load_dataset("HuggingFaceFW/fineweb-edu", name="sample-10BT", split="train", streaming=True)
    for row in ds.take(3):
        print(row["text"][:200])
    ```

3. **Download only the files you need** with the CLI: `hf download HuggingFaceFW/fineweb --repo-type dataset --include "sample/10BT/*"`.
4. **Gated datasets** (The Stack v2, Nemotron, LMSYS-Chat): accept the terms on the dataset page, then `hf auth login` with a token.
5. **Query before you download.** DuckDB and Polars can read Parquet straight from the Hub (`hf://datasets/<org>/<name>/...`), so you can filter by language or score with SQL first.
6. **Process at scale with real tools:** [datatrove](https://github.com/huggingface/datatrove) (Hugging Face) or [NeMo Curator](https://github.com/NVIDIA-NeMo/Curator) (NVIDIA) for filtering, MinHash deduplication and language ID.
7. **Deduplicate across sources** when you mix datasets; many of them are built from the same Common Crawl snapshots.
8. **Decontaminate** your training data against the benchmarks you report (n-gram overlap check), or your scores are meaningless.
9. **Pin the version** with `revision="<commit hash>"`. Datasets change: WildChat removes conversations, The Stack applies opt-outs.
10. **Keep a data log** for anything you ship: dataset, commit hash, license, and whether it was generated by another company's model.
11. **Watch for personal data.** Web corpora contain names, emails and phone numbers; filter PII if a product built on it falls under Swiss FADP or EU GDPR.

---

<div align="center">

**Author | Gresa Hisa**

</div>
