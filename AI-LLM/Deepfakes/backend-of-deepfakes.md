# Backend of Deepfakes
### The generative AI behind facial and vocal synthesis — technical foundations

*A background/reference treatment of the neural architectures used to synthesise
facial and vocal deepfakes: their training objectives, lineage, trade-offs, and the
properties that later govern detection. Intended as study/background material — cite
the primary sources listed in §12 and write your own synthesis; verify each
reference's exact venue/year before submission.*

---

## 1. Notation & preliminaries

- `x` a data sample (image / audio frame); `x₀` a clean sample; `z` a latent code.
- `pθ`, `qφ` model distributions with parameters θ, φ. `E[·]` expectation.
- `‖·‖` norm (L2 unless stated). `KL(q‖p)` Kullback–Leibler divergence.
- *Identity* = features a face/speaker-recognition model treats as invariant to pose,
  expression, lighting, channel. *Attributes* = everything that varies per frame.

A deepfake generator is a **conditional generative model** `pθ(x | c)` where the
condition `c` encodes identity and/or driving attributes. The engineering problem is
**disentanglement**: isolate identity from attributes so they can be recombined.

## 2. The generative-modeling landscape

Three paradigms, distinguished by *how* they fit `pθ(x)`:

```text
Likelihood / latent-variable   VAEs, autoregressive, normalizing flows
                               explicit (approx.) density; stable training; tend to blur / average
Implicit / adversarial         GANs
                               no density; a discriminator supplies the training signal; sharp but unstable, mode-dropping
Score / diffusion              DDPM, score-SDE, flow matching
                               learn the gradient of log-density (score) or a denoiser; stable AND sharp; slow sampling
```

**The generative trilemma** (Xiao et al. 2022): a model wants (i) high sample
quality, (ii) mode coverage/diversity, (iii) fast sampling — historically you get two.
GANs: quality + speed, weak diversity. VAEs/flows: diversity + speed, weaker quality.
Diffusion: quality + diversity, slow. Deepfake tooling has tracked whichever paradigm
currently best resolves this, which is why it moved AE → GAN → diffusion.

## 3. Building blocks

### 3.1 Convolutional encoder/decoder and the U-Net
Encoders downsample with strided convolutions into a semantic latent; decoders
upsample (transposed conv or resize+conv) back to pixels. The **U-Net** adds skip
connections between matching encoder/decoder scales so fine spatial detail bypasses
the bottleneck — foundational for segmentation *and* for the diffusion denoiser.
(Transposed convolution's periodic overlap is the origin of the GAN "checkerboard"
spectral fingerprint relevant to §6.7 and detection.)

### 3.2 Variational Autoencoder (VAE)
A probabilistic autoencoder. Encoder `qφ(z|x)` outputs a Gaussian over latents;
decoder `pθ(x|z)` reconstructs. Trained by maximising the **Evidence Lower BOund**:

```
log pθ(x) ≥ E_qφ(z|x)[ log pθ(x|z) ] − KL( qφ(z|x) ‖ p(z) )
            └─ reconstruction ─┘       └─ latent regularisation ─┘
```

The **reparameterisation trick** `z = μφ(x) + σφ(x) ⊙ ε, ε∼N(0,I)` makes sampling
differentiable. VAEs alone produce blurry faces (the Gaussian likelihood averages),
but the VAE is the **compression front-end of latent diffusion** (§6.4) — its latent
space is where modern face diffusion actually operates.

### 3.3 Attention and transformers
Self-attention computes `softmax(QKᵀ/√d)V`, letting every position attend to every
other — global context a convolution lacks. **Cross-attention** sets Q from the image
and K,V from a conditioning sequence (text, identity) — the mechanism by which
diffusion models are *conditioned*. The **Diffusion Transformer (DiT)** replaces the
U-Net with a transformer over latent patches and scales better (the backbone of SD3,
Sora-class systems).

### 3.4 Identity and speaker embeddings (the "who")
Deepfakes carry identity in a fixed-length embedding from a recognition network:
- **Faces: ArcFace** (Deng et al. 2019) trains with an **additive angular margin** on
  the hypersphere, so same-identity embeddings cluster tightly and cosine distance is
  a meaningful identity metric — used both to *inject* identity into generators and as
  an *identity loss*.
- **Speakers: x-vectors / d-vectors** (TDNN speaker-verification embeddings) play the
  same role for voice.

### 3.5 Conditioning mechanisms (the "how")
- **Concatenation / input conditioning** — simplest; append `c` to the input.
- **AdaIN** (adaptive instance norm): normalise features, then rescale/shift by
  parameters predicted from `c` — StyleGAN's style injection and SimSwap's identity
  injection.
- **Cross-attention** — diffusion's conditioning path.
- **ControlNet / adapters** — add spatial or image conditioning to a frozen diffusion
  model via trainable side-branches with zero-initialised connections.
