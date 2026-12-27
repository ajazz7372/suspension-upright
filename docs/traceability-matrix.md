# Requirements Traceability Matrix

Main aim: Lightweight by design, reliable by validation.
Vehicle baseline: 192 kg car + 68 kg driver = 260 kg nominal,
wheelbase 1550 mm, track 1200/1180 mm, tyre 16x7.5-10.
See docs/assumptions.csv for sources and status of every value.

Status key: Open = proof not yet produced. Closed = evidence filed.

## Upright (UP)
| ID | Requirement | Target | Evidence planned | Status |
|---|---|---|---|---|
| UP-01 | Survive combined braking + cornering load | Safety factor target set before FEA | Load calc + FEA report, mesh-converged | Open |
| UP-02 | Braking load case defined from baseline | 260 kg, bias 60-70% to validate | calculations/ braking model | Open |
| UP-03 | Cornering load case defined | Lateral g assumption labelled | calculations/ cornering model | Open |
| UP-04 | Bump load case defined | Vertical impact factor labelled | calculations/ bump model | Open |
| UP-05 | Camber gain quantified from geometry | Deg per 50 mm travel, measured in model | Python kinematics graph | Open |
| UP-06 | Bump steer minimised | Toe change near zero over travel | Python kinematics graph | Open |
| UP-07 | Package inside 10-inch rim with brake clearance | No interference in CAD assembly check | Fusion CAD + clearance check | Open |
| UP-08 | Bearing bore and retention defined | Bearing selected with load rating check | Bearing calc + CAD | Open |
| UP-09 | Caliper mount reacts braking torque | Torque from tyre radius 203 mm | Hand calc + FEA load case | Open |
| UP-10 | Mass minimised without violating UP-01 | Mass recorded each CAD version | CAD mass properties log | Open |
| UP-11 | Material justified by decision matrix | 7075-T6 candidate vs alternatives | Decision matrix document | Open |
| UP-12 | Manufacturable by CNC machining | DFM review, tool access checked | DFM notes + drawing | Open |
| UP-13 | Inspectable with standard metrology | GD&T datums measurable, CMM plan | GD&T drawing + metrology plan | Open |
| UP-14 | Failure modes analysed | DFMEA completed, actions closed | DFMEA document | Open |

## Chassis (CH)
| ID | Requirement | Target | Evidence planned | Status |
|---|---|---|---|---|
| CH-01 | Chassis mass | <= 34 kg (benchmark 36 kg) | CAD mass properties + cut list | Open |
| CH-02 | Torsional stiffness | Target set from benchmarks before FEA | FEA torsional analysis | Open |
| CH-03 | Rules-aware primary structure | Hoops, side impact, bulkhead per FSAE outline | Packaging sketches + rule check | Open |
| CH-04 | Driver packaging and egress | Template clearance in cockpit | Packaging layout side + top | Open |
| CH-05 | Triangulated bays | No unbraced rectangular bay in primary structure | V1 review checklist | Open |
| CH-06 | Suspension pickup loads reacted | Pickup load cases defined | Load calc + FEA | Open |
| CH-07 | Manufacturable tube structure | Cut list, weld sequence, jig concept | Manufacturing pack | Open |
| CH-08 | V1 to V2 improvement shown | Stiffness vs mass comparison | Redesign comparison document | Open |