# Dynamic Topological Pockets

This repository contains a theoretical paper draft and simulation program for:

`Dynamic Topological Pockets as a Vacuum-Like Deviation Floor`

The project treats the proposal as a candidate process/topological analogue model, not established physics. The first simulation target is to test whether residue-enabled dynamic pockets produce history-dependent vacuum-like fluctuation statistics that are absent from residue-disabled controls.

## Layout

```text
paper/      Paper outline, definitions, and draft text.
sim/        Python simulation scaffold.
outputs/    Generated data and figures.
plan.md     Working plan for the paper and program.
```

## First Milestone

Run a 1D lattice simulation with:

- deviation `D`
- residue `R`
- phase `phi`
- coupling/decoupling between neighbors
- pulse drive and relaxation
- residue-enabled and residue-disabled comparison runs

