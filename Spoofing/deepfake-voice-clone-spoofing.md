# Deepfake & Voice-Clone Spoofing

AI impersonation of a real person's face or voice to defeat human and biometric
trust — the engine behind modern vishing, "CEO-fraud" transfers, and voice/face
biometric bypass. Scope here is research and defense: the generation landscape (so
a detector can be characterised against it), the datasets and detection methods,
and the verification controls that stop it. No turnkey instructions for
impersonating a specific real person — that's fraud, not research, and isn't needed
for the thesis.

Contents: generation landscape · generation tools · threat model · artifacts ·
detection methods · detection tools & services · datasets · benchmarks & metrics ·
provenance · defense/process · open problems · key references.

---

## Generation landscape (what a detector must handle)

```text
VIDEO
  Face swap        replace identity A with B in a target clip (autoencoder / GAN / diffusion)
  Reenactment      drive a target face with a source's expressions/pose (puppeteering)
  Lip-sync (dub)   re-animate the mouth to new audio (e.g. Wav2Lip)
  Talking-head     animate a single still photo from audio/driving video (FOMM, SadTalker, LivePortrait)
  Full synthesis   wholly synthetic faces (StyleGAN) / diffusion portrait generation

AUDIO
  TTS cloning      zero/few-shot text-to-speech in a target voice from seconds of reference
  Voice conversion (VC)  convert speaker A's utterance to sound like B (RVC, so-vits-svc)

Model families: autoencoder (classic faceswap), GAN (StyleGAN/SimSwap), diffusion
(current SoTA image/video + TTS), neural TTS/VC (speaker embeddings + vocoder).
```

## Generation tools (as studied in the literature)

```text
Face swap / reenactment   DeepFaceLab, FaceSwap (faceswap.dev), SimSwap, inswapper/roop,
                          FaceFusion, First Order Motion Model (FOMM)
Lip-sync / talking-head   Wav2Lip, SadTalker, LivePortrait, Thin-Plate-Spline-Motion
Real-time                 DeepFaceLive, Deep-Live-Cam  (relevant to live-call / KYC threats)
Voice (open source)       Coqui XTTS, Tortoise-TTS, RVC, so-vits-svc, Bark, OpenVoice, YourTTS
Voice (commercial/API)    ElevenLabs, Descript Overdub, Resemble AI  (research: Microsoft VALL-E)
```

These are the methods detection work benchmarks against; named for characterisation,
not as a how-to.

## Threat model

```text
CEO/CFO fraud       cloned voice/video authorising a wire or vendor-bank change (documented multi-M losses)
Voice biometrics    phone-banking / IVR "my voice is my password" bypass
KYC / liveness       onboarding + account-recovery face checks fooled, incl. camera-injection attacks
Disinformation       fabricated statements by public figures
Harassment/extortion fabricated media
```

## Artifacts (the signals detectors exploit)

```text
Spatial     blending/warping seams, inconsistent lighting & shadows, teeth/ear/hair detail, eye-reflection mismatch
Temporal    flicker across frames, unnatural/absent blinking, head-pose vs expression inconsistency
Frequency   GAN/diffusion upsampling leaves spectral fingerprints (DCT/FFT checkerboard artifacts)
Physiological absent/incoherent pulse signal (rPPG) across face regions
Lip-audio   phoneme-viseme mismatch, lip-sync error under scrutiny
Audio       vocoder artifacts, flat prosody, unnatural breaths/silences, constant room tone
```

## Detection methods

```text
Spatial CNN        XceptionNet (FF++ baseline), MesoNet, EfficientNet backbones
Temporal           CNN+LSTM / 3D-CNN / transformers over frame sequences
Frequency domain   spectral-artifact classifiers (robust to some post-processing)
Biological         FakeCatcher (Intel) — rPPG/blood-flow signals
Lip / identity      LipForensics (mouth dynamics), ID-Reveal / identity-aware detectors
Vision transformers + CLIP-based, capsule networks, two-branch (RGB + frequency)
Audio CMs          LFCC-GMM, RawNet2, AASIST (ASVspoof countermeasures)
Multimodal (AV)    joint audio-visual inconsistency (sync + identity)
```

Generalisation is the core research problem: detectors over-fit their training
manipulation and **cross-dataset / cross-method** accuracy drops sharply — report
it explicitly.

## Detection tools & services (sites)

