import pandas as pd
from pathlib import Path

entrada = Path(
    "../data/raw/microdados_enem_2025/DADOS/RESULTADOS_2025.csv"
)

saida = Path(
    "../data/processed/postgresql"
)

saida.mkdir(parents=True, exist_ok=True)

arquivo = saida / "fato_resultados_amostra.csv"

colunas = [
    "NU_SEQUENCIAL",
    "NU_ANO",
    "CO_ESCOLA",
    "CO_MUNICIPIO_ESC",
    "NO_MUNICIPIO_ESC",
    "CO_UF_ESC",
    "SG_UF_ESC",
    "TP_DEPENDENCIA_ADM_ESC",
    "TP_LOCALIZACAO_ESC",
    "TP_SIT_FUNC_ESC",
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

df = pd.read_csv(
    entrada,
    sep=";",
    encoding="latin1",
    usecols=colunas,
    nrows=10000,
)

colunas_inteiras_nullable = [
    "CO_ESCOLA",
    "CO_MUNICIPIO_ESC",
    "CO_UF_ESC",
    "TP_DEPENDENCIA_ADM_ESC",
    "TP_LOCALIZACAO_ESC",
    "TP_SIT_FUNC_ESC",
    "TP_PRESENCA_CN",
    "TP_PRESENCA_CH",
    "TP_PRESENCA_LC",
    "TP_PRESENCA_MT",
]

for coluna in colunas_inteiras_nullable:
    df[coluna] = df[coluna].astype("Int64")

df.to_csv(
    arquivo,
    sep=";",
    index=False,
    encoding="utf-8",
)

print("Arquivo criado:")
print(arquivo)
print(f"Registros: {len(df):,}")
