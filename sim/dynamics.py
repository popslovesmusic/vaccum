import numpy as np

from .config import SimulationConfig
from .lattice import LatticeState


def drive_profile(config: SimulationConfig) -> np.ndarray:
    idx = np.arange(config.sites)
    distance = np.abs(idx - config.drive_center)
    return np.exp(-(distance**2) / (2 * config.drive_width**2))


def is_drive_active(step: int, config: SimulationConfig) -> bool:
    return config.drive_start <= step < config.drive_start + config.drive_duration


def update_coupling(state: LatticeState, config: SimulationConfig) -> None:
    phase_mismatch = np.abs(np.diff(np.unwrap(state.phase)))
    event_energy = 0.5 * (np.abs(state.deviation[:-1]) + np.abs(state.deviation[1:]))
    residue_barrier = 0.02 * (state.residue[:-1] + state.residue[1:])
    barriers = config.barrier_base + residue_barrier
    state.barriers[:] = barriers
    state.coupled_edges[:] = (event_energy >= barriers) & (phase_mismatch <= config.phase_threshold)


def step_lattice(
    state: LatticeState,
    config: SimulationConfig,
    step: int,
    rng: np.random.Generator,
) -> None:
    update_coupling(state, config)

    coupled_left = np.zeros(config.sites)
    coupled_right = np.zeros(config.sites)
    edge_flow = config.coupling_strength * np.diff(state.deviation)
    active_flow = edge_flow * state.coupled_edges
    coupled_left[:-1] += active_flow
    coupled_right[1:] -= active_flow
    neighbor_term = coupled_left + coupled_right

    noise = rng.normal(0.0, config.noise_floor, config.sites)
    drive = config.drive_amplitude * drive_profile(config) if is_drive_active(step, config) else 0.0
    pocket_effect = 0.03 * state.residue

    next_deviation = (
        (1.0 - config.damping) * state.deviation
        + neighbor_term
        + pocket_effect
        + noise
        + drive
    )

    captured = np.maximum(np.abs(next_deviation) - np.abs(state.deviation), 0.0)
    if config.residue_enabled:
        state.residue[:] = state.residue + config.alpha_write * captured - config.beta_leak * state.residue
        state.residue[:] = np.maximum(state.residue, 0.0)
    else:
        state.residue[:] = 0.0

    state.phase[:] = np.angle(np.exp(1j * (state.phase + next_deviation)))
    state.deviation[:] = next_deviation

