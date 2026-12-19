# Deepfake and voice-cloning tools — detailed assessment reference

Use consenting participants or dedicated synthetic identities. Primary projects and vendor documentation are linked. These are researched candidates, not an independently benchmarked league table.

Text-to-speech generates audio from words. Voice conversion transforms an existing performance. Face swapping changes identity in imagery; portrait animation transfers motion. A detector evaluates media but does not generate it. These roles matter more than a generic “best deepfake tool” ranking.

## Local speech generation

### 1. Chatterbox — practical local voice-conditioned TTS
**Project:** https://github.com/resemble-ai/chatterbox  
**Access:** Open model/tooling ecosystem; requirements depend on the selected model.

A strong candidate for a local baseline when the objective is producing speech from a participant's reference audio. The project offers multiple model variants, so language support, hardware needs and inference behavior should be evaluated per checkpoint.

**Use:** Follow the repository's pinned environment instructions and run its sample inference with a clean reference recording from the participant. Generate a fixed phrase set, record the checkpoint and parameters, and measure intelligibility and generation time before integrating it into an assessment.

**Limits:** The quality of the reference affects results. A published latency or quality claim is not a measurement on your GPU or delivery channel. Do not confuse this available project with Resemble's discontinued commercial voice-generation offering.

### 2. Fish Speech — expressive and multilingual synthesis
**Project:** https://github.com/fishaudio/fish-speech  
**Docs:** https://speech.fish.audio/  
**Access:** Downloadable code/models; model-specific license and compute requirements.

Worth evaluating for expressive, multi-speaker and longer-form speech generation. The current project provides installation and inference paths covering command-line, API and WebUI operation.

**Use:** Select a checkpoint that fits the lab hardware and license requirements. Run the official reference inference before deploying an API server. Use the same participant recordings and phrase set as competing models, including names, numbers and short conversational replies.

**Limits:** Code and weight licensing are not interchangeable; the repository distinguishes licenses between model generations. Larger model families have materially different resource demands. Avoid calling it universally “free for commercial use” or assuming that a lightweight older installation guide matches the current release.

### 3. CosyVoice — multilingual and streaming-oriented TTS
**Project:** https://github.com/QwenAudio/CosyVoice  
**Access:** Open-source code and published models; GPU environment typically relevant.

Useful when multilingual delivery or streaming behavior matters. The project documents zero-shot voice conditioning, cross-language generation and streaming features for applicable model versions.

**Use:** Choose the model and official runtime example first. Build a test set with the actual language pairs, technical vocabulary and turn lengths expected in the exercise. Measure time to first audio separately from total generation time.

**Limits:** The project's best-case latency is not end-to-end conversation latency. Language and dialect support differ by model. The network, audio buffers and receiving application can dominate the delay even when model inference is fast.

### 4. F5-TTS — reference-audio-conditioned speech
**Project:** https://github.com/SWivid/F5-TTS  
**Access:** Local Python environment and model weights.

Useful for reproducible generation where the reference audio and its text can be controlled. The official project includes inference interfaces and examples suitable for creating a fixed evaluation corpus.

**Use:** Provide clean participant audio and an accurate transcript of that reference. Generate short test passages first, then expand to the actual phrase set. Retain the reference, transcript, checkpoint and generation settings together.

**Limits:** Transcript errors can impair results. Code licensing and pretrained-weight licensing can differ, so inspect both before a paid engagement. Speech that sounds convincing in an isolated WAV file may behave differently after telephone or conferencing compression.

### 5. OpenVoice — tone-color conversion and cross-language experiments
**Project:** https://github.com/myshell-ai/OpenVoice  
**Access:** Open-source project and published checkpoints.

Relevant when you want to separate base speech generation from voice-character transfer. This makes it useful for controlled comparisons of the same words and delivery with different consented voice characteristics.

**Use:** Follow the official version-specific demo, using a participant reference and a supported base speech path. Keep the base utterance constant across comparisons, then vary only the conversion step.

**Limits:** It is not a universal drop-in replacement for every TTS engine. Version, base model and language choice matter. Results should be judged on the intended channel and language, not only on a clean demonstration clip.

## Speech-to-speech and live conversion

