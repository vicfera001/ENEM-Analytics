import pandas as pd
from pathlib import Path

arquivo = Path(
    "../data/raw/microdados_enem_2025/DADOS/PARTICIPANTES_2025.csv"
)

if not arquivo.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {arquivo.resolve()}"
    )

print("Lendo apenas cinco registros de PARTICIPANTES_2025...")

df = pd.read_csv(
    arquivo,
    sep=";",
    encoding="latin1",
    nrows=5,
    low_memory=False,
)

print("\nCOLUNAS DE PARTICIPANTES_2025\n")

for numero, coluna in enumerate(df.columns, start=1):
    print(f"{numero:02d}. {coluna}")

print(f"\nQuantidade total de colunas: {len(df.columns)}")

print("\nPrimeiros cinco registros:")
print(df.head())

print("\nTipos inferidos pelo Pandas:")
print(df.dtypes.to_string())
