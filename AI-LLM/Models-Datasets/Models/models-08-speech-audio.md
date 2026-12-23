# Models 08 — Speech and Audio Models

Part of [Resources for Models](resources-for-models.md).

For English transcription the most accurate open model is NVIDIA's Nemotron 3.5 Transcribe (released 28 Oct 2026); for many languages Qwen3-ASR is the open leader; Whisper is no longer the most accurate but still has the biggest ecosystem and the most fine-tunes (including Swiss German). For speech output, Kokoro is the small fast default and Chatterbox the pick for voice cloning.

## Speech recognition (speech → text)

Word error rates (WER, lower is better) are from the Hugging Face Open ASR Leaderboard, English test sets, read 29 Oct 2026.

| Model | Maker | Size | Avg WER | Languages | License | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| [Nemotron 3.5 Transcribe](https://huggingface.co/nvidia) | NVIDIA | 30B / ≈4B active | 5.33% | Multilingual | OpenMDW-1.1 | Most accurate open model; only closed APIs rank higher |
| [Qwen3-ASR-1.7B](https://huggingface.co/Qwen) | Alibaba | 1.7B | 5.40% | 52 languages and dialects | Apache-2.0 | Released Jan 2026; fast; language ID and timestamps |
| Granite Speech 5.0 2B | IBM | 2B | 5.68% | Multilingual | Apache-2.0 (check card) | Good on meeting audio |
| [Canary-Qwen-2.5B](https://huggingface.co/nvidia/canary-qwen-2.5b) | NVIDIA | 2.5B | ≈5.6% | English | CC-BY-4.0 | Former #1 (2025) |
| [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia) | NVIDIA | 0.6B | — | 25 European languages | CC-BY-4.0 | Extremely fast; good for batch jobs |
| [Voxtral Mini / Small](https://huggingface.co/mistralai) | Mistral AI | 3B / 24B | — | Multilingual | Apache-2.0 | Transcription plus understanding / Q&A over audio |
| [Whisper large-v3 / large-v3-turbo](https://huggingface.co/openai/whisper-large-v3) | OpenAI | 1.55B / 0.8B | ≈7.2% | 99 languages | MIT | Huge ecosystem: whisper.cpp, faster-whisper, many fine-tunes |
| Moonshine v2 | Useful Sensors | Tiny | — | English (+ some) | MIT (check card) | Real-time on edge devices |

**Swiss German:** search Hugging Face for Whisper fine-tunes trained on STT4SG-350 or SDS-200 (see the datasets list), or fine-tune Whisper / Qwen3-ASR on them yourself.

## Text to speech (text → speech)

| Model | Maker | Size | License | Notes |
| --- | --- | --- | --- | --- |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | hexgrad | 82M | Apache-2.0 | Tiny, very fast, good quality; ≈10 languages (check the voice list for yours) |
| [Chatterbox](https://github.com/resemble-ai/chatterbox) | Resemble AI | ≈0.5B | MIT | Voice cloning from a few seconds of audio; built-in watermark |
| [CosyVoice 2](https://github.com/FunAudioLLM/CosyVoice) | Alibaba | ≈0.5B | Apache-2.0 | Multilingual with voice cloning |
| [Dia](https://github.com/nari-labs/dia) | Nari Labs | 1.6B | Apache-2.0 | Multi-speaker dialogue with laughs and pauses |
| [Sesame CSM-1B](https://huggingface.co/sesame/csm-1b) | Sesame | 1B | Apache-2.0 | Expressive conversational speech |
| Orpheus | Canopy Labs | 3B | Llama 3.2 license | Emotion tags; needs "Built with Llama" attribution |

## Other audio tools

| Model | Task | License |
| --- | --- | --- |
| [pyannote speaker-diarization](https://github.com/pyannote/pyannote-audio) | Who spoke when | MIT (models gated, accept terms) |
| [Silero VAD](https://github.com/snakers4/silero-vad) | Detect speech vs silence | MIT |
| [Demucs](https://github.com/facebookresearch/demucs) | Separate vocals / drums / bass | MIT |

Voice cloning of real people needs their consent; several of these models add watermarks for that reason.

Sources: [Best open-source STT models Oct 2026 (Apidog)](https://apidog.com/blog/best-open-source-speech-to-text-models/), [Open-source STT 2026 (Gladia)](https://www.gladia.io/blog/best-open-source-speech-to-text-models), [Speech recognition notes](https://knowledge-space.pages.dev/audio-voice/speech-recognition/), [Open-source TTS guide 2026 (TTS.ai)](https://tts.ai/blog/open-source-text-to-speech-guide-2026/?lang=am).

---

<div align="center">

**Author | Gresa Hisa**

</div>
