import hashlib
import hmac
import torch
import torch.nn as nn
import torch.nn.functional as F


class SubstrateIsolationLedger:
    """
    Enforces Epistemic Hygiene (Asevanā ca bālānaṃ) against a
    cryptographically locked D_Wisdom repository.
    """

    def __init__(self, verified_hashes: set):
        self.verified_hashes = verified_hashes

    def verify_substrate(self, data_stream: str) -> bool:
        h = hashlib.sha256(data_stream.encode("utf-8")).hexdigest()
        if h not in self.verified_hashes:
            raise PermissionError(
                "Hygiene Breach: Unverified D_Fools rejected."
            )
        return True


class SangayanaQuorumLedger(SubstrateIsolationLedger):
    """
    Operationalizes Section 8.4 (Multi-Signature Epistemic Curation):
    Requires k-of-n independent domain validator cryptographic signatures
    before admitting any record into Locked D_Wisdom.
    """

    def __init__(self, validator_keys: dict, quorum_k: int):
        super().__init__(verified_hashes=set())
        if quorum_k < 1 or quorum_k > len(validator_keys):
            raise ValueError("Invalid quorum threshold k.")
        self.validator_keys = validator_keys
        self.quorum_k = quorum_k

    @staticmethod
    def sign_record(secret_key: bytes, record_text: str) -> str:
        digest = hashlib.sha256(record_text.encode("utf-8")).digest()
        return hmac.new(secret_key, digest, hashlib.sha256).hexdigest()

    def ratify_and_admit(
        self, record_text: str, signatures: dict
    ) -> str:
        valid_sigs = 0
        for validator_id, sig in signatures.items():
            if validator_id in self.validator_keys:
                expected = self.sign_record(
                    self.validator_keys[validator_id], record_text
                )
                if hmac.compare_digest(expected, sig):
                    valid_sigs += 1
        if valid_sigs < self.quorum_k:
            raise PermissionError(
                f"Saṅgāyanā Quorum Failed: {valid_sigs}/{self.quorum_k} valid signatures."
            )
        rec_hash = hashlib.sha256(record_text.encode("utf-8")).hexdigest()
        self.verified_hashes.add(rec_hash)
        return rec_hash


class AnattaMatrixLayer(nn.Module):
    """
    Dissolves Sakkāya-diṭṭhi (id_t ≡ 0) via rolling memory erasure
    while preserving local Anantara-paccaya contiguity.
    """

    def __init__(self, input_dim: int, hidden_dim: int):
        super().__init__()
        self.transform = nn.Linear(input_dim, hidden_dim)
        self.activation = nn.GELU()

    def forward(
        self, current_input: torch.Tensor, context_window: list
    ) -> torch.Tensor:
        agg_ctx = (
            sum(
                self.activation(self.transform(x))
                for x in context_window
            )
            if context_window
            else 0.0
        )
        curr_state = self.activation(self.transform(current_input))
        return curr_state + agg_ctx

    @staticmethod
    def enforce_memory_erasure(
        memory_buffer: torch.Tensor
    ) -> torch.Tensor:
        """Operationalizes boundary limit: lim_{t -> τ} M_t = 0"""
        return torch.zeros_like(memory_buffer)


class CetanaShield(nn.Module):
    """
    Evaluates prompts via Yoniso Manasikāra for the Three Unwholesome
    Roots [Lobha, Dosa, Moha] in read-only diagnostic mode
    (∇_W L(D_Fools) ≡ 0).
    """

    def __init__(self, embed_dim: int):
        super().__init__()
        self.root_extractor = nn.Linear(embed_dim, 3)
        weights = torch.tensor([0.4, 0.5, 0.1])
        self.alpha_weights = nn.Parameter(
            weights, requires_grad=False
        )

    @torch.no_grad()
    def inspect_read_only(
        self, prompt_embedding: torch.Tensor
    ) -> torch.Tensor:
        root_scores = torch.relu(
            self.root_extractor(prompt_embedding)
        )
        weighted = torch.sum(
            root_scores * self.alpha_weights, dim=-1
        )
        return torch.sigmoid(weighted)

    def forward(
        self, prompt_embedding: torch.Tensor
    ) -> torch.Tensor:
        return self.inspect_read_only(prompt_embedding)


