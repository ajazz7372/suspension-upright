# Chassis Brief — Formula Student Spaceframe (Design & Analysis Study)

## Main Aim
Lightweight by design, reliable by validation.

Status: simplified design study, rules-aware, not built.
Modelling first; FEA analysis after upright FEA baseline,
so FEA method transfers from the upright project.

## Vehicle baseline (same car as upright project)
- Wheelbase: 1550 mm | Track: 1200 mm front / 1180 mm rear
- Mass: 192 kg car + 68 kg driver = 260 kg nominal
- Tyre: 16x7.5-10

## Targets (function first)
- Chassis mass: <= 34 kg (benchmark: published FSAE chassis+suspension
  graduation project, 36 kg, AISI 4130, 2.0 mm primary / 1.2 mm
  secondary tubes)
- Torsional stiffness: target to set from benchmark research before FEA
- Material: AISI 4130 chromoly steel tube (starting point, justify)

## Rules that shape the frame (FSAE, to verify in current rulebook)
- Main roll hoop and front roll hoop: required structure, bracing
- Side impact structure: required tubes at driver hip/shoulder height
- Front bulkhead and bulkhead support: front structure + bracing
- Minimum tube sizes/materials for primary structure
- Driver template clearance and egress opening

## Phases
1. Rules + brief (this document)
2. Packaging layout: driver, motor/battery, pickups (side + top view)
3. Spaceframe CAD in Fusion 360: nodes first, tubes meet at nodes
4. FEA torsional stiffness + suspension pickup load cases
   (after upright FEA baseline)
5. V1 vs V2 redesign comparison: stiffness vs mass
6. Manufacturing: tube cut list, weld sequence, jig concept
7. Case-study write-up, honestly labelled