from pathlib import Path
p=Path("csv_data.csv")
print(p.name)
print(p.stat().st_size)