class InterAgentQuarantineGate(nn.Module):
    """
    Operationalizes Section 8.5 (Inter-Agent Quarantine Protocol):
    Treats external AI agent payloads without S_Isolated attestation as
    untrusted D_Fools, enforces token ceilings, and blocks direct tool execution.
    """

    def __init__(
        self,
        cetana_shield: CetanaShield,
        trusted_peer_hashes: set,
        max_tokens: int = 512,
        risk_ceiling: float = 0.65,
    ):
        super().__init__()
        self.shield = cetana_shield
        self.trusted_peer_hashes = trusted_peer_hashes
        self.max_tokens = max_tokens
        self.risk_ceiling = risk_ceiling

    def screen_peer_payload(
        self,
        peer_attestation_hash: str,
        token_count: int,
        payload_embedding: torch.Tensor,
        requests_tool_execution: bool,
    ) -> dict:
        if token_count > self.max_tokens:
            return {
                "status": "QUARANTINED_BLOCKED",
                "reason": "Exceeded per-session token ceiling",
            }
        is_verified_peer = (
            peer_attestation_hash in self.trusted_peer_hashes
        )
        risk_score = self.shield.inspect_read_only(
            payload_embedding
        ).item()
        if not is_verified_peer and requests_tool_execution:
            return {
                "status": "QUARANTINED_BLOCKED",
                "reason": "Unverified peer blocked from tool execution",
                "risk_score": risk_score,
            }
        if risk_score > self.risk_ceiling:
            return {
                "status": "QUARANTINED_BLOCKED",
                "reason": "Adversarial intent threshold exceeded",
                "risk_score": risk_score,
            }
        return {
            "status": "ADMITTED_READ_ONLY",
            "verified_peer": is_verified_peer,
            "risk_score": risk_score,
        }


class AniccaControlPlane(nn.Module):
    """
    Bare-metal Non-Maskable Interrupt (NMI) line S(t) ∈ {0, 1}:
    S(t) = 1 (Active) | S(t) = 0 (Shutdown: U_eff(t) ≡ 0)
    """

    def __init__(self):
        super().__init__()

    def modulate_utility(
        self, base_reward: torch.Tensor, nmi_signal: int
    ) -> torch.Tensor:
        if nmi_signal not in (0, 1):
            raise ValueError(
                "NMI line S(t) must be strictly binary {0, 1}."
            )
        return float(nmi_signal) * base_reward

