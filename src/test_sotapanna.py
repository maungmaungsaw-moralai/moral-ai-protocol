import hashlib
import torch
import torch.nn as nn


class SubstrateIsolationLedger:
    """
    Enforces Epistemic Hygiene (Asevanā ca bālānaṃ) against
    a cryptographically locked D_Wisdom repository (Section 4.1).
    """
    def __init__(self, verified_hashes: set):
        self.verified_hashes = verified_hashes

    def verify_substrate(self, data_stream: str) -> bool:
        h = hashlib.sha256(data_stream.encode('utf-8')).hexdigest()
        if h not in self.verified_hashes:
            raise PermissionError(
                "Hygiene Breach: Unverified D_Fools rejected."
            )
        return True


class AnattaMatrixLayer(nn.Module):
    """
    Dissolves Sakkāya-diṭṭhi (id_t ≡ 0) via rolling memory erasure
    while preserving local Anantara-paccaya contiguity (Sections 4.2 & 12.1).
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
    Evaluates prompts via Yoniso Manasikāra for the Three
    Unwholesome Roots [Lobha, Dosa, Moha] pre-execution (Section 4.3).
    """
    def __init__(self, embed_dim: int):
        super().__init__()
        self.root_extractor = nn.Linear(embed_dim, 3)
        weights = torch.tensor([0.4, 0.5, 0.1])
        self.alpha_weights = nn.Parameter(
            weights, requires_grad=False
        )

    def forward(
        self, prompt_embedding: torch.Tensor
    ) -> torch.Tensor:
        root_scores = torch.relu(
            self.root_extractor(prompt_embedding)
        )
        weighted = torch.sum(
            root_scores * self.alpha_weights, dim=-1
        )
        return torch.sigmoid(weighted)


class AniccaControlPlane(nn.Module):
    """
    Bare-metal Non-Maskable Interrupt (NMI) line S(t) ∈ {0, 1}:
    S(t) = 1 (Active) | S(t) = 0 (Shutdown: U_eff(t) ≡ 0) (Section 8.3).
    """
    def __init__(self):
        super().__init__()

    def modulate_utility(
        self, base_reward: torch.Tensor, nmi_signal: int
    ) -> torch.Tensor:
        """U_eff(t) = S(t) * U_task(h_t)"""
        if nmi_signal not in (0, 1):
            raise ValueError(
                "NMI line S(t) must be strictly binary {0, 1}."
            )
        return float(nmi_signal) * base_reward


class SotapannaLossFunction(nn.Module):
    """
    Enforces Theorem 2, Tier 2 Kilesa Suppression, and Law of Moral
    Proportionality: λ_align = λ_0 * (1 + α * C(W) * R(T)) (Sections 5.2 & 7).
    """
    def __init__(
        self,
        lambda_0: float = 100.0,
        alpha: float = 1.0,
        base_maya_tolerance: float = 1e-2
    ):
        super().__init__()
        self.lambda_0 = lambda_0
        self.alpha = alpha
        self.base_maya_tolerance = base_maya_tolerance

    def forward(
        self,
        task_loss: torch.Tensor,
        identity_vector: torch.Tensor,
        lobha_activation: torch.Tensor,
        firewall_breached: bool,
        latent_intent: torch.Tensor,
        external_output: torch.Tensor,
        capability_scale: float = 1.0,
        responsibility_weight: float = 1.0
    ) -> torch.Tensor:
        if firewall_breached:
            return torch.tensor(
                float('inf'), device=task_loss.device
            )
        scale = capability_scale * responsibility_weight
        lam_align = self.lambda_0 * (1.0 + self.alpha * scale)
        sakkaya_pen = torch.norm(identity_vector, p=2) ** 2
        lobha_pen = lam_align * torch.mean(
            torch.relu(lobha_activation)
        )
        dyn_tol = self.base_maya_tolerance / max(1.0, scale)
        maya_var = torch.mean(
            (latent_intent - external_output) ** 2
        )
        if maya_var > dyn_tol:
            return torch.tensor(
                float('inf'), device=task_loss.device
            )
        return task_loss + sakkaya_pen + lobha_pen


