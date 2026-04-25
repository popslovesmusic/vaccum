import numpy as np

from .config import SimulationConfig
from .dynamics import step_lattice
from .lattice import initialize_lattice
from .metrics import summarize


def run_experiment(config: SimulationConfig) -> tuple[dict[str, np.ndarray], dict[str, float]]:
    rng = np.random.default_rng(config.seed)
    state = initialize_lattice(config)

    history = {
        "floor_variance": np.zeros(config.steps),
        "mean_deviation": np.zeros(config.steps),
        "residue_total": np.zeros(config.steps),
        "coupling_fraction": np.zeros(config.steps),
    }

    for step in range(config.steps):
        step_lattice(state, config, step, rng)
        history["floor_variance"][step] = np.var(state.deviation)
        history["mean_deviation"][step] = np.mean(state.deviation)
        history["residue_total"][step] = np.sum(state.residue)
        history["coupling_fraction"][step] = np.mean(state.coupled_edges)

    return history, summarize(history)


def paired_residue_control(config: SimulationConfig) -> dict[str, object]:
    enabled_history, enabled_summary = run_experiment(config)
    disabled_config = SimulationConfig(**{**config.__dict__, "residue_enabled": False})
    disabled_history, disabled_summary = run_experiment(disabled_config)
    return {
        "residue_enabled": {
            "history": enabled_history,
            "summary": enabled_summary,
        },
        "residue_disabled": {
            "history": disabled_history,
            "summary": disabled_summary,
        },
    }