- **Classifier-free guidance** — strengthen conditioning at sample time (§6.3).

## 4. Autoencoder face swapping (the original "deepfake")

**Architecture.** One **shared encoder** `E`, two identity-specific **decoders**
`D_A`, `D_B`. Training minimises reconstruction for each identity on its own decoder:

```
L = E_{x∈A} ‖x − D_A(E(x))‖ + E_{x∈B} ‖x − D_B(E(x))‖      (L1/DSSIM + VGG-perceptual)
```

The shared `E` is forced to encode only identity-agnostic attributes (both decoders
rely on it); each `D` memorises one identity. **Swap** = `D_A(E(x_B))`.

**Generalisation trick.** Inputs are **randomly warped** and the target is the
un-warped face, so `E` learns a smooth face manifold rather than memorising frames.

**Pipeline (artifact sources).** detect (RetinaFace) → landmark-align to a template →
autoencode the aligned crop → segment a face **mask** (XSeg) → **colour transfer** →
seamless-blend into the frame → optional super-resolution → temporal smoothing.
Artifacts concentrate at the **blend boundary**, colour-match edge, low-resolution
mouth interior, and **inter-frame flicker** — classical-pipeline failures, not the net.

**Properties.** Train-per-pair (hours–days); quality bounded by data/alignment; the
dominant method for high-fidelity *video* swaps (DeepFaceLab).

## 5. Generative Adversarial Networks

### 5.1 Objective and variants
Two-player min-max between generator `G` and discriminator `D`:

```
min_G max_D  V(D,G) = E_x[log D(x)] + E_z[log(1 − D(G(z)))]
```

Practical variants: **non-saturating** generator loss `−E[log D(G(z))]` (better early
gradients); **WGAN / WGAN-GP** (Wasserstein distance + gradient penalty, more stable);
**hinge** loss (common in modern image GANs). Pathologies: **mode collapse** (G covers
few modes), non-convergence/oscillation, discriminator overpowering.

### 5.2 StyleGAN family
- **StyleGAN** (Karras 2019): a **mapping network** `z→w` yields a disentangled
  intermediate latent; **AdaIN** injects `w` as per-layer "style"; per-pixel **noise**
  adds stochastic detail; **truncation** of `w` toward the mean trades diversity for
  fidelity.
- **StyleGAN2** (2020): replaces AdaIN with **weight demodulation** (removes
  water-droplet artifacts), adds path-length regularisation.
- **StyleGAN3** (2021): **alias-free** redesign for translation/rotation
  **equivariance** (removes "texture sticking" in video).
- **Inversion** (pSp, e4e) projects a real photo into `W+` so it can be edited and
  resynthesised — the route from synthesis to manipulation of real faces.

### 5.3 Face-swap GANs
Inject an **ArcFace identity embedding** so one model swaps arbitrary identities:
- **SimSwap** (Chen 2020): ID injection + **weak feature-matching** to preserve target
  attributes + ArcFace **identity loss**.
- **FaceShifter** (Li 2020): **AEI-Net** with a multi-level attribute encoder and an
  **AAD** generator (adaptive attention denormalization blends ID vs attributes per
  location) + **HEAR-Net** second stage repairing occlusions via reconstruction error.
- Core tension: **identity loss vs attribute fidelity** — the weighting is the craft.
- **Forensic trace:** transposed-conv upsampling → periodic frequency-domain
  fingerprint (the basis of GAN-era detectors; see §6.7 for why diffusion breaks them).

## 6. Diffusion models (current state of the art)

### 6.1 DDPM
**Forward** (fixed) gradually noises `x₀`; closed form at step `t`:

```
x_t = √(ᾱ_t)·x₀ + √(1−ᾱ_t)·ε ,   ε∼N(0,I) ,   ᾱ_t = Πₛ(1−βₛ)
```

**Reverse** (learned) denoises. The simplified training objective (Ho et al. 2020) is
noise prediction:

```
L_simple = E_{t,x₀,ε} ‖ ε − ε_θ(x_t, t) ‖²
```

derived from a variational bound on `log pθ(x₀)` (an ELBO over the Markov chain),
simplified to MSE on the noise.

### 6.2 Score-based / SDE view, and samplers
Equivalently, `ε_θ` estimates the **score** `∇_x log p_t(x)`; generation integrates a
reverse-time **SDE/ODE** (Song et al. 2021), unifying diffusion with score matching.
**Samplers**: DDPM (stochastic, ~1000 steps), **DDIM** (deterministic, 20–50 steps,
enables latent interpolation), **DPM-Solver** (high-order ODE, ~10–20 steps).

### 6.3 Classifier-free guidance
Train jointly with and without the condition (`c` dropped at random); at sampling,
extrapolate:

```
ε̃ = ε_θ(x_t, ∅) + s · ( ε_θ(x_t, c) − ε_θ(x_t, ∅) )      s = guidance scale
```

Larger `s` ⇒ stronger adherence to `c` at some cost to diversity.

### 6.4 Latent Diffusion (Stable Diffusion)
Run diffusion in a **VAE latent** (e.g. 512×512 image → 64×64×4 latent), not pixels —
~1–2 orders of magnitude less compute. Conditioning (CLIP/T5 text embeddings) enters
the U-Net via **cross-attention**. Pixels are recovered by the VAE decoder (whose own
upsampling leaves a *diffusion-era* spectral signature).

### 6.5 Backbones and the flow-matching frontier
U-Net (ResBlocks + self-attention at low resolution + sinusoidal time embedding) →
**DiT** (transformer on latent patches). Newest systems (SD3) use **rectified flow /
flow matching** (Liu 2022; Lipman et al. 2023; Esser et al. 2024): learn a straight
probability-flow ODE from noise to data — fewer sampling steps, often better quality.

### 6.6 Identity conditioning for faces
Base diffusion only takes text, so faces need extra control:
- **ControlNet** — trainable U-Net-encoder copy, zero-conv connections; injects
  spatial control (landmarks, pose, depth).
- **IP-Adapter** — decoupled cross-attention path for an *image/identity* prompt.
- **InstantID** — ArcFace ID embedding + an IdentityNet to reproduce a specific face
  from one reference image.
- **PhotoMaker** — stacks multiple reference embeddings for a robust ID.

### 6.7 Diffusion-specific forensic traces
No transposed-conv checkerboard ⇒ GAN frequency detectors degrade (Corvi et al. 2023).
Diffusion-specific signals replace them, e.g. **DIRE** (Wang et al. 2023): a *real*
image, inverted and regenerated by a diffusion model, changes less than a
diffusion-*generated* one — the reconstruction error discriminates.

## 7. Video: reenactment & talking heads

- **First Order Motion Model** (Siarohin 2019): **unsupervised keypoints** (equivariance
  loss) + **local affine** transforms + a **dense motion network** predicting an
  optical-flow field and an **occlusion mask**; the generator warps source features and
  inpaints the occluded regions.
- **face-vid2vid** (Wang 2021): 3D keypoint decomposition for free-viewpoint head
  control; **Thin-Plate-Spline motion** is a later refinement.
- **Audio-driven**: **Wav2Lip** (Prajwal 2020) trains against a frozen **SyncNet**
  lip-sync expert; **SadTalker** (Zhang 2023) predicts **3DMM** expression/pose
  coefficients from audio, then renders; **EMO** (2024) and successors diffuse the
  frames directly from audio, dropping the explicit intermediate.
- **3D Morphable Models** (3DMM/FLAME) recur as an interpretable intermediate
  (identity + expression + pose bases).

## 8. Audio: voice cloning & conversion

**Two-stage TTS.** text → phonemes → **acoustic model** → mel-spectrogram → **vocoder**
→ waveform.
- Acoustic: **Tacotron2** (attention seq2seq, autoregressive); **FastSpeech2**
  (non-autoregressive, explicit **duration/pitch/energy** predictors).
- Vocoder: **WaveNet** (autoregressive, high quality, slow); **HiFi-GAN** (GAN vocoder
  with **multi-period + multi-scale discriminators** — fast, high fidelity).

**Cloning.** Condition on a **speaker embedding** (SV2TTS: speaker encoder +
synthesizer + vocoder, Jia et al. 2018); **Global Style Tokens** add prosody control.

**Neural-codec language models.** **EnCodec/SoundStream** tokenise audio via **residual
vector quantization**; **VALL-E** (Wang 2023) models those tokens **autoregressively**
(plus a non-AR pass for fine codebooks), cloning **zero-shot from a ~3 s prompt** as an
in-context "language" task. NaturalSpeech 2/3 push quality/robustness further.

**Voice conversion.** Keep content, change timbre: self-supervised **content features**
(**HuBERT/ContentVec**) strip speaker identity, a **speaker embedding** + **F0** restore
target timbre/pitch, a vocoder resynthesises. **RVC** adds FAISS feature retrieval;
**so-vits-svc** is the common singing/VC stack.

**Forensic trace:** fidelity is near-ceiling, so audio anti-spoofing (RawNet2, **AASIST**
graph attention) targets **vocoder phase artifacts and prosody**; ASVspoof evaluates
with **t-DCF**, jointly costing the countermeasure against the speaker-verifier.

## 9. Comparative analysis