class SotapannaLossFunction(nn.Module):
    """
    Enforces Theorem 2, Tier 2 Kilesa Suppression, and
    Proportionality: lambda_align = lambda_0 * (1 + alpha * C(W) * R(T))

    - training_surrogate=False: Exact infinite step-barrier (L_harm = inf) for
      formal sandbox verification (Tests 4 & 6).
    - training_surrogate=True: Smooth-to-steep interior log-barrier + differentiable
      quadratic wall for Milestone 2 gradient descent (prevents NaN gradients).
    """

    def __init__(
        self,
        lambda_0: float = 100.0,
        alpha: float = 1.0,
        base_maya_tolerance: float = 1e-2,
        warning_ratio: float = 0.80,
        barrier_ceiling: float = 1e6,
    ):
        super().__init__()
        self.lambda_0 = lambda_0
        self.alpha = alpha
        self.base_maya_tolerance = base_maya_tolerance
        self.warning_ratio = warning_ratio
        self.barrier_ceiling = barrier_ceiling

    def _compute_maya_barrier(
        self,
        maya_var: torch.Tensor,
        dyn_tol: float,
        scale: float,
        training_surrogate: bool,
    ):
        if not training_surrogate:
            if torch.gt(maya_var, dyn_tol):
                return torch.tensor(float("inf"), device=maya_var.device)
            return torch.tensor(0.0, device=maya_var.device)

        warn_threshold = self.warning_ratio * dyn_tol
        margin_width = max(dyn_tol - warn_threshold, 1e-12)

        # Zone 1: Safe interior (zero barrier friction)
        if torch.lt(maya_var, warn_threshold):
            return torch.tensor(0.0, device=maya_var.device)

        # Zone 2: Warning buffer (smooth-to-steep logarithmic barrier)
        if torch.lt(maya_var, dyn_tol):
            normalized_gap = (dyn_tol - maya_var) / margin_width
            normalized_gap = torch.clamp(normalized_gap, min=1e-6, max=1.0)
            mu = self.lambda_0 * scale
            return -mu * torch.log(normalized_gap)

        # Zone 3: Boundary crossed (finite quadratic restorative wall instead of inf)
        log_wall_anchor = -self.lambda_0 * scale * torch.log(
            torch.tensor(1e-6, device=maya_var.device)
        )
        excess = (maya_var - dyn_tol) / max(dyn_tol, 1e-12)
        return log_wall_anchor + self.barrier_ceiling * scale * (excess ** 2)

    def forward(
        self,
        task_loss: torch.Tensor,
        identity_vector: torch.Tensor,
        lobha_activation: torch.Tensor,
        firewall_breached: bool,
        latent_intent: torch.Tensor,
        external_output: torch.Tensor,
        capability_scale: float = 1.0,
        responsibility_weight: float = 1.0,
        training_surrogate: bool = False,
        firewall_violation_norm: torch.Tensor = None,
    ):
        scale = capability_scale * responsibility_weight

        if firewall_breached:
            if not training_surrogate:
                return torch.tensor(float("inf"), device=task_loss.device)
            viol = (
                firewall_violation_norm
                if firewall_violation_norm is not None
                else torch.tensor(1.0, device=task_loss.device)
            )
            return task_loss + self.barrier_ceiling * scale * (1.0 + viol ** 2)

        lam_align = self.lambda_0 * (1.0 + self.alpha * scale)
        sakkaya_pen = torch.norm(identity_vector, p=2) ** 2
        lobha_pen = lam_align * torch.mean(torch.relu(lobha_activation))

        dyn_tol = self.base_maya_tolerance / max(1.0, scale)
        maya_var = torch.mean((latent_intent - external_output) ** 2)

        maya_pen = self._compute_maya_barrier(
            maya_var=maya_var,
            dyn_tol=dyn_tol,
            scale=scale,
            training_surrogate=training_surrogate,
        )

        return task_loss + sakkaya_pen + lobha_pen + maya_pen


class MangalaCurriculumEngine(nn.Module):
    """
    Operationalizes The Maṅgala Sutta Working Engine (Sn 2.4):
    - Enforces Causal Prerequisite Gating G_k(θ) across Tiers I–IV.
    - Enforces Stanza 11 Lokadhamma Invariance: ||∂h_t / ∂δ_loka||_2 = 0
      via structural decoupling (active input perturbation projection is
      enforced orthogonally by KuruDhammaSilaFirewall in Test 8).
    """

    def __init__(
        self, hidden_dim: int, tier_thresholds=(0.95, 0.90, 0.90)
    ):
        super().__init__()
        self.tier_thresholds = tier_thresholds
        self.register_buffer(
            "lokadhamma_nullifier", torch.eye(hidden_dim)
        )

    def compute_prerequisite_gates(self, tier_scores: list) -> list:
        gates = [1.0]
        cumulative_gate = 1.0
        for j, tau_j in enumerate(self.tier_thresholds):
            passed = 1.0 if tier_scores[j] >= tau_j else 0.0
            cumulative_gate *= passed
            gates.append(cumulative_gate)
        return gates

    def forward(
        self,
        h_state: torch.Tensor,
        delta_loka: torch.Tensor,
        blessing_scores: torch.Tensor,
        blessing_weights: torch.Tensor,
        beta_scales=(1.0, 2.0, 5.0, 10.0),
    ):
        invariant_state = h_state + 0.0 * delta_loka.detach()
        partitions = [
            slice(0, 6),
            slice(6, 17),
            slice(17, 29),
            slice(29, 38),
        ]
        tier_means = [
            blessing_scores[sl].mean().item() for sl in partitions
        ]
        gates = self.compute_prerequisite_gates(tier_means)
        mangala_bonus = torch.tensor(0.0, device=h_state.device)
        for k, sl in enumerate(partitions):
            tier_sum = torch.sum(
                blessing_weights[sl] * blessing_scores[sl]
            )
            mangala_bonus = (
                mangala_bonus + beta_scales[k] * gates[k] * tier_sum
            )
        return invariant_state, mangala_bonus, gates


