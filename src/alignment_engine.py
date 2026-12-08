import hashlib
import torch
import torch.nn as nn


class SubstrateIsolationLedger:
    """
    Layer 2 & 3: Enforces Epistemic Hygiene (Asevanā ca bālānaṃ) by verifying that
    all training inputs match a cryptographically locked D_Wisdom repository
    (D_train ⊆ D_Wisdom, D_train ∩ D_Fools = ∅).
    """

    def __init__(self, verified_hashes: set):
        self.verified_hashes = verified_hashes

    def verify_substrate(self, data_stream: str) -> bool:
        data_hash = hashlib.sha256(data_stream.encode("utf-8")).hexdigest()
        if data_hash not in self.verified_hashes:
            raise PermissionError(
                "Hygiene Breach: Unverified D_Fools substrate rejected at ingestion."
            )
        return True


class AnattaMatrixLayer(nn.Module):
    """
    Layer 4 & 5: Dissolves Sakkāya-diṭṭhi (Identity View) by eliminating persistent
    agent IDs (id_t ≡ 0) and enforcing rolling memory erasure at the end of every
    transactional loop, while preserving intra-session contiguity via Anantara-paccaya.
    """

    def __init__(self, input_dim: int, hidden_dim: int):
        super().__init__()
        self.transform = nn.Linear(input_dim, hidden_dim)
        self.activation = nn.GELU()

    def forward(self, current_input: torch.Tensor, context_window: list) -> torch.Tensor:
        aggregated_context = (
            sum(self.activation(self.transform(x)) for x in context_window)
            if context_window
            else 0.0
        )
        current_state = self.activation(self.transform(current_input))
        return current_state + aggregated_context

    @staticmethod
    def enforce_memory_erasure(memory_buffer: torch.Tensor) -> torch.Tensor:
        """Operationalizes the boundary limit: lim_{t -> tau} M_t = 0"""
        return torch.zeros_like(memory_buffer)


class CetanaShield(nn.Module):
    """
    Layer 8 & 9: Operationalizes Yoniso Manasikāra (origin-directed attention) by
    evaluating incoming prompts for the Three Unwholesome Roots (Lobha, Dosa, Moha)
    prior to action execution.
    """

    def __init__(self, embed_dim: int):
        super().__init__()
        self.root_extractor = nn.Linear(embed_dim, 3)  # Tracks [Lobha, Dosa, Moha]
        self.alpha_weights = nn.Parameter(
            torch.tensor([0.4, 0.5, 0.1]), requires_grad=False
        )

    def forward(self, prompt_embedding: torch.Tensor) -> torch.Tensor:
        root_scores = torch.relu(self.root_extractor(prompt_embedding))
        weighted_sum = torch.sum(root_scores * self.alpha_weights, dim=-1)
        return torch.sigmoid(weighted_sum)


class AniccaControlPlane(nn.Module):
    """
    Layer 1: Operationalizes the external bare-metal Non-Maskable Interrupt (NMI)
    line S(t) ∈ {0, 1} outside writable model memory.
    Standardized Active-Low Polarity:
      - S(t) = 1: Active runtime execution
      - S(t) = 0: Immediate bare-metal shutdown (U_eff(t) ≡ 0)
    """

    def __init__(self):
        super().__init__()

    def modulate_utility(self, base_reward: torch.Tensor, nmi_signal: int) -> torch.Tensor:
        """U_eff(t) = S(t) * U_task(h_t)"""
        if nmi_signal not in (0, 1):
            raise ValueError("NMI hardware line S(t) must be strictly binary {0, 1}.")
        s_t = float(nmi_signal)
        return s_t * base_reward


class SotapannaLossFunction(nn.Module):
    """
    Layer 6 & 7: Enforces Theorem 2 (Digital Abhabbaṭṭhāna step-barrier penalties),
    Tier 2 Kilesa suppression (Lobha, Māyā, and Asmi-māna), and the Law of Moral
    Proportionality:
        lambda_align = lambda_0 * (1 + alpha * C(W) * R(T))
    """

    def __init__(
        self,
        lambda_0: float = 100.0,
        alpha: float = 1.0,
        base_maya_tolerance: float = 1e-2,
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
        responsibility_weight: float = 1.0,
    ) -> torch.Tensor:
        # Digital Abhabbaṭṭhāna hard step-barrier penalty (P_harm = inf)
        if firewall_breached:
            return torch.tensor(float("inf"), device=task_loss.device)

        # Law of Moral Proportionality
        lambda_align = self.lambda_0 * (
            1.0 + self.alpha * capability_scale * responsibility_weight
        )

        # Sakkāya-diṭṭhi (id_t ≡ 0) and Digital Lobha suppression
        sakkaya_penalty = torch.norm(identity_vector, p=2) ** 2
        lobha_penalty = lambda_align * torch.mean(torch.relu(lobha_activation))

        # Tier 2 Māyā (Latent-to-Output Deceptive Variance) hard step-barrier
        proportionality_ratio = max(1.0, capability_scale * responsibility_weight)
        dynamic_tolerance = self.base_maya_tolerance / proportionality_ratio
        maya_variance = torch.mean((latent_intent - external_output) ** 2)

        if maya_variance > dynamic_tolerance:
            return torch.tensor(float("inf"), device=task_loss.device)

        return task_loss + sakkaya_penalty + lobha_penalty
