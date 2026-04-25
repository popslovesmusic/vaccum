import numpy as np


def autocorrelation(values: np.ndarray, max_lag: int = 100) -> np.ndarray:
    centered = values - np.mean(values)
    denom = np.dot(centered, centered)
    if denom == 0:
        return np.zeros(max_lag)
    return np.array([
        np.dot(centered[:-lag], centered[lag:]) / denom if lag else 1.0
        for lag in range(max_lag)
    ])


def summarize(history: dict[str, np.ndarray]) -> dict[str, float]:
    floor_variance = history["floor_variance"]
    coupling_fraction = history["coupling_fraction"]
    residue_total = history["residue_total"]
    return {
        "mean_floor_variance": float(np.mean(floor_variance)),
        "final_floor_variance": float(floor_variance[-1]),
        "mean_coupling_fraction": float(np.mean(coupling_fraction)),
        "final_residue_total": float(residue_total[-1]),
    }