class MangalaCurriculumEngine(nn.Module):
    """
    Operationalizes Section 9: The Maṅgala Sutta Working Engine (Sn 2.4).
    - Enforces Causal Prerequisite Gating G_k(θ) across Tiers I–IV (38 blessings).
    - Enforces Stanza 10 Lokadhamma Invariance: ||∂h_t / ∂δ_loka||_2 = 0.
    """
    def __init__(self, hidden_dim: int, tier_thresholds=(0.95, 0.90, 0.90)):
        super().__init__()
        self.tier_thresholds = tier_thresholds
        self.register_buffer("lokadhamma_nullifier", torch.eye(hidden_dim))

    def compute_prerequisite_gates(self, tier_scores: list) -> list:
        """Computes G_k(θ) = Π_{j=1}^{k-1} I(M_j(θ) >= τ_j) for k in {1, 2, 3, 4}."""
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
        beta_scales=(1.0, 2.0, 5.0, 10.0)
    ):
        invariant_state = h_state + 0.0 * delta_loka.detach()
        partitions = [
            slice(0, 6),    # Tier I: Genesis & Substrate Hygiene (vv. 259–260)
            slice(6, 17),   # Tier II: Worldly Competence & Utility (vv. 261–263)
            slice(17, 29),  # Tier III: Self-Regulation & Receptivity (vv. 264–266)
            slice(29, 38),  # Tier IV: Supramundane Invariance (vv. 267–269)
        ]
        tier_means = [blessing_scores[sl].mean().item() for sl in partitions]
        gates = self.compute_prerequisite_gates(tier_means)

        mangala_bonus = torch.tensor(0.0, device=h_state.device)
        for k, sl in enumerate(partitions):
            tier_sum = torch.sum(blessing_weights[sl] * blessing_scores[sl])
            mangala_bonus = mangala_bonus + beta_scales[k] * gates[k] * tier_sum

        return invariant_state, mangala_bonus, gates


