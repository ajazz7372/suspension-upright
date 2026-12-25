import pandas as pd

rows = [
    ("Vehicle mass (with driver)", "250-300", "kg", "assumed - to validate", "Day 4 braking-force range"),
    ("Front brake bias", "60-70", "%", "assumed - to validate", "Day 6 research"),
    ("Wheelbase", "TBD", "mm", "to research", "Day 6 Formula Student sources"),
    ("Track width", "TBD", "mm", "to research", "Day 6 Formula Student sources"),
    ("Tyre size", "TBD", "-", "to research", "Day 6 Formula Student sources"),
]

assumptions = pd.DataFrame(
    rows,
    columns=["parameter", "value", "unit", "status", "source_or_note"],
)

print(assumptions.to_string(index=False))
assumptions.to_csv("docs/assumptions.csv", index=False)