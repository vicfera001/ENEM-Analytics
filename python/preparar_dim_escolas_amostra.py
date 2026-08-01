import pandas as pd
from pathlib import Path

entrada = Path(
    "../data/processed/postgresql/fato_resultados_amostra.csv"
)

saida = Path(
    "../data/processed/postgresql/dim_escolas_amostra.csv"
)

if not entrada.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {entrada.resolve()}"
    )

df = pd.read_csv(
    entrada,
    sep=";",
    encoding="utf-8",
    low_memory=False,
)

dim = (
    df[
        [
            "CO_ESCOLA",
            "NO_MUNICIPIO_ESC",
            "SG_UF_ESC",
            "TP_DEPENDENCIA_ADM_ESC",
            "TP_LOCALIZACAO_ESC",
            "TP_SIT_FUNC_ESC",
        ]
    ]
    .dropna(subset=["CO_ESCOLA"])
    .drop_duplicates(subset=["CO_ESCOLA"])
    .copy()
)

dim["CO_ESCOLA"] = dim["CO_ESCOLA"].astype("Int64")

colunas_inteiras = [
    "TP_DEPENDENCIA_ADM_ESC",
    "TP_LOCALIZACAO_ESC",
    "TP_SIT_FUNC_ESC",
]

for coluna in colunas_inteiras:
    dim[coluna] = dim[coluna].astype("Int64")

dim["NO_ESCOLA"] = pd.NA

dim = dim[
    [
        "CO_ESCOLA",
        "NO_ESCOLA",
        "NO_MUNICIPIO_ESC",
        "SG_UF_ESC",
        "TP_DEPENDENCIA_ADM_ESC",
        "TP_LOCALIZACAO_ESC",
        "TP_SIT_FUNC_ESC",
    ]
]

dim.to_csv(
    saida,
    sep=";",
    index=False,
    encoding="utf-8",
    na_rep="",
)

print("Arquivo criado:")
print(saida)
print(f"Escolas: {len(dim):,}")