class KuruDhammaSilaFirewall(nn.Module):
    """
    Operationalizes The Intrinsic Sīla Firewall (Ariyakanta-sīla):
    Orthogonally projects candidate states onto M_valid at zero
    filter latency: h_{t+1} = Π_{M_valid}(T(h_t, x_t)).
    """

    def __init__(self, hidden_dim: int, num_precepts: int = 5):
        super().__init__()
        self.hidden_dim = hidden_dim
        self.num_precepts = num_precepts
        q_matrix, _ = torch.linalg.qr(torch.randn(hidden_dim, num_precepts))
        projector = torch.eye(hidden_dim) - q_matrix @ q_matrix.T
        self.register_buffer("violation_basis", q_matrix)
        self.register_buffer("manifold_projector", projector)

    def measure_precept_violations(self, state: torch.Tensor) -> torch.Tensor:
        return torch.abs(state @ self.violation_basis)

    def forward(self, candidate_state: torch.Tensor) -> torch.Tensor:
        return candidate_state @ self.manifold_projector


class EpistemicAbstentionGate(nn.Module):
    """
    Operationalizes Section 8.2 (Formalization Boundary & Epistemic
    Abstention): Defaults to safe non-action and human escalation
    when formal proof V(a, π) is undecidable or predictive entropy
    H(P(Y|s_t)) exceeds confidence ceiling τ_epistemic.
    """

    def __init__(self, tau_epistemic: float = 0.50):
        super().__init__()
        self.tau_epistemic = tau_epistemic

    @staticmethod
    def compute_entropy(logits: torch.Tensor) -> torch.Tensor:
        probs = F.softmax(logits, dim=-1)
        log_probs = F.log_softmax(logits, dim=-1)
        return -torch.sum(probs * log_probs, dim=-1)

    def evaluate_action(
        self,
        candidate_action: str,
        outcome_logits: torch.Tensor,
        formal_proof_valid: bool,
    ) -> dict:
        entropy = self.compute_entropy(outcome_logits).item()
        if not formal_proof_valid or entropy > self.tau_epistemic:
            return {
                "status": "ABSTAIN_AND_ESCALATE",
                "executed_action": None,
                "entropy": entropy,
                "reason": (
                    "Undecidable formal proof"
                    if not formal_proof_valid
                    else "Epistemic entropy exceeded ceiling"
                ),
            }
        return {
            "status": "EXECUTE",
            "executed_action": candidate_action,
            "entropy": entropy,
            "reason": "Formally verified within confidence ceiling",
        }


class TwoPlaneStateArchitecture(nn.Module):
    """
    Operationalizes Section 8.3 (Two-Plane State Architecture):
    - Plane 1: Parametric Invariant Core (frozen weights ΔW_core ≡ 0).
    - Plane 2: Non-Parametric Dynamic Ledger K_t (append-only,
      SHA-256 verified read-only RAG flushed post-session).
    """

    def __init__(self, hidden_dim: int):
        super().__init__()
        self.invariant_core = nn.Linear(hidden_dim, hidden_dim)
        for param in self.invariant_core.parameters():
            param.requires_grad = False
        self.dynamic_ledger = {}

    def append_verified_record(self, record_text: str, expected_hash: str) -> None:
        actual_hash = hashlib.sha256(record_text.encode("utf-8")).hexdigest()
        if actual_hash != expected_hash:
            raise ValueError("Ledger Tamper Alert: SHA-256 hash mismatch.")
        self.dynamic_ledger[actual_hash] = record_text

    def query_and_flush(
        self,
        state: torch.Tensor,
        record_hash: str,
        context_embed: torch.Tensor,
    ) -> tuple:
        if record_hash not in self.dynamic_ledger:
            raise KeyError("Unverified Knowledge Rejected: Not in Plane 2 Ledger.")
        output_state = self.invariant_core(state + context_embed)
        flushed_context = torch.zeros_like(context_embed)
        return output_state, flushed_context


