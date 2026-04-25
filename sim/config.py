from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationConfig:
    sites: int = 128
    steps: int = 1000
    seed: int = 7
    alpha_write: float = 0.08
    beta_leak: float = 0.01
    coupling_strength: float = 0.12
    damping: float = 0.04
    noise_floor: float = 0.002
    phase_threshold: float = 0.8
    barrier_base: float = 0.05
    residue_enabled: bool = True
    drive_start: int = 100
    drive_duration: int = 60
    drive_amplitude: float = 0.2
    drive_center: int = 64
    drive_width: int = 10