```text
Open benchmark/code   DeepfakeBench (unified training/eval), FF++ repo, ASVspoof baselines
Services / sites      Deepware Scanner, Sensity AI, Reality Defender, Hive Moderation, Intel FakeCatcher
Platform efforts      Microsoft Video Authenticator (2020), content-provenance initiatives (below)
```

## Datasets (cite these)

```text
VIDEO
  FaceForensics++ (FF++)   Rössler et al., ICCV 2019 — 4 manipulation types, the standard baseline
  Celeb-DF (v2)            Li et al., CVPR 2020 — higher visual quality
  DFDC                     Dolhansky et al., 2020 (Facebook) — large, with audio
  DeeperForensics-1.0      Jiang et al., CVPR 2020 — perturbation robustness
  WildDeepfake, ForgeryNet, Google/Jigsaw DFD
AUDIO
  ASVspoof (2019/2021/…)   logical- & physical-access anti-spoofing challenges
  WaveFake                 Frank & Schönherr, 2021 — synthetic-speech detection
AUDIO-VISUAL
  FakeAVCeleb              Khalid et al., 2021 — combined audio+video fakes
  LAV-DF                   localisation (which segments are fake)
```

## Benchmarks & metrics

```text
Video detection   AUC / accuracy; ALWAYS report cross-dataset (train FF++ -> test Celeb-DF/DFDC) generalisation
Audio anti-spoof  EER (equal error rate) + min t-DCF (ASVspoof primary metrics)
Localisation      IoU / AP for temporal segment detection (LAV-DF)
Robustness        accuracy under compression, resolution loss, re-encoding (real-call conditions)
```

## Provenance (the shift from "spot the fake" to "prove the real")

```text
C2PA / Content Credentials   signed capture-to-edit provenance chain
Watermarking                 SynthID (Google DeepMind) and similar for AI-generated media
Why it matters               detection is an arms race; provenance verifies origin instead of hunting artifacts
```

## Defense / process (operational, org side)

```text
Out-of-band verify    call back a KNOWN number / second channel — never authorise on the call alone
Safe word             pre-agreed challenge phrase for sensitive (exec/finance/family) requests
Dual authorisation    two people for payments / vendor-bank changes; no single voice/video approves
Liveness + multimodal  for biometrics; never a voiceprint or single face check as sole factor
Anti-injection         for KYC: detect virtual-camera / stream injection, not just screen-replay
Training              show staff real examples; "recognition != authorisation"
```

## Open problems (thesis directions)

- **Cross-manipulation generalisation** — detectors that survive unseen generators (esp. new diffusion methods).
- **Robustness to real-world degradation** — compression, low bitrate, re-encoding on live calls.
- **Real-time / low-latency** detection for live video-call and KYC pipelines.
- **Camera-injection attacks** vs liveness — the current KYC-bypass frontier.
- **Provenance adoption** — C2PA/watermark coverage, and attacks that strip/forge it.
- **Multimodal fusion** — jointly exploiting audio+visual+physiological cues.

## Key references

```text
Mirsky & Lee (2021)     "The Creation and Detection of Deepfakes: A Survey," ACM Computing Surveys  (cite first)
Tolosana et al. (2020)  "Deepfakes and Beyond: A Survey of Face Manipulation and Fake Detection," Information Fusion
Verdoliva (2020)        "Media Forensics and DeepFakes: An Overview," IEEE JSTSP
Rössler et al. (2019)   FaceForensics++ , ICCV
Li et al. (2020)        Celeb-DF , CVPR  ;  Dolhansky et al. (2020) DFDC
Haliassos et al. (2021) LipForensics , CVPR  ;  Cozzolino et al. (2021) ID-Reveal , ICCV
Ciftci, Demir, Yin      FakeCatcher (rPPG) , IEEE TPAMI
Yan et al. (2023)       DeepfakeBench , NeurIPS Datasets & Benchmarks
ASVspoof consortium     challenge papers (2019/2021/2024) — audio anti-spoofing + t-DCF metric
```

> Pretext/phishing/psychology → **Social Engineering**. Spoofed numbers carrying
> these calls → **Caller ID & SMS Spoofing**. The factors they target → **MFA
> Hacking**. (Verify every citation's exact year/venue/pages before it goes in the
> thesis — I can look these up and format them if web search is on.)

---

<div align="center">

**Author | Gresa Hisa**

</div>
