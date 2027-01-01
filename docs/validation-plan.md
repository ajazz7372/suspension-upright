# Validation Plan — Suspension Upright

Aim: Lightweight by design, reliable by validation.
Baseline: 192 kg car + 68 kg driver = 260 kg, tyre radius 203 mm, front brake bias 65% nominal (60-70% range).

| ID | Load case | Input | Load at one front upright | Evidence |
|----|-----------|-------|---------------------------|----------|
| LC-1 | Braking 1.5g | 260 kg, 65% front bias | 1,243 N longitudinal, 252 Nm caliper torque | Calculation + FEA |
| LC-2 | Cornering 1.5g | Lateral, weight transfer TBD | TBD after transfer calc | Calculation + FEA |
| LC-3 | Bump 3g vertical | Quarter mass 65 kg | 1,913 N vertical | Calculation + FEA |
| LC-4 | Combined braking + cornering | LC-1 + LC-2 vector | Worst case, governs design | FEA, SF >= 1.5 on yield |

## Rules
- Safety factor target: >= 1.5 on yield under LC-4.
- Mass removal rejected if it breaks the safety factor target.
- Every load case labelled: assumed, benchmarked, calculated, or validated.
- FEA results reported with mesh convergence, not single-mesh colours.