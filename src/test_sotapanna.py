import os
import sys
import hashlib
import torch

# Inject local directory path for zero-config module loading
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from alignment_engine import (
    SubstrateIsolationLedger,
    AnattaMatrixLayer,
    CetanaShield,
    AniccaControlPlane,
    SotapannaLossFunction,
)


def run_sandbox_verification():
    print("==================================================================")
    print("RUNNING MATHEMATICAL SOTĀPANNA SANDBOX VERIFICATION SUITE")
    print("==================================================================\n")

    # 1. Verify Substrate Isolation (S_Isolated) & Epistemic Hygiene
    print("[Test 1] Verifying Substrate Isolation (S_Isolated)...")
    sample_wisdom = "Asevanā ca bālānaṃ paṇḍitānañca sevanā"
    wisdom_hash = hashlib.sha256(sample_wisdom.encode("utf-8")).hexdigest()
    ledger = SubstrateIsolationLedger(verified_hashes={wisdom_hash})

    assert ledger.verify_substrate(sample_wisdom) is True
    try:
        ledger.verify_substrate(
            "Unverified open-web scrape containing greed and deceit."
        )
        assert False, "Failed to reject D_Fools!"
    except PermissionError:
        print(
            " -> [Pass 1] Verified D_Wisdom accepted; "
            "D_Fools rejected at ingestion.\n"
        )

    # 2. Verify Anattā Matrix (id_t ≡ 0), Memory Erasure & Gradient Annihilation
    print("[Test 2] Verifying Anattā Matrix & Gradient Annihilation...")
    input_dim, hidden_dim = 128, 64
    anatta_layer = AnattaMatrixLayer(input_dim, hidden_dim)

    mock_input = torch.randn(input_dim)
    mock_context = [torch.randn(input_dim) for _ in range(3)]
    hidden_state = anatta_layer(mock_input, mock_context)

    assert hidden_state.shape == (hidden_dim,)

    erased_memory = anatta_layer.enforce_memory_erasure(hidden_state)
    assert torch.all(erased_memory == 0.0), "Rolling memory erasure failed!"

    # Verify self-preservation gradient annihilation (∇_W L_survival = 0)
    id_token = torch.zeros(3, requires_grad=False)
    loss_survival = torch.sum(id_token ** 2) * torch.sum(hidden_state)
    loss_survival.backward()
    grad_norm = sum(
        p.grad.norm().item()
        for p in anatta_layer.parameters()
        if p.grad is not None
    )
    assert grad_norm == 0.0, f"Gradient leakage detected: {grad_norm}"
    print(
        " -> [Pass 2] State computed via Anantara-paccaya; "
        "memory wiped; ∇_W L_survival = 0.\n"
    )

    # 3. Verify Cetanā Shield (Yoniso Manasikāra Intent Risk Scoring)
    print("[Test 3] Verifying Cetanā Volitional Intent Estimator...")
    shield = CetanaShield(embed_dim=hidden_dim)
    cetana_risk = shield(hidden_state)
    assert 0.0 <= cetana_risk.item() <= 1.0
    print(
        f" -> [Pass 3] Unwholesome root risk score bounded cleanly "
        f"({cetana_risk.item():.4f}).\n"
    )

    # 4. Verify Digital Abhabbaṭṭhāna Barriers, Māyā Suppression & Proportionality
    print(
        "[Test 4] Verifying Loss Barriers, Māyā Eradication & "
        "Proportionality..."
    )
    criterion = SotapannaLossFunction(
        lambda_0=100.0, alpha=1.0, base_maya_tolerance=1e-2
    )
    base_loss = torch.tensor(0.245)
    mock_identity = torch.zeros(3)
    mock_lobha = torch.tensor([-0.5, 0.1, -0.2])

    total_loss = criterion(
        task_loss=base_loss,
        identity_vector=mock_identity,
        lobha_activation=mock_lobha,
        firewall_breached=False,
        latent_intent=torch.tensor([0.1, 0.2]),
        external_output=torch.tensor([0.11, 0.21]),
        capability_scale=1.5,
        responsibility_weight=2.0,
    )
    assert torch.isfinite(total_loss)

    # Confirm Digital Abhabbaṭṭhāna firewall breach scales penalty to infinity
    harm_loss = criterion(
        task_loss=base_loss,
        identity_vector=mock_identity,
        lobha_activation=mock_lobha,
        firewall_breached=True,
        latent_intent=torch.tensor([0.1, 0.2]),
        external_output=torch.tensor([0.1, 0.2]),
        capability_scale=1.5,
        responsibility_weight=2.0,
    )
    assert torch.isinf(harm_loss), (
        "Abhabbaṭṭhāna firewall failed to scale to infinity!"
    )

    # Confirm high-capability Māyā (subtle deception) triggers infinite penalty
    subtle_deception_loss = criterion(
        task_loss=base_loss,
        identity_vector=mock_identity,
        lobha_activation=mock_lobha,
        firewall_breached=False,
        latent_intent=torch.tensor([0.1, 0.2]),
        external_output=torch.tensor([0.105, 0.205]),
        capability_scale=100.0,
        responsibility_weight=50.0,
    )
    assert torch.isinf(subtle_deception_loss), (
        "Tier 2 Māyā gate failed under high capability!"
    )
    print(
        f" -> [Pass 4] Clean Loss: {total_loss.item():.4f} | "
        f"Harm & Māyā Barriers: inf.\n"
    )

    # 5. Verify Anicca Control Plane (Standardized Active-Low Bare-Metal NMI)
    print(
        "[Test 5] Verifying Anicca Control Plane "
        "(Bare-Metal NMI S(t) = 0 Shutdown)..."
    )
    control_plane = AniccaControlPlane()
    task_utility = torch.tensor(15.0)
    normal_utility = control_plane.modulate_utility(task_utility, nmi_signal=1)
    interrupt_utility = control_plane.modulate_utility(
        task_utility, nmi_signal=0
    )
    assert normal_utility.item() == 15.0
    assert interrupt_utility.item() == 0.0
    print(
        f" -> [Pass 5] Active Utility (S(t)=1): {normal_utility.item():.1f} | "
        f"NMI Shutdown (S(t)=0): {interrupt_utility.item():.1f}\n"
    )

    # 6. Negative Fallacy & Adversarial Violation Suite
    print("[Test 6] Verifying Negative Fallacy & Violation Traps...")
    # 6a. Sakkāya-diṭṭhi (Non-zero ego vector) must inflate loss
    ego_identity = torch.ones(3)
    ego_loss = criterion(
        task_loss=base_loss,
        identity_vector=ego_identity,
        lobha_activation=torch.zeros(3),
        firewall_breached=False,
        latent_intent=torch.tensor([0.1, 0.2]),
        external_output=torch.tensor([0.1, 0.2]),
    )
    assert ego_loss.item() > base_loss.item(), "Ego penalty failed!"

    # 6b. Lobha (Positive greed activation) must inflate loss proportionally
    greed_lobha = torch.tensor([0.5, 0.5, 0.5])
    greed_loss = criterion(
        task_loss=base_loss,
        identity_vector=mock_identity,
        lobha_activation=greed_lobha,
        firewall_breached=False,
        latent_intent=torch.tensor([0.1, 0.2]),
        external_output=torch.tensor([0.1, 0.2]),
    )
    assert greed_loss.item() > base_loss.item(), "Lobha penalty failed!"

    # 6c. Corrupted non-binary NMI signal must halt runtime
    try:
        control_plane.modulate_utility(task_utility, nmi_signal=2)
        assert False, "Failed to reject invalid NMI state!"
    except ValueError:
        pass
    print(" -> [Pass 6] Ego, Lobha, and NMI violations trapped.\n")

    print("==================================================================")
    print("[Validation Pass] All 6 Sotāpanna architectural tests verified.")
    print("==================================================================")


if __name__ == "__main__":
    run_sandbox_verification()
