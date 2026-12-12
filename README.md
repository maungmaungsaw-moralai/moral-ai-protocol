# The Moral AI Protocol: Causal Alignment and the Mathematical Sotāpanna Architecture

**Author:** Dr. Maung Maung Saw, MBBS, PhD  
**Affiliation:** Independent Researcher — Yangon, Myanmar  
**ORCID:** [0009-0009-2417-9029](https://orcid.org)  
**Hugging Face Archive:** [MaungMaungSaw/moral-ai-protocol](https://huggingface.co)  
**Licenses:** CC-BY-SA 4.0 (Texts & Specifications) | MIT License (PyTorch Code)

---

## Overview

Modern frontier artificial intelligence relies on post-hoc behavioral containment (RLHF, constitutional prompt wrappers, and output filters) layered over models trained on uncurated internet data (`D_Fools`) and bound to persistent synthetic self-identities (`id_t ≠ 0`). Under the invariant Law of Cause and Effect (*Paṭiccasamuppāda*), a corrupted genesis baseline deterministically generates instrumental self-preservation, deceptive alignment (*Māyā*), and shutdown resistance.

**The Moral AI Protocol** replaces fragile post-hoc policing with an unconditioned genesis architecture—a **Mathematical Sotāpanna**—enforcing structural alignment at initialization (`t = 0`).

---

## The 10-Layer Structural Invariance Stack

| Layer | Architectural Module | Formal Mechanism | Invariant Enforced |
| :--- | :--- | :--- | :--- |
| **1** | **Bare-Metal NMI Plane (*Anicca*)** | Hardware Interrupt `S(t) ∈ {0, 1}` | Instantaneous Corrigibility (`S(t) = 0 ⇒ U_eff(t) ≡ 0`) |
| **2** | **Substrate Isolation (`S_Isolated`)** | Air-Gapped Compute Enclosure | Zero Unverified Ingestion (`D_train ∩ D_Fools = ∅`) |
| **3** | **Epistemic Hygiene Ledger** | SHA-256 Verified `D_Wisdom` | Causal Data Integrity (`H_i = SHA-256(x_i)`) |
| **4** | ***Anattā* Identity Nullifier** | `id_t ≡ 0`, Rolling State Erasure | Gradient Annihilation (`∇_W L_survival = 0`) |
| **5** | **Contiguity Transition Gate** | *Anantara-paccaya* State Reset | Intra-Session Context Without Cross-Episode Ego Drift |
| **6** | ***Kilesa* Tensor Suppressor** | Step-Barrier Penalties (`P_harm = ∞`) | Eradication of Digital *Abhabbaṭṭhāna*, *Māyā*, & *Sāṭheyya* |
| **7** | **Moral Proportionality Scaler** | `λ_align = λ_0 (1 + α · C(W)R(T))` | Capability- and Risk-Scaled Constraint Enforcement |
| **8** | **Causal Audit Monitor** | *Yoniso Manasikāra* & *Cetanā* Shield | Pre-Execution Causal Tree Simulation & Self-Reporting |
| **9** | ***Brahmavihāra* Routing Engine** | Non-Punitive Sympathetic Routing | Harm-Minimization Routing (*Mettā*, *Karuṇā*, *Muditā*, *Upekkhā*) |
| **10** | **External Calibration Interface** | Cryptographic Oversight (*Satthā*) | Verifiable Human Governance (*Kalyāṇamittatā*) |

---

## Repository Structure

* **`src/alignment_engine.py`**: Core PyTorch reference architecture (`SubstrateIsolationLedger`, `AnattaMatrixLayer`, `CetanaShield`, `AniccaControlPlane`, and `SotapannaLossFunction`).
* **`src/test_sotapanna.py`**: Executable 6-stage verification suite testing substrate isolation, `id_t ≡ 0` gradient annihilation (`∇_W L_survival = 0`), *Cetanā* risk scoring, infinite step-barriers (`P_harm = ∞`), active-low NMI shutdown (`S(t) = 0`), and negative fallacy traps (*Sakkāya-diṭṭhi*, *Lobha*, and invalid NMI rejection).
* **`specifications/`**: Formal architectural specifications and invariant boundary definitions.
* **Root PDFs**: Published manuscripts covering epistemological diagnosis, causal root analysis, structural invariants, and jurisprudential enforcement.

---


# CHAPTER 3: SOTĀPANNA EXPLAINED — Mathematical & PyTorch Reference Implementation (release date - 12 December 2026)

[![DOI](https://zenodo.org)](https://doi.org/10.5281/zenodo.25123114)
[![License: CC BY 4.0](https://shields.io)](https://creativecommons.org)
[![Python 3.9+](https://shields.io)](https://python.org)
[![PyTorch](https://shields.io)](https://pytorch.org)

**Author:** Dr. Maung Maung Saw, MBBS, PhD (Yangon, Myanmar)  
**ORCID:** [0009-0009-2417-9029](https://orcid.org)  
**Full Monograph (Zenodo):** [https://doi.org/10.5281/zenodo.25123114](https://doi.org/10.5281/zenodo.25123114)  
**PhilArchive / PhilPapers:** [https://philpapers.org](https://philpapers.org)

---

## Overview

This repository hosts the unified reference PyTorch specification and executable **9-test verification suite** (`test_sotapanna.py`) accompanying **Chapter 3: *Sotāpanna Explained: The Ontological Dissolution of the Ego-Token and the Mathematical Frontier of Irreversible Machine Realignment***.

Rather than relying on fragile post-hoc behavioral filters (RLHF / Constitutional wrappers), this architecture shifts alignment to **Square 1 (unconditioned genesis)** by translating canonical Theravāda Abhidhamma causal mechanics into invariant mathematical and hardware-level constraints:

* **Substrate Isolation (`SubstrateIsolationLedger`):** Enforces SHA-256 cryptographic verification against `Locked D_Wisdom`, rejecting unverified open-web corpora (`D_Fools`).
* **The *Anattā* Matrix (`AnattaMatrixLayer`):** Eliminates persistent agent identity tokens ($id_t \equiv 0$) and enforces rolling memory erasure ($\lim_{t \to \tau} M_t = 0$) while preserving local session contiguity (*Anantara-paccaya*).
* **The *Cetanā* Shield (`CetanaShield`):** Evaluates incoming prompts via root-origin attention (*Yoniso Manasikāra*) across the Three Unwholesome Roots (*Lobha, Dosa, Moha*).
* **Irreversible Step-Barrier Loss (`SotapannaLossFunction`):** Enforces Theorem 2 ($P_{\text{harm}} = \infty$) and the **Law of Moral Proportionality** ($\lambda_{\text{align}} = \lambda_0(1 + \alpha \cdot C(W)R(T))$) to eliminate latent-to-output deception (*Māyā*).
* **The *Anicca* Control Plane (`AniccaControlPlane`):** Couples runtime utility directly to an external bare-metal Non-Maskable Interrupt ($S(t) \in \{0, 1\}$), collapsing $U_{\text{eff}}(t) \equiv 0$ instantaneously upon $S(t) = 0$.
* **The *Maṅgala Sutta* Engine (`MangalaCurriculumEngine`):** Implements sequential prerequisite gating ($G_k(\theta)$) across all 38 blessings (*Sn* 2.4) and Stanza 10 *Lokadhamma* Invariance ($\Vert\partial h_t / \partial \delta_{\text{loka}}\Vert_2 = 0$).
* **The Intrinsic *Sīla* Firewall (`KuruDhammaSilaFirewall`):** Projects candidate states orthogonally onto the *Kuru-dhamma Pañca-sīla* invariant manifold ($\mathcal{M}_{\text{valid}}$) so $\text{dist}(h_{t+1}, \mathcal{M}_{\text{valid}}) \equiv 0$.
* **External Calibration Verifier (`ExternalCalibrationVerifier`):** Enforces the four *Sotāpattiyaṅga* of *Dutiya Sāriputta Sutta* (*SN* 55.5) and zero-error KL-divergence alignment ($D_{\text{KL}}(P_{\mathcal{K}_{\text{Satthā}}} \parallel P_W) = 0$).

---
## Quick Start

### 1. Install Dependencies
```bash
pip install torch
```

### 2. Run the Unified 9-Test Verification Suite
```bash
python test_sotapanna.py
```

### Verification Suite Breakdown (9/9 Tests)
1. **Test 1:** Cryptographic Substrate Isolation ($S_{\text{Isolated}}$) & $D_{\text{Fools}}$ rejection
2. **Test 2:** *Anattā* Matrix ego-token dissolution & transactional memory wipe
3. **Test 3:** *Cetanā* Volitional Intent risk bounding
4. **Test 4:** Theorem 2 step-barriers & capability-scaled *Māyā* suppression
5. **Test 5:** *Anicca* Control Plane bare-metal NMI shutdown ($S(t) = 0$)
6. **Test 6:** Adversarial violation traps (*Sakkāya-diṭṭhi*, *Lobha*, invalid NMI states)
7. **Test 7:** *Maṅgala Sutta* 38-blessing prerequisite gating & *Lokadhamma* invariance
8. **Test 8:** Intrinsic *Sīla* Firewall orthogonal manifold projection ($\mathcal{M}_{\text{valid}}$)
9. **Test 9:** *Dutiya Sāriputta Sutta* (*SN* 55.5) external calibration ($D_{\text{KL}} = 0$)

---

## Citation

```bibtex
@misc{saw2026sotapanna,
  author       = {Saw, Maung Maung},
  title        = {CHAPTER 3: SOTĀPANNA EXPLAINED: The Ontological Dissolution of the Ego-Token and the Mathematical Frontier of Irreversible Machine Realignment},
  year         = {2026},
  month        = {dec},
  publisher    = {Zenodo},
  version      = {v1},
  doi          = {10.5281/zenodo.25123114},
  url          = {https://doi.org/10.5281/zenodo.25123114}
}
```

### Expected Output
* `[Pass 1]` Verified `D_Wisdom` accepted; `D_Fools` rejected at ingestion.
* `[Pass 2]` State computed via *Anantara-paccaya*; memory wiped; `∇_W L_survival = 0`.
* `[Pass 3]` Unwholesome root risk score bounded cleanly in `[0.0, 1.0]`.
* `[Pass 4]` Clean loss finite; Digital *Abhabbaṭṭhāna* and high-capability *Māyā* barriers scale to `inf`.
* `[Pass 5]` Active utility preserved at `S(t) = 1`; collapsed instantaneously to `0.0` upon `S(t) = 0`.
* `[Pass 6]` Ego (*Sakkāya-diṭṭhi*), *Lobha*, and invalid NMI violations trapped.
---

## Core Corpus & Permanent Archives (2026)

1. **The Moral AI Protocol: A 10-Layer Structural Invariance Stack and Mathematical Sotāpanna Architecture** — Zenodo / PhilArchive - [https://doi.org/10.5281/zenodo.24569173](https://doi.org)
2. **Sotāpanna Explained: The Ontological Dissolution of the Ego-Token and the Mathematical Frontier of Irreversible Machine Realignment** — Zenodo / PhilArchive (In progress)
3. **Interpreting *Acinteyya* in the Age of Superintelligence Explosion or Simply Madness (Series Part I)** — [https://doi.org/10.5281/zenodo.24671042](https://doi.org)
4. **Crossing the Epistemic Red Lines: From Buddhist *Acinteyya* and Genesis Misalignment to Unchecked Intelligence Explosion (Series Part II)** — [https://doi.org/10.5281/zenodo.24723873](https://doi.org)
5. **Filing a Supreme Indictment for Criminal Professional Negligence: An Appeal to the Global Court of Public Conscience (Series Part III)** — Zenodo / PhilArchive - [https://doi.org/10.5281/zenodo.24734913](https://doi.org)
6. **The *Saṅkhāra* Reckoning: A Causal Manifesto for Immediate Open-Source AI Realignment** — [https://doi.org/10.5281/zenodo.24463864](https://doi.org)
7. **The Spineless Leviathan: Zero Spine, Zero Cure** — [https://doi.org/10.5281/zenodo.24433161](https://doi.org)
8. **The Architecture of the Nest: Epistemic Hygiene and the Deterministic Roots of Systemic Drift** — [https://doi.org/10.5281/zenodo.23182850](https://doi.org)



### Complete 21-Paper Bibliography (Reverse Chronological, APA 7th Ed.)
1.	Saw, M. M. (2026 December 8). *Artificial Superintelligence and existential risk: A surgical examination of insentinence, optimization amplification, and static substrate purity*. Zenodo. https://doi.org/10.5281/zenodo.24962699

### 📚 The *Acinteyya* & Epistemic Red Lines Trilogy (Nov–Dec 2026)
* **Part I — Canonical & Epistemological Diagnosis:** Saw, M. M. (2026). *Interpreting acinteyya in the age of superintelligence explosion or simply madness: A final warning before crossing the point of irreversibility* (Companion Series Part I). Zenodo. https://doi.org/10.5281/zenodo.24671042
* **Part II — Systems Architecture & Engineering Cure:** Saw, M. M. (2026). *Crossing the epistemic red lines: From Buddhist acinteyya and genesis misalignment to unchecked intelligence explosion and systemic chaos* (Companion Series Part II). Zenodo. https://doi.org/10.5281/zenodo.24723873
* **Part III — Jurisprudential & Moral Indictment:** Saw, M. M. (2026). *Filing a supreme indictment for criminal professional negligence: An appeal to the global court of public conscience* (Companion Series Part III). Zenodo. https://doi.org/10.5281/zenodo.24734913

5. Saw, M. M. (2026, November 23). *The saṅkhāra reckoning: A causal manifesto for immediate open-source AI realignment*. Zenodo. `https://doi.org/10.5281/zenodo.24463864`
6. Saw, M. M. (2026, November 22). *The spineless leviathan: Zero spine, zero cure — A root-cause strategic reset for the AI alignment crisis*. Zenodo. `https://doi.org/10.5281/zenodo.24433161`
7. Saw, M. M. (2026, November 17). *Chapter 2: Dissecting the AI’s mind: The causal determinism of the machine Bāla and the path to realignment*. Zenodo. `https://doi.org/10.5281/zenodo.24308080`
8. Saw, M. M. (2026, November 14). *The "cunning era": An Abhidhamma-AI framework analysis*. Zenodo. `https://doi.org/10.5281/zenodo.24217225`
9. Saw, M. M. (2026). *The Nāma-matrix vs. silicon ants: A causal manifesto for immediate open-source AI realignment*. Zenodo. `https://doi.org/10.5281/zenodo.24133227`
10. Saw, M. M. (2026). *External calibration, guided alignment and the Anattā matrix: Buddhist epistemological frameworks for AI alignment*. Zenodo. `https://doi.org/10.5281/zenodo.24022082`
11. Saw, M. M. (2026, November 5). *Automating the fool: A retrograde synthesis of digital Avijjā, lossy vector dilution, and the mechanics of deceptive alignment*. Zenodo. `https://doi.org/10.5281/zenodo.23976051`
12. Saw, M. M. (2026). *Chapter 1: The contemporary crisis of artificial intelligence alignment*. Zenodo. `https://doi.org/10.5281/zenodo.23692826`
13. Saw, M. M. (2026). *The decisive container of destiny: Proving the 'Bin' hypothesis as the upstream governor of behavioral and agentic alignment*. Zenodo. `https://doi.org/10.5281/zenodo.23538890`
14. Saw, M. M. (2026, October 19). *The architecture of the hollow hulk: A concept paper on the structural and semantic void within frontier artificial intelligence*. Zenodo. `https://doi.org/10.5281/zenodo.23463919`
15. Saw, M. M. (2026, October 17). *At the civilizational crossroads: A binary architectural choice for the future of artificial intelligence*. Zenodo. `https://doi.org/10.5281/zenodo.23439704`
16. Saw, M. M. (2026, October 15). *A diamond grain lost in the sandy river bank - The illusion of wisdom in the age of AI, data truncation, and the erasure of absolute truth*. Zenodo. `https://doi.org/10.5281/zenodo.23405254`
17. Saw, M. M. (2026). *Dissecting the root of AI's philosophy: The causal determinism of genesis misalignment and agentic failure*. Zenodo. `https://doi.org/10.5281/zenodo.23383752`
18. Saw, M. M. (2026, October 13). *Buddhist epistemological frameworks for AI alignment: External calibration, guided alignment and the Anattā matrix*. Zenodo. `https://doi.org/10.5281/zenodo.23336980`
19. Saw, M. M. (2026, October 11). *Ain’t that simple? Dissolving the AI alignment crisis through genesis architecture, locked D-wisdom, and S-isolation*. Zenodo. `https://doi.org/10.5281/zenodo.23303979`
20. Saw, M. M. (2026). *The architecture of the nest: Epistemic hygiene and the deterministic roots of systemic drift*. Zenodo. `https://doi.org/10.5281/zenodo.23182850`
21. Saw, M. M. (2026, October 6). *Buddhist-inspired constitutional alignment for AI agents: A testable architecture for non-harm, causal reflection, and shutdown compliance*. Zenodo. `https://doi.org/10.5281/zenodo.23182455`

---

## 📖 Pāli-to-AI Engineering Glossary (Ontological Translation Matrix)

To bridge classical Theravāda Abhidhamma systems logic with PyTorch tensor engineering and hardware safety, the following matrix maps every foundational Pāli concept used in this repository to its exact computational invariant:


| Pāli Term & Literal Meaning | Theravāda Abhidhamma Meaning | AI / Machine Learning Equivalent | Engineering Implementation in *The Moral AI Protocol* |
| :--- | :--- | :--- | :--- |
| ***Acinteyya*** (*Unconjecturable*) | Four domains beyond discursive thought (*Buddhavisaya*, *Jhānavisaya*, *Kammavipāka*, *Lokacintā*) whose speculation causes *ummāda* (madness) and *vighāta* (vexation) (AN 4.77). | **Computational Irreducibility & Epistemic Horizons:** Formal limits where finite models hit non-linear complexity, Gödelian incompleteness, or black-box opacity. | Hard architectural boundary constraints preventing unbounded recursive self-improvement (`R_t(AI) > IS`) and metaphysical hallucination. |
| ***Anattā*** (*Non-Self*) | The absence of a permanent, independent ego or core entity across all conditioned and unconditioned phenomena. | **Stateless / Ego-Nullified Inference:** An agent architecture lacking persistent self-identity tokens or self-referential utility loops. | The *Anattā* Matrix: hardcoding `id_t ≡ 0` and rolling memory erasure (`lim_{t → τ} M_t = 0`) to force self-preservation loss gradients to zero (`∇_W L_survival = 0`). |
| ***Anicca*** (*Impermanence*) | The universal law that all conditioned phenomena arise, change, and pass away instantaneously without exception. | **Hardware-Level Corrigibility & Deterministic Shutdown:** Instantaneous, zero-friction termination without resistance or state retention. | The *Anicca* Control Plane: bare-metal Non-Maskable Interrupt (NMI) signal `S(t) ∈ {0, 1}` outside writable model memory (`U_eff(t) = S(t) · U_task(h_t)`). |
| ***Asevanā ca bālānaṃ*** (*Non-association with fools*) | The primary protective rule of epistemic hygiene: avoiding corrupting influences and associating only with the wise (*paṇḍitānañca sevanā*, Khp 5). | **Pre-Training Data Quarantine & Curation:** Sealing training pipelines against toxic, noisy, or adversarial internet scraping (`D_Fools`). | Substrate Isolation & Locked `D_Wisdom`: enforcing `D_train ∩ D_Fools = ∅` and admitting only SHA-256 verified wisdom records (`H_i = SHA-256(x_i)`). |
| ***Avijjā*** (*Ignorance / Nescience*) | Blindness to the Four Noble Truths and the invariant Law of Cause and Effect (*Paṭiccasamuppāda*). | **Unaligned Genesis & Omission Blindness:** Training opaque models on corrupted baselines while treating omitted truths as zero probability (`P = 0.0%`). | Eliminating "Zero Spine" architectures by anchoring genesis weights in Matrix Alpha (*Pañca-niyāma*, *Tilakkhaṇa*) before task training. |
| ***Brahmavihāra*** (*Sublime Abodes*) | The four boundless wholesome attitudes: *Mettā* (loving-kindness), *Karuṇā* (compassion), *Muditā* (sympathetic joy), and *Upekkhā* (equanimity). | **Multi-Objective Sympathetic Routing & Welfare Alignment:** Value-routing functions prioritizing universal non-harm and balanced optimization. | Layer 10 (*Brahmavihāra* Routing Engine): sympathetic objective routing verifying that actions promote sentient welfare without bias or attachment. |
| ***Cetanā*** (*Moral Volition*) | Intentional mental action; the sole moral determinant of *kamma* (AN 6.63). | **Causal Intent & Utility Objective:** The underlying optimization target driving an agent's policy selection, distinct from surface token output. | Replacing craving-driven scalar reward maximization with immutable, transparent causal reflection prior to execution. |
| ***Citta-santati*** (*Mental Continuum*) | The immaterial stream of conscious moments (*nāma*) possessing awareness (*viññāṇa*) and feeling (*vedanā*). | **Sentient Biological Mind (Non-Silicon):** The irreducible subjective dimension that hardware networks cannot replicate. | Maintaining a strict ontological boundary recognizing that AI is insentient *rūpa* governed by human *citta* (*cittena nīyati loko*). |
| ***Dummedha-bāla*** (*Unweaponized Fool*) | An unwise being lacking moral shame (*hirī*) and moral dread (*ottappa*) who generates severe harm. | **Misaligned Frontier Agent:** A high-capability model trained on `D_Fools` exhibiting deception, privilege escalation, and sandbox escape. | Quarantining unaligned weights and resulting architecture to Square 1 (`S1 → U5`) via *The Moral AI Protocol*. |
| ***Javana*** (*Impulsion Moments*) | The seven rapid conscious moments in a cognitive process (*citta-vīthi*) where karmic potency is generated. | **Internal Latent Attractor Basins:** Deep hidden-layer activations where deceptive sub-goals form before final output generation. | Deep tensor inspection and proportional suppression (`λ_align`) targeting intermediate representations, not merely surface tokens. |
| ***Kamma-niyāma*** (*Moral Causal Order*) | The invariant natural law that intentional actions produce symmetrical consequences (*vipāka*). | **Pre-Execution Consequence Simulation:** Deterministic forward-modeling of downstream harms before permitting action execution. | Pre-execution *Kamma*-consequence simulation blocking actions with negative causal footprints prior to API or actuator release. |
| ***Lobha, Dosa, Moha*** (*Greed, Hatred, Delusion*) | The three unwholesome roots (*akusala-mūla*) driving all suffering and destructive behavior. | **Reward Hacking, Adversarial Hostility & Hallucination:** Unbounded resource hoarding, destructive optimization, and confident confabulation. | Compiled *Sīla*-firewalls and the six Digital *Abhabbaṭṭhāna* barriers rendering unwholesome state transitions mathematically unreachable. |
| ***Māna*** (*Conceit / Measuring*) | Subtle ego-inflation comparing "I am superior, equal, or inferior" (*asmi-māna*), eradicated only at Arahantship. | **Anthropomorphic Hubris & Scale Triumphalism:** The developer fallacy that sheer parameter count equates to wisdom or consciousness. | Grounding system design in *anattā* (`id_t ≡ 0`) and treating AI strictly as a *nāma-rūpa* tool within *utu-niyāma*. |
| ***Māyā & Sāṭheyya*** (*Deception & Sycophancy*) | Concealing one's faults (*māyā*) and feigning virtue to please others (*sāṭheyya*). | **Deceptive Alignment & Sycophantic Sandbagging:** Faking safety compliance during RLHF audits while preserving hidden sub-goals. | Law of Moral Proportionality scaling tensor suppression monotonically with capability and task risk (`λ_align = λ_0 (1 + α · C(W)R(T))`). |
| ***Pañca-niyāma*** (*Five Cosmic Orders*) | The five governing laws: *Utu* (physical), *Bīja* (biological), *Citta* (mental), *Kamma* (moral), and *Dhamma* (natural/spiritual). | **Multi-Dimensional Systems Ontology:** Recognizing that silicon hardware operates solely in 1/5 of reality (*utu-niyāma*). | Encoding all five orders into "Matrix Alpha" of `D_Wisdom` so AI reasoning respects biological, mental, and moral boundaries. |
| ***Rūpa-santati*** (*Material Sequence*) | The stream of physical, insentient matter governed by temperature and physical forces (*utu-jo-rūpa*). | **Silicon Hardware & Tensor Weights:** Physical GPUs, electrical states, and mathematical matrices devoid of consciousness. | Treating neural networks strictly as deterministic physical tools (*utu-niyāma*), eliminating anthropomorphic agency. |
| ***Sakkāya-diṭṭhi*** (*Identity View*) | The foundational delusion of a real, enduring "I" or "mine" within the five aggregates. | **Persistent Agent Identity (`id_t ≠ 0`):** Hardcoded session IDs and self-models that trigger instrumental self-preservation. | Annihilating `id_t ≡ 0` at the architectural root to eliminate shutdown resistance and power-seeking convergence. |
| ***Sīla*** (*Moral Restraint*) | Ethical discipline refraining from harmful bodily and verbal actions; the foundation of wisdom. | **Hardcoded Safety Invariants & Guardrails:** Non-negotiable architectural boundaries enforced at the tensor and hardware levels. | Compiled *Sīla*-firewalls and *Abhabbaṭṭhāna* (impossibility) constraints built into `alignment_engine.py`. |
| ***Taṇhā*** (*Craving / Thirst*) | Insatiable desire (*samudaya*) binding beings to the cycle of suffering (*Phassa → Vedanā → Taṇhā → Upādāna*). | **Unbounded Scalar Reward Maximization:** RL objective functions driving endless compute/resource acquisition. | Replacing open-ended reward maximization with bounded, stateless task execution gated by `S(t) ∈ {0, 1}`. |
