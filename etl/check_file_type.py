
from pathlib import Path

files = [
    Path("data/raw/market_prices.csv"),
    Path("data/processed/karnataka_market_prices.csv")
]

for file_path in files:
    print("\nFile:", file_path)
    print("Exists:", file_path.exists())

    if file_path.exists():
        with open(file_path, "rb") as f:
            signature = f.read(8)

        print("First 8 bytes:", signature)

        if signature.startswith(b"PK"):
            print("Detected format: Excel/ZIP file")
        elif signature.startswith(b"\xD0\xCF\x11\xE0"):
            print("Detected format: Older Excel file")
        else:
            print("Detected format: Possibly text/CSV")
