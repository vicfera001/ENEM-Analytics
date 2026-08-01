import pandas as pd
from pathlib import Path

arquivo = Path(
    "../data/raw/microdados_enem_2025/DADOS/RESULTADOS_2025.csv"
)

colunas = [
    "CO_ESCOLA",
    "NO_MUNICIPIO_ESC",
    "SG_UF_ESC",
    "TP_DEPENDENCIA_ADM_ESC",
    "TP_PRESENCA_CN",
    "TP_PRESENCA_CH",
    "TP_PRESENCA_LC",
    "TP_PRESENCA_MT",
    "NU_NOTA_CN",
    "NU_NOTA_CH",
    "NU_NOTA_LC",
    "NU_NOTA_MT",
    "NU_NOTA_REDACAO",
]

print("Lendo os resultados de São Caetano do Sul...")

partes = []

for bloco in pd.read_csv(
    arquivo,
    sep=";",
    encoding="latin1",
    usecols=colunas,
    chunksize=200_000,
    low_memory=False,
):
    filtro = bloco["NO_MUNICIPIO_ESC"].str.upper() == "SÃO CAETANO DO SUL"
    partes.append(bloco.loc[filtro])

dados = pd.concat(partes, ignore_index=True)

print(f"\nRegistros encontrados: {len(dados):,}")

print("\nEscolas identificadas:")
escolas = (
    dados[["CO_ESCOLA", "NO_MUNICIPIO_ESC"]]
    .drop_duplicates()
    .sort_values("CO_ESCOLA")
)

print(escolas.to_string(index=False))

dados.to_csv(
    "../data/processed/resultados_sao_caetano_2025.csv",
    sep=";",
    index=False,
    encoding="utf-8-sig",
)

print("\nArquivo salvo em:")
print("../data/processed/resultados_sao_caetano_2025.csv")