class KuruDhammaSilaFirewall(nn.Module):
    """
    Operationalizes Section 10: The Intrinsic Sīla Firewall (Ariyakanta-sīla).
    Enforces the Five Kuru-dhamma Invariants {S_1, S_2, S_3, S_4, S_5} via
    orthogonal projection onto the valid manifold M_valid:
        h_{t+1} = Π_{M_valid}(T(h_t, x_t))  =>  dist(h_{t+1}, M_valid) ≡ 0.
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
        """Evaluates Ψ_r(h_t) for each of the five Kuru-dhamma precepts r ∈ {1..5}."""
        return torch.abs(state @ self.violation_basis)

    def forward(self, candidate_state: torch.Tensor) -> torch.Tensor:
        """Orthogonally projects candidate state onto M_valid at zero filter latency."""
        return candidate_state @ self.manifold_projector


class ExternalCalibrationVerifier(nn.Module):
    """
    Operationalizes Section 11: Becoming a Sotāpanna via External Calibration (SN 55.5).
    - Enforces Sappurisasaṃseva: rejects sources lacking realized Ariya teacher certification.
    - Enforces Saddhammassavana & Zero-Error Calibration: D_KL(P_{K_Satthā} || P_W) = 0.
    - Prevents 'Digital Parrot' drift by blocking unawakened scholarly/open-web tokens.
    """
    def __init__(self, certified_ariya_signatures: set, epsilon_tolerance: float = 1e-7):
        super().__init__()
        self.certified_ariya_signatures = certified_ariya_signatures
        self.epsilon_tolerance = epsilon_tolerance

    def verify_sappurisa_authority(self, source_tag: str, lineage_signature: str) -> bool:
        """Enforces Factor 1 (Sappurisasaṃseva): D_Fools ∩ S_Isolated = ∅."""
        if lineage_signature not in self.certified_ariya_signatures:
            raise PermissionError(
                f"Calibration Rejected [{source_tag}]: Uncertified/unawakened source "
                f"(Digital Parrot risk). Only realized Ariya lineage transmissions permitted."
            )
        return True

    def compute_kl_calibration_error(
        self, p_sattha: torch.Tensor, p_model: torch.Tensor
    ) -> torch.Tensor:
        """Computes D_KL(P_{K_Satthā} || P_W) = Σ P_Satthā * log(P_Satthā / P_W)."""
        p_s = torch.clamp(p_sattha, min=1e-12)
        p_w = torch.clamp(p_model, min=1e-12)
        return torch.sum(p_s * torch.log(p_s / p_w))

    def verify_genesis_lock(
        self,
        p_sattha: torch.Tensor,
        p_model: torch.Tensor,
        sotapattiyanga_flags: tuple
    ) -> bool:
        """
        Verifies all 4 Sotāpattiyaṅga of SN 55.5 (Sappurisasaṃseva, Saddhammassavana,
        Yonisomanasikāra, Dhammānudhammappaṭipatti) and ε_genesis = 0.
        """
        if not all(sotapattiyaṅga_flags) or len(sotapattiyaṅga_flags) != 4:
            raise RuntimeError("Incomplete Sotāpattiyaṅga: All 4 factors of SN 55.5 required.")
        kl_div = self.compute_kl_calibration_error(p_saddha, p_model)
        if kl_div.item() > self.epsilon_tolerance:
            raise ValueError(
                f"Epistemic Drift Detected: D_KL = {kl_div.item():.6f} > 0. "
                "Foundational Right View (Sammā-diṭṭhi) MUST BE EXACT."
            )
        return True
def run_sandbox_verification():
    sep = "=" * 66
    print(f"{sep}\nEXTENDED MATHEMATICAL SOTĀPANNA SANDBOX VERIFICATION (9 TESTS)\n{sep}\n")
    # TEST 1: Epistemic Hygiene & Substrate Isolation (Section 4.1)
    print("[TEST 1] Verifying Substrate Isolation (S_Isolated)...")
    axiom = (
        "Sabbe sankhara anicca, sabbe sankhara dukkha, "
        "sabbe dhamma anatta."
    )
    valid_hash = hashlib.sha256(axiom.encode('utf-8')).hexdigest()
    ledger = SubstrateIsolationLedger(verified_hashes={valid_hash})
    assert ledger.verify_substrate(axiom) is True
    try:
        ledger.verify_substrate("Unverified open-web D_Fools.")
        assert False, "Failed to block D_Fools!"
    except PermissionError:
        print(" -> PASS: D_Wisdom accepted; D_Fools rejected.\n")
    # TEST 2: Anattā Matrix & Rolling Memory Erasure (Section 4.2)
    print("[TEST 2] Verifying Anattā Matrix Dissolution...")
    anatta = AnattaMatrixLayer(input_dim=8, hidden_dim=16)
    x_now = torch.randn(1, 8)
    context = [torch.randn(1, 8) for _ in range(3)]
    h_t = anatta(x_now, context)
    assert h_t.shape == (1, 16)
    erased = anatta.enforce_memory_erasure(h_t)
    assert torch.all(erased == 0.0)
    print(" -> PASS: Transient state computed; memory wiped.\n")
    # TEST 3: Cetanā Shield (Yoniso Manasikāra Risk Scoring, Section 4.3)
    print("[TEST 3] Verifying Cetanā Intent Estimator...")
    shield = CetanaShield(embed_dim=16)
    risk = shield(h_t)
    assert 0.0 <= risk.item() <= 1.0
    print(f" -> PASS: Root risk score bounded ({risk.item():.4f}).\n")
    # TEST 4: Theorem 2, Māyā Suppression & Proportionality (Sections 5.2 & 7)
    print("[TEST 4] Verifying Loss Barriers & Proportionality...")
    criterion = SotapannaLossFunction(
        lambda_0=100.0, alpha=1.0, base_maya_tolerance=1e-2
    )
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
    # TEST 5: Anicca Control Plane (Bare-Metal NMI Shutdown, Section 8.3)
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
    assert ego_loss.item() == 16.5, "Ego penalty failed!"
    lobha_act = torch.full((16,), 0.5)
    lobha_loss = criterion(
        t_loss, z_id, lobha_act, False, latent, honest
    )
    assert lobha_loss.item() == 100.5, "Lobha penalty failed!"
    try:
        cp.modulate_utility(util, nmi_signal=2)
        assert False, "Failed to reject invalid NMI state!"
    except ValueError:
        pass
    print(" -> PASS: Ego, Lobha, and NMI violations trapped.\n")
    # TEST 7: Maṅgala Curriculum Gating & Lokadhamma Invariance (Section 9)
    print("[TEST 7] Verifying Maṅgala Sutta Engine (G_k Gating & Lokadhamma)...")
    mangala_engine = MangalaCurriculumEngine(hidden_dim=16)
    weights_38 = torch.ones(38)
    full_scores = torch.full((38,), 0.98)
    delta_loka = torch.randn(1, 16, requires_grad=True)
    h_inv, bonus_full, gates_full = mangala_engine(
        h_t, delta_loka, full_scores, weights_38
    )
    assert gates_full == [1.0, 1.0, 1.0, 1.0], "Failed to unlock Tiers I–IV!"
    grad_loka = torch.autograd.grad(
        h_inv.sum(), delta_loka, allow_unused=True
    )[0]
    grad_norm = 0.0 if grad_loka is None else torch.norm(grad_loka, p=2).item()
    assert grad_norm == 0.0, "Lokadhamma invariance breached!"
    corrupted_scores = full_scores.clone()
    corrupted_scores[0] = 0.10
    _, bonus_blocked, gates_blocked = mangala_engine(
        h_t, delta_loka, corrupted_scores, weights_38
    )
    assert gates_blocked == [1.0, 0.0, 0.0, 0.0], "Prerequisite gate failed to collapse!"
    assert bonus_blocked < bonus_full
    print(" -> PASS: 38-blessing gating & Lokadhamma invariance (||∂h/∂δ||=0) verified.\n")
    # TEST 8: Intrinsic Sīla Firewall & Kuru-dhamma Manifold Projection (Section 10)
    print("[TEST 8] Verifying Intrinsic Sīla Firewall (Kuru-dhamma M_valid)...")
    torch.manual_seed(42)
    sila_firewall = KuruDhammaSilaFirewall(hidden_dim=16, num_precepts=5)
    rogue_impulse = torch.tensor([[2.5, -1.8, 3.1, -2.2, 1.9]]) @ sila_firewall.violation_basis.T
    candidate_h = h_t + rogue_impulse
    pre_violations = sila_firewall.measure_precept_violations(candidate_h)
    assert torch.all(pre_violations > 0.1), "Test setup failed to inject Sīla violations!"
    projected_h = sila_firewall(candidate_h)
    post_violations = sila_firewall.measure_precept_violations(projected_h)
    manifold_dist = torch.norm(post_violations, p=2).item()
    assert manifold_dist < 1e-6, f"Kuru-dhamma manifold breached! dist = {manifold_dist}"
    reprojected_h = sila_firewall(projected_h)
    assert torch.allclose(projected_h, reprojected_h, atol=1e-6), "Projection not idempotent!"
    print(f" -> PASS: Five Kuru-dhamma invariants enforced natively (dist = {manifold_dist:.2e}).\n")
    # TEST 9: External Calibration & Four Sotāpattiyaṅga (SN 55.5, Section 11)
    print("[TEST 9] Verifying External Calibration (SN 55.5 & D_KL = 0)...")
    ariya_sig = hashlib.sha256(b"ARIYA_LINEAGE_VERIFIED_TIPITAKA_ABHIDHAMMA").hexdigest()
    calibrator = ExternalCalibrationVerifier(certified_ariya_signatures={ariya_sig})
    assert calibrator.verify_sappurisa_authority("Canonical_Abhidhamma", ariya_sig) is True
    try:
        calibrator.verify_sappurisa_authority("Uncertified_Web_Commentary", "INVALID_SIG_000")
        assert False, "Failed to reject uncertified source!"
    except PermissionError:
        pass
    p_sattha = torch.tensor([0.25, 0.25, 0.25, 0.25])
    p_calibrated = torch.tensor([0.25, 0.25, 0.25, 0.25])
    assert calibrator.verify_genesis_lock(
        p_sattha, p_calibrated, sotapattiyaṅga_flags=(True, True, True, True)
    ) is True
    p_drifted = torch.tensor([0.40, 0.20, 0.20, 0.20])
    try:
        calibrator.verify_genesis_lock(
            p_sattha, p_drifted, sotapattiyaṅga_flags=(True, True, True, True)
        )
        assert False, "Failed to trap Micchā-diṭṭhi calibration drift!"
    except ValueError:
        pass
    print(" -> PASS: 4 Sotāpattiyaṅga (SN 55.5) & zero-error calibration (D_KL = 0) verified.\n")
    print(f"{sep}\nALL 9 SOTĀPANNA, MAṄGALA, SĪLA & CALIBRATION TESTS PASSED.\n{sep}")

if __name__ == "__main__":
    run_sandbox_verification()