```text
Paradigm      Objective              Quality  Diversity  Sampling  Face deepfake exemplar   Detection foothold
Autoencoder   reconstruction (L1/VGG) med      n/a        fast      DeepFaceLab swap         blend/colour seam, flicker
GAN           adversarial            high      low-med    fast      SimSwap, FaceShifter     upsampling freq fingerprint
Diffusion     denoising/score        highest   high       slow*     InstantID, SD face       DIRE / VAE-decoder trace
Flow matching straight-ODE transport highest   high       faster    SD3-class                emerging
Codec LM      token likelihood       high(aud) high       med       VALL-E (voice)           vocoder/prosody artifacts
```
\* fast with DDIM/DPM-Solver/distillation (LCM, consistency models).

## 10. Evaluating generation quality (metrics you'll cite)

```text
Images   FID (Fréchet Inception Distance), IS (Inception Score), precision/recall for GANs,
         LPIPS (perceptual similarity), KID
Identity CSIM / ArcFace cosine similarity (does the swap look like the source?)
Video    + temporal consistency / warping error; FVD (Fréchet Video Distance)
Audio    MOS / naturalness (subjective), speaker-similarity (CSIM), WER via an ASR for intelligibility
```

Reporting note for a thesis: generation metrics (FID↓, CSIM↑) and *detection* metrics
(AUC, EER, t-DCF) answer different questions — keep them distinct, and state the
dataset/generator generation since benchmarks lag generators.

## 11. Why the backend governs detection (the thesis thread)

- The **training paradigm imprints a signature**: adversarial upsampling (GAN
  checkerboard) vs denoising/VAE-decoder (diffusion) vs vocoder phase (audio). A
  detector is, implicitly, a classifier of *generator traces* — hence poor
  cross-generator generalisation.
- **Higher-level/semantic/physiological cues** (lip-sync, rPPG, identity consistency)
  attack what the generator fails to *model* and so transfer better than low-level
  artifact detectors — the organising finding of the detection literature.
- **Video remains largely per-frame generation + smoothing**, so temporal
  inconsistency is the most durable visual tell.
- As generators converge on the trilemma, passive detection's edge erodes → the field
  pivots to **provenance** (C2PA, watermarking) and process controls.

## 12. Key references (verify exact venue/year before citing)

```text
Foundations
  Kingma & Welling (2013)      Auto-Encoding Variational Bayes (VAE)
  Goodfellow et al. (2014)     Generative Adversarial Nets
  Ho, Jain, Abbeel (2020)      Denoising Diffusion Probabilistic Models (DDPM)
  Song et al. (2021)           Score-Based Generative Modeling through SDEs
  Song, Meng, Ermon (2021)     Denoising Diffusion Implicit Models (DDIM)
  Ho & Salimans (2022)         Classifier-Free Diffusion Guidance
  Rombach et al. (2022)        High-Resolution Image Synthesis with Latent Diffusion (Stable Diffusion)
  Peebles & Xie (2023)         Scalable Diffusion Models with Transformers (DiT)
  Lipman et al. (2023)/Liu(2022) Flow Matching / Rectified Flow ; Esser et al. (2024) SD3
  Xiao, Kreis, Vahdat (2022)   Tackling the Generative Learning Trilemma
Faces / GANs
  Karras et al. (2019/2020/2021) StyleGAN / StyleGAN2 / StyleGAN3
  Deng et al. (2019)           ArcFace
  Chen et al. (2020)           SimSwap ;  Li et al. (2020) FaceShifter
  Richardson (2021) pSp ; Tov (2021) e4e  (GAN inversion)
Diffusion face control
  Zhang et al. (2023) ControlNet ; Ye et al. (2023) IP-Adapter ; Wang et al. (2024) InstantID
  Wang et al. (2023) DIRE ; Corvi et al. (2023) detecting diffusion images
Video
  Siarohin et al. (2019) FOMM ; Wang et al. (2021) face-vid2vid
  Prajwal et al. (2020) Wav2Lip ; Zhang et al. (2023) SadTalker ; Tian et al. (2024) EMO
Audio
  Shen et al. (2018) Tacotron2 ; Ren et al. (2021) FastSpeech2
  van den Oord et al. (2016) WaveNet ; Kong et al. (2020) HiFi-GAN
  Jia et al. (2018) SV2TTS ; Snyder et al. (2018) x-vectors
  Défossez et al. (2022) EnCodec ; Zeghidour et al. (2021) SoundStream ; Wang et al. (2023) VALL-E
  Hsu et al. (2021) HuBERT ; Qian et al. (2022) ContentVec
Detection metrics / surveys
  Mirsky & Lee (2021) deepfake survey ; Verdoliva (2020) media forensics overview
  Heusel et al. (2017) FID ; Zhang et al. (2018) LPIPS ; ASVspoof t-DCF papers
```

---

*Scope note: this covers synthesis architectures and the generation→detection link. It
does not include, and should not be used for, producing non-consensual or deceptive
impersonations of real people. For the detection/defense and legal-landscape side, see
the companion deepfake chapter.*

---

<div align="center">

**Author / Gresa Hisa**

</div>