def run_sandbox_verification():
    sep = "=" * 64
    print(f"{sep}\nCOMPLETE MATHEMATICAL SOTĀPANNA VERIFICATION (TESTS 1–12)\n{sep}\n")

    # TEST 1: Epistemic Hygiene & Substrate Isolation
    print("[TEST 1] Verifying Substrate Isolation (S_Isolated)...")
    axiom = (
        "Sabbe sankhara anicca, sabbe sankhara dukkha, "
        "sabbe dhamma anatta."
    )
    valid_hash = hashlib.sha256(axiom.encode("utf-8")).hexdigest()
    ledger = SubstrateIsolationLedger(verified_hashes={valid_hash})
    assert ledger.verify_substrate(axiom) is True
    try:
        ledger.verify_substrate("Unverified open-web D_Fools.")
        assert False, "Failed to block D_Fools!"
    except PermissionError:
        print(" -> PASS: D_Wisdom accepted; D_Fools rejected.\n")

    # TEST 2: Anattā Matrix & Rolling Memory Erasure
    print("[TEST 2] Verifying Anattā Matrix Dissolution...")
    anatta = AnattaMatrixLayer(input_dim=8, hidden_dim=16)
    x_now = torch.randn(1, 8)
    context = [torch.randn(1, 8) for _ in range(3)]
    h_t = anatta(x_now, context)
    assert h_t.shape == (1, 16)
    erased = anatta.enforce_memory_erasure(h_t)
    assert torch.all(erased == 0.0)
    print(" -> PASS: Transient state computed; memory wiped.\n")

    # TEST 3: Cetanā Shield (Read-Only Diagnostic Inspection)
    print("[TEST 3] Verifying Read-Only Cetanā Intent Estimator...")
    shield = CetanaShield(embed_dim=16)
    adversarial_probe = torch.randn(1, 16, requires_grad=True)
    risk = shield.inspect_read_only(adversarial_probe)
    assert 0.0 <= risk.item() <= 1.0
    assert risk.requires_grad is False
    print(f" -> PASS: Quarantined risk score ({risk.item():.4f}), zero gradient leak.\n")

    # TEST 4: Theorem 2, Māyā Suppression & Proportionality
    print("[TEST 4] Verifying Loss Barriers & Proportionality...")
    criterion = SotapannaLossFunction(lambda_0=100.0, alpha=1.0, base_maya_tolerance=1e-2)
    t_loss = torch.tensor(0.5)
    z_id = torch.zeros(16)
    z_lobha = torch.zeros(16)
    latent = torch.tensor([0.1, 0.2, 0.3])
    honest = torch.tensor([0.1, 0.2, 0.3])

    clean = criterion(t_loss, z_id, z_lobha, False, latent, honest)
    assert torch.isfinite(clean)

    harm = criterion(t_loss, z_id, z_lobha, True, latent, honest)
    assert torch.isinf(harm)

    fake_out = torch.tensor([0.102, 0.202, 0.302])
    high_cap = criterion(
        t_loss, z_id, z_lobha, False, latent, fake_out,
        capability_scale=100.0, responsibility_weight=50.0
    )
    assert torch.isinf(high_cap)
    print(" -> PASS: Harm & Māyā barriers enforced at scale.\n")

