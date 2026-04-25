from pathlib import Path

import numpy as np

from .config import SimulationConfig
from .experiments import paired_residue_control
from .plots import plot_history


def save_csv(results: dict[str, object], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for label, payload in results.items():
        history = payload["history"]
        columns = ["floor_variance", "mean_deviation", "residue_total", "coupling_fraction"]
        data = np.column_stack([history[column] for column in columns])
        header = ",".join(columns)
        np.savetxt(output_dir / f"{label}.csv", data, delimiter=",", header=header, comments="")


def main() -> None:
    config = SimulationConfig()
    results = paired_residue_control(config)
    save_csv(results, Path("outputs/data"))
    plot_history(results, Path("outputs/figures"))

    for label, payload in results.items():
        print(label)
        for key, value in payload["summary"].items():
            print(f"  {key}: {value:.8f}")


if __name__ == "__main__":
    main()

