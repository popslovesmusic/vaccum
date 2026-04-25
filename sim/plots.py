from pathlib import Path

import matplotlib.pyplot as plt


def plot_history(results: dict[str, object], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    for metric in ["floor_variance", "residue_total", "coupling_fraction"]:
        plt.figure(figsize=(10, 5))
        for label, payload in results.items():
            history = payload["history"]
            plt.plot(history[metric], label=label)
        plt.title(metric.replace("_", " ").title())
        plt.xlabel("Step")
        plt.ylabel(metric)
        plt.legend()
        plt.tight_layout()
        plt.savefig(output_dir / f"{metric}.png", dpi=150)
        plt.close()

