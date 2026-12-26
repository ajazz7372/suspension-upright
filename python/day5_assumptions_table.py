import pandas as pd

rows = [
    ("Vehicle mass (car only)", "192", "kg", "assumed - benchmarked", "FS teams 210-283 kg with driver; good concepts car <200 kg"),
    ("Driver mass", "68", "kg", "assumed", "Standard FS driver allowance"),
    ("Vehicle mass (with driver)", "260 nominal, 250-300 range", "kg", "assumed - benchmarked", "192 + 68; range kept for sensitivity"),
    ("Front brake bias", "60-70", "%", "assumed - to validate", "Weight-transfer calc to confirm"),
    ("Wheelbase", "1550", "mm", "benchmarked", "FS cluster 1530-1590; rule min 1525"),
    ("Track width front", "1200", "mm", "benchmarked", "FS cluster around 1200"),
    ("Track width rear", "1180", "mm", "benchmarked", "FS rear cluster 1150-1240"),
    ("Tyre size", "16x7.5-10", "-", "benchmarked", "Modern EV FS standard (Hoosier type)"),
]

assumptions = pd.DataFrame(
    rows,
    columns=["parameter", "value", "unit", "status", "source_or_note"],
)

print(assumptions.to_string(index=False))
assumptions.to_csv("docs/assumptions.csv", index=False)