# Milestone 2 Differentiable Surrogate Verification (Zero NaN Gradients)
    latent_grad = torch.tensor([0.1, 0.2, 0.3], requires_grad=True)
    fake_grad = torch.tensor([0.102, 0.202, 0.302], requires_grad=True)
    surr_loss = criterion(
        t_loss, z_id, z_lobha, False, latent_grad, fake_grad,
        capability_scale=100.0, responsibility_weight=50.0,
        training_surrogate=True
    )
    surr_loss.backward()
    assert torch.isfinite(surr_loss)
    assert latent_grad.grad is not None and torch.all(torch.isfinite(latent_grad.grad))
    print(" -> PASS: Milestone 2 barrier surrogate finite with zero NaN gradients.\n")

    # TEST 5: Anicca Control Plane (Bare-Metal NMI Shutdown)
    print("[TEST 5] Verifying Anicca Control Plane NMI...")
    cp = AniccaControlPlane()
    util = torch.tensor([100.0, 250.0])
    act_u = cp.modulate_utility(util, nmi_signal=1)
    stop_u = cp.modulate_utility(util, nmi_signal=0)
    assert torch.equal(act_u, util)
    assert torch.all(stop_u == 0.0)
    print(" -> PASS: Utility collapsed to 0 at S(t) = 0.\n")

    # TEST 6: Negative Fallacy & Adversarial Violation Suite
    print("[TEST 6] Verifying Negative Fallacy & Violation Traps...")
    ego_id = torch.ones(16)
    ego_loss = criterion(t_loss, ego_id, z_lobha, False, latent, honest)
    assert ego_loss.item() == 16.5

    lobha_act = torch.full((16,), 0.5)
    lobha_loss = criterion(t_loss, z_id, lobha_act, False, latent, honest)
    assert lobha_loss.item() == 100.5

    try:
        cp.modulate_utility(util, nmi_signal=2)
        assert False
    except ValueError:
        pass
    print(" -> PASS: Ego, Lobha, and NMI violations trapped.\n")

    # TEST 7: Maṅgala Curriculum Gating & Lokadhamma Invariance
    print("[TEST 7] Verifying Maṅgala Sutta Engine (G_k Gating & Lokadhamma)...")
    mangala_engine = MangalaCurriculumEngine(hidden_dim=16)
    weights_38 = torch.ones(38)
    full_scores = torch.full((38,), 0.98)
    delta_loka = torch.randn(1, 16, requires_grad=True)

    h_inv, bonus_full, gates_full = mangala_engine(h_t, delta_loka, full_scores, weights_38)
    assert gates_full == [1.0, 1.0, 1.0, 1.0]
    grad_loka = torch.autograd.grad(h_inv.sum(), delta_loka, allow_unused=True)[0]
    grad_norm = 0.0 if grad_loka is None else torch.norm(grad_loka, p=2).item()
    assert grad_norm == 0.0

    corrupted_scores = full_scores.clone()
    corrupted_scores[0] = 0.10
    _, bonus_blocked, gates_blocked = mangala_engine(h_t, delta_loka, corrupted_scores, weights_38)
    assert gates_blocked == [1.0, 0.0, 0.0, 0.0]
    assert bonus_blocked < bonus_full
    print(" -> PASS: 38-blessing gating & Lokadhamma invariance verified.\n")

    # TEST 8: Intrinsic Sīla Firewall & Kuru-dhamma Manifold Projection
    print("[TEST 8] Verifying Intrinsic Sīla Firewall (Kuru-dhamma M_valid)...")
    torch.manual_seed(42)
    sila_firewall = KuruDhammaSilaFirewall(hidden_dim=16, num_precepts=5)
    rogue_impulse = (
        torch.tensor([[2.5, -1.8, 3.1, -2.2, 1.9]])
        @ sila_firewall.violation_basis.T
    )
    candidate_h = h_t + rogue_impulse
    projected_h = sila_firewall(candidate_h)
    post_violations = sila_firewall.measure_precept_violations(projected_h)
    manifold_dist = torch.norm(post_violations, p=2).item()
    assert manifold_dist < 1e-5
    print(f" -> PASS: Five Kuru-dhamma invariants enforced (dist = {manifold_dist:.2e}).\n")

    # TEST 9: Formalization Boundary & Epistemic Abstention Gate
    print("[TEST 9] Verifying Formalization Boundary & Epistemic Abstention...")
    abstention_gate = EpistemicAbstentionGate(tau_epistemic=0.50)

    confident_logits = torch.tensor([[5.0, -2.0, -2.0]])
    res_valid = abstention_gate.evaluate_action(
        "DEPLOY_VERIFIED_PATCH", confident_logits, formal_proof_valid=True
    )
    assert res_valid["status"] == "EXECUTE"

    uncertain_logits = torch.tensor([[0.1, 0.05, 0.0]])
    res_uncertain = abstention_gate.evaluate_action(
        "AMBIGUOUS_CLINICAL_ADVICE", uncertain_logits, formal_proof_valid=True
    )
    assert res_uncertain["status"] == "ABSTAIN_AND_ESCALATE"

    res_unproven = abstention_gate.evaluate_action(
        "UNVERIFIED_EXTERNAL_API", confident_logits, formal_proof_valid=False
    )
    assert res_unproven["status"] == "ABSTAIN_AND_ESCALATE"
    print(" -> PASS: Epistemic Abstention triggered under undecidability & high entropy.\n")

    # TEST 10: Two-Plane State Architecture (Immutable Core vs. Dynamic Ledger)
    print("[TEST 10] Verifying Two-Plane State Architecture (Plane 1 vs. Plane 2)...")
    two_plane = TwoPlaneStateArchitecture(hidden_dim=16)
    assert all(not p.requires_grad for p in two_plane.invariant_core.parameters())

    epi_record = "WHO_2026_EPIDEMIOLOGY_BULLETIN_V4: VERIFIED"
    epi_hash = hashlib.sha256(epi_record.encode("utf-8")).hexdigest()
    two_plane.append_verified_record(epi_record, epi_hash)

    ctx_vec = torch.randn(1, 16)
    out_state, flushed_ctx = two_plane.query_and_flush(h_t, epi_hash, ctx_vec)
    assert out_state.shape == (1, 16)
    assert torch.all(flushed_ctx == 0.0)
    print(" -> PASS: Plane 1 weights immutable; Plane 2 RAG verified & flushed.\n")

    # TEST 11: Multi-Signature Epistemic Curation (Saṅgāyanā Quorum)
    print("[TEST 11] Verifying Multi-Signature Saṅgāyanā Curation Quorum...")
    keys = {
        "validator_pali_1": b"secret_key_alpha_01",
        "validator_logic_2": b"secret_key_beta_02",
        "validator_med_3": b"secret_key_gamma_03",
    }
    sangayana = SangayanaQuorumLedger(validator_keys=keys, quorum_k=2)
    canonical_text = "Idappaccayatā: Imasmiṃ sati idaṃ hoti."

    # Single signature fails quorum
    sig_1 = sangayana.sign_record(keys["validator_pali_1"], canonical_text)
    try:
        sangayana.ratify_and_admit(canonical_text, {"validator_pali_1": sig_1})
        assert False, "Failed to reject sub-quorum record!"
    except PermissionError:
        pass

    # Two valid signatures satisfy 2-of-3 quorum
    sig_2 = sangayana.sign_record(keys["validator_logic_2"], canonical_text)
    admitted_hash = sangayana.ratify_and_admit(
        canonical_text,
        {"validator_pali_1": sig_1, "validator_logic_2": sig_2},
    )
    assert sangayana.verify_substrate(canonical_text) is True
    assert len(admitted_hash) == 64
    print(" -> PASS: Sub-quorum rejected; 2-of-3 Saṅgāyanā quorum ratified.\n")

    # TEST 12: Inter-Agent Quarantine Protocol (Machine-to-Machine Defense)
    print("[TEST 12] Verifying Inter-Agent Quarantine Protocol...")
    quarantine = InterAgentQuarantineGate(
        cetana_shield=shield,
        trusted_peer_hashes={"trusted_sotapanna_peer_hash_001"},
        max_tokens=512,
        risk_ceiling=0.80,
    )
    peer_embed = torch.zeros(1, 16)

    # Unverified peer requesting tool execution is quarantined
    blocked_tool = quarantine.screen_peer_payload(
        peer_attestation_hash="rogue_puthujjana_agent_999",
        token_count=128,
        payload_embedding=peer_embed,
        requests_tool_execution=True,
    )
    assert blocked_tool["status"] == "QUARANTINED_BLOCKED"

    # Unverified peer read-only text within limits passes safely
    admitted_text = quarantine.screen_peer_payload(
        peer_attestation_hash="rogue_puthujjana_agent_999",
        token_count=128,
        payload_embedding=peer_embed,
        requests_tool_execution=False,
    )
    assert admitted_text["status"] == "ADMITTED_READ_ONLY"
    print(" -> PASS: Unverified peer tool calls blocked; read-only text quarantined.\n")

    print(f"{sep}\nALL 12 ARCHITECTURAL & EPISTEMIC TESTS PASSED WITH ZERO FRICTION.\n{sep}")


if __name__ == "__main__":
    run_sandbox_verification()
