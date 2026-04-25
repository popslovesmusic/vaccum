from dataclasses import dataclass

import numpy as np

from .config import SimulationConfig


@dataclass
class LatticeState:
    deviation: np.ndarray
    residue: np.ndarray
    phase: np.ndarray
    barriers: np.ndarray
    coupled_edges: np.ndarray


def initialize_lattice(config: SimulationConfig) -> LatticeState:
    rng = np.random.default_rng(config.seed)
    deviation = rng.normal(0.0, config.noise_floor, config.sites)
    residue = np.zeros(config.sites)
    phase = rng.uniform(-np.pi, np.pi, config.sites)
    barriers = np.full(config.sites - 1, config.barrier_base)
    coupled_edges = np.ones(config.sites - 1, dtype=bool)
    return LatticeState(deviation, residue, phase, barriers, coupled_edges)