### 6. RVC — trainable voice conversion
**Project:** https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI  
**Access:** Open-source training/inference project; hardware needs vary.

Useful when a human supplies the timing, words and performance while a model changes vocal identity. This is a different assessment capability from generating a prerecorded sentence from text.

**Use:** Prepare a clean participant dataset, train with the documented workflow and hold out recordings for evaluation. Convert held-out material and inspect intelligibility, consonants, pitch transitions and speaker consistency.

**Limits:** Training-data quality matters more than an arbitrary recording-duration promise. The original performer still influences delivery. A model that sounds good on steady speech may produce artifacts during laughter, breath, shouting or rapid changes.

### 7. Applio — accessible RVC-based workflow
**Site:** https://applio.org/  
**Docs:** https://docs.applio.org/  
**Access:** Open-source voice-conversion suite.

Worth evaluating when usability and a consolidated training/conversion workflow matter. Its documented architecture uses RVC, so it should be treated as an implementation/workflow choice rather than an entirely unrelated model family.

**Use:** Install the supported build, verify a file-conversion baseline and then use the documented training or live workflow required by the engagement. Keep preprocessing and source material consistent when comparing it with another RVC interface.

**Limits:** Do not count multiple wrappers as independent evidence that several model families defeat a control. Optional components, model compatibility and hardware backends can differ between releases.

### 8. w-okada VCClient — real-time voice-conversion client
**Project:** https://github.com/w-okada/voice-changer  
**Access:** Local client/server tooling; supported models and platforms vary by edition.

A relevant candidate for measuring live conversion rather than offline file quality. Its practical value lies in integrating a model with actual microphone input, buffering and output devices.

**Use:** Begin with local audio loopback and a consenting participant model. Measure end-to-end delay, clipping and dropouts. Then test through the approved meeting or calling application, recording both the local output and received audio.

**Limits:** The project explicitly varies supported models by edition and release. Smaller buffers are not automatically better if they cause instability. Model inference speed, audio routing and network delay all contribute to the experience.

## Managed generation

### 9. ElevenLabs — managed voice-cloning workflow
**Docs:** https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning  
**Access:** Hosted service; plan and verification requirements depend on the feature.

Useful when a managed UI/API and consistent access are more important than local model control. Instant and Professional Voice Cloning are different workflows, with different input and verification expectations.

**Use:** Enroll the consenting participant through the appropriate supported workflow. Generate the same fixed script used for local-model comparison and export the audio with the model/settings recorded. Include names, numbers and unexpected phrases, not only a polished introductory sentence.

**Limits:** Feature access is account-dependent. Professional cloning has identity/voice-verification requirements; consent alone does not mean any operator can enroll somebody else's voice through every workflow. Cloud processing and retained recordings must fit the engagement's data handling.

## Face and portrait generation

### 10. FaceFusion — face manipulation and media processing
**Project:** https://github.com/facefusion/facefusion  
**Docs:** https://docs.facefusion.io/  
**Access:** Local tooling; execution provider and model requirements depend on configuration.

A practical candidate for controlled face-manipulation samples. Useful for comparing how an organization's review process handles altered imagery and video under known capture conditions.

**Use:** Use approved source and target media, establish a short baseline render, and document the selected processors and execution backend. Evaluate frontal, angled and partially occluded faces separately. Preserve the original alongside the output.

**Limits:** Face swapping does not establish successful liveness bypass. Occlusion, rapid motion and inconsistent illumination can expose artifacts. Processing speed and quality vary with model, resolution and acceleration backend.

### 11. LivePortrait — portrait animation and motion transfer
**Project:** https://github.com/KlingAIResearch/LivePortrait  
**Access:** Research implementation and published models; supported local workflows.

Useful for generating controlled motion-driven portrait samples rather than swapping a face across arbitrary footage. The project supports portrait animation with controls relevant to expressions and movement.

**Use:** Start with a participant-approved portrait and driving sequence. Produce a short clip, then inspect pose limits, mouth motion and identity consistency. Keep the same driving sequence when comparing sources or settings.

**Limits:** Animation is not proof of a credible live interaction or a successful biometric attack. Source pose, framing and expression strongly influence results. Check the licenses of bundled or external components separately from the top-level code.

