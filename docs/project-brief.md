# Project Brief — Suspension Upright (Steering Knuckle) Design


## Main Aim
Lightweight by design, reliable by validation.

## Purpose
Design and validate a front suspension upright for a Formula Student car,
end to end: requirements, kinematics, load cases, CAD, FEA, DFMEA,
GD&T drawing, manufacturing and metrology plan. Component-level scope;
the full vehicle is context, not the design object.

## Vehicle baseline (benchmarked, see docs/assumptions.csv)
- Mass: 192 kg car + 68 kg driver = 260 kg nominal (250-300 sensitivity)
- Wheelbase: 1550 mm | Track: 1200 mm front / 1180 mm rear
- Tyre: 16x7.5-10 | Front brake bias: 60-70% (to validate)

## Interfaces (what the upright connects to)
- Wheel hub and bearing (bore, bearing seat, retention)
- Brake caliper mount (braking torque reaction)
- Upper and lower wishbone pickups (cornering/bump loads)
- Steering arm / tie-rod pickup (steering force, bump steer control)

## Load cases to design for
1. Braking (longitudinal force + caliper torque)
2. Cornering (lateral force at contact patch)
3. Bump (vertical impact load)
4. Combined braking + cornering (worst case)
5. EV sensitivity: higher mass, regenerative braking contribution

## Constraints
- Package inside 10-inch rim envelope with brake disc clearance
- Manufacturable by CNC machining; inspectable with standard metrology
- Material to justify (7075-T6 candidate): strength, cost, corrosion

## Success criteria
- FEA safety factor target met under combined load case, mesh-converged
- Camber/toe behaviour quantified from geometry, not dummy relations
- GD&T drawing a machinist and inspector can both work from
- Every number traceable: assumed, benchmarked, calculated or validated