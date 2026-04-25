# Dynamic Topological Pockets Plan

## Core Direction

This project has two linked outputs:

1. A defensible theoretical paper.
2. A simulation program that tests the model's distinct prediction: residue-dependent hysteresis and memory in vacuum-like fluctuations.

The paper should frame the idea as a process/topological analogue model, not as established physics:

> A vacuum-like floor emerges when event-chain continuation cannot reach perfect zero deviation. Dynamic pockets accumulate residue, and that residue biases later coupling, fluctuation, and recoupling behavior.

## Program Plan

Build a small simulation first, using Python.

Core model objects:

- `Grid`: 1D or 2D lattice of sites.
- `Site`: stores deviation `D`, residue `R`, phase `phi`, barrier value, and pocket depth.
- `Pocket`: localized basin where residue and deviation stabilize.
- `Edges`: coupling links between neighboring sites.
- `Drive`: external pulse applied to selected regions.
- `Metrics`: variance, autocorrelation, pocket lifetime, recoupling probability, hysteresis.

Minimum equations:

```text
R_i(t+1) = R_i(t) + alpha * captured_deviation - beta * R_i(t)

D_i(t+1) = floor_noise + pocket_effect(R_i) + neighbor_coupling + leakage

Couple(i,j) = true if E_event >= Barrier(i,j) and phase_mismatch <= theta

Decouple(i,j) = true if phase_mismatch > theta or Barrier(i,j) > E_event
```

Simulation runs:

1. `baseline`: no drive, residue enabled.
2. `single_pulse`: drive once, then relax.
3. `repeated_pulse`: repeated drive/relax cycles.
4. `residue_disabled_control`: same runs with `R = 0`.
5. `recoupling_scan`: after relaxation, test whether previous drive history changes recoupling probability.

Primary output plots:

- floor variance over time
- residue map / pocket map
- autocorrelation decay
- recoupling probability after relaxation
- hysteresis loop: drive strength vs floor response
- comparison: residue-enabled vs residue-disabled

Success condition:

```text
Residue-enabled runs show delayed correlations, biased recoupling, or hysteresis that controls do not show.
```

## Project Structure

```text
vacuum_pockets/
  README.md
  plan.md
  paper/
    outline.md
    draft.md
    definitions.md
  sim/
    config.py
    lattice.py
    dynamics.py
    experiments.py
    metrics.py
    plots.py
    run.py
  outputs/
    figures/
    data/
```

## Paper Plan

Working title:

`Dynamic Topological Pockets as a Vacuum-Like Deviation Floor`

Recommended sections:

1. **Introduction**
   Explain the motivation: vacuum as not absolute absence, but the lowest admissible dynamic condition.

2. **Definitions**
   Define `C`, event chains, phase units, pockets, residue, deviation, coupling, decoupling, recoupling, and floor.

3. **Model Assumptions**
   State clearly that this is a candidate process model, not a derivation of QFT.

4. **Dynamic Topological Pockets**
   Explain how localized residue creates curvature-like basins.

5. **Coupling Rules**
   Formalize when event chains continue, break, or reconnect.

6. **Vacuum-Like Floor**
   Define the nonzero deviation floor as the minimum dynamic activity required for continuation.

7. **Distinct Prediction**
   Focus on history-dependent fluctuation statistics.

8. **Simulation Protocol**
   Describe the lattice model, variables, controls, runs, and metrics.

9. **Comparison to Standard Language**
   Carefully compare with QFT vacuum fluctuations, Casimir-type systems, dynamical Casimir effects, and decoherence without claiming equivalence.

10. **Limitations**
    Say this is an analogue/process model unless and until mapped to established physical quantities.

11. **Conclusion**
    Vacuum-like behavior is modeled as constrained continuation, not emptiness.

## First Implementation Milestone

Start with a 1D simulation because it is easier to debug and explain in the paper.

Minimum viable program:

- 1D lattice with `N` sites.
- `D`, `R`, and phase per site.
- Neighbor coupling rule.
- External pulse drive.
- Residue write/leak rule.
- Baseline/control comparison.
- CSV output.
- 3 to 5 plots.

After that works, extend to 2D for better pocket visualization.