### 12. HeyGen Digital Twin — managed participant avatar
**Guide:** https://www.heygen.com/academy/avatars/how-to-create-a-digital-twin  
**Consent workflow:** https://help.heygen.com/en/articles/12092609-recording-your-consent-video  
**Access:** Hosted service with feature and plan restrictions.

Useful for producing consistent participant-approved video material without maintaining local rendering infrastructure. It belongs primarily in awareness and process-validation exercises.

**Use:** Have the participant complete the required enrollment and consent recording. Generate a short approved script and inspect the exported video at the actual delivery resolution. Record the avatar version and generation settings where available.

**Limits:** The platform requires participant consent for video-based twins. A rendered avatar video is not equivalent to a low-latency interactive system or a bypass of meeting-platform identity controls. Do not assume capabilities from a separate real-time product apply to ordinary video generation.

### 13. Synthesia Personal Avatars — controlled video exercises
**Docs:** https://docs.synthesia.io/docs/personal-avatars  
**Access:** Hosted service; enrollment, consent and plan requirements.

Useful when the requirement is a repeatable presenter-style video with documented participant enrollment. It is particularly applicable to evaluating approval procedures for internal communications.

**Use:** Create the avatar through the supported participant workflow, generate an agreed script and test how the resulting clip is verified through the organization's normal communication process. Keep the script and rendered asset versioned for later repetition.

**Limits:** Stock avatars, personal avatars and custom production options have different capabilities and restrictions. This is not an arbitrary identity-cloning service. Polished output does not establish that an organization would accept it as an authenticated instruction.

## Evaluation resources

### 14. ASVspoof — audio spoofing benchmark ecosystem
**Site:** https://www.asvspoof.org/  
**Access:** Research protocols, datasets and challenge resources; access terms vary.

Useful for evaluating countermeasures against synthetic or replayed speech and for understanding proper experimental design. It provides a more defensible foundation than choosing a few convincing clips and calling a detector reliable.

**Use:** Select the protocol relevant to the detection task and keep training, development and evaluation splits separate. Evaluate the chosen baseline, then separately assess the client's consented recordings and actual channel conditions.

**Limits:** Benchmark performance does not directly predict a production voice-authentication system's acceptance rate. Domain shift, microphone differences, language and compression matter. Report the metric and operating threshold, not only a single accuracy percentage.

### 15. DeepfakeBench — structured visual detection evaluation
**Project:** https://github.com/SCLBD/DeepfakeBench  
**Access:** Research benchmark framework; datasets, checkpoints and compute required.

Useful for consistent evaluation of visual deepfake detectors across defined data and model configurations. It supports assessing a detection claim rather than generating an impersonation.

**Use:** Follow the official data preparation and evaluation workflow, establish a reproducible baseline and then assess a separately held-out corpus representing the intended deployment. Preserve preprocessing, checkpoint and threshold details.

**Limits:** Cropping and preprocessing can materially change results. Avoid training/evaluation leakage. A detector that performs well on one family of generated faces may perform poorly on another or after ordinary recompression.

## How to choose without marketing rankings

- **Local TTS baseline:** Chatterbox, then compare Fish Speech, CosyVoice and F5-TTS on the same material.
- **Live performance conversion:** RVC/Applio with a compatible real-time client, or VCClient's documented supported path.
- **Managed speech:** ElevenLabs where its enrollment and data requirements fit.
- **Face manipulation:** FaceFusion.
- **Portrait animation:** LivePortrait.
- **Managed participant videos:** HeyGen or Synthesia.
- **Countermeasure evaluation:** ASVspoof for audio; DeepfakeBench for visual detection.

Measure intelligibility, speaker consistency, first-output latency, sustained latency and failure rate. For an authentication assessment, separately measure the actual system's accept/reject outcome at its deployed threshold. Human-perceived similarity and biometric acceptance are not equivalent.

## Availability correction

Resemble's former commercial voice-generation offering is deliberately excluded: its official product notice says it is no longer offered. Its open models remain available, which is why Chatterbox is included separately.

**Vendor notice:** https://www.resemble.ai/product-notice

No generator here is claimed to defeat every liveness system, detector or human review process. Retain the exact release, model, hardware and test channel so another assessor can reproduce the result.

---

<div align="center">

**Author / Gresa Hisa**

</div>
