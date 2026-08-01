import pandas as pd
from pathlib import Path

arquivo_entrada = Path(
    "../data/processed/resultados_sao_caetano_2025.csv"
)

arquivo_saida = Path(
    "../data/processed/participantes_por_escola_2025.csv"
)

if not arquivo_entrada.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {arquivo_entrada.resolve()}"
    )

print("Lendo os dados de São Caetano do Sul...")

df = pd.read_csv(
    arquivo_entrada,
    sep=";",
    encoding="utf-8-sig",
    low_memory=False
)

# Remove registros sem código de escola
df = df.dropna(subset=["CO_ESCOLA"]).copy()

# Corrige o código da escola, removendo o .0
df["CO_ESCOLA"] = df["CO_ESCOLA"].astype("Int64")

# Conta quantos registros existem por escola
tabela = (
    df.groupby(
        [
            "CO_ESCOLA",
            "NO_MUNICIPIO_ESC",
            "SG_UF_ESC",
            "TP_DEPENDENCIA_ADM_ESC"
        ],
        dropna=False
    )
    .size()
    .reset_index(name="QT_REGISTROS")
    .sort_values(
        by="QT_REGISTROS",
        ascending=False
    )
)

print("\nParticipantes por escola:\n")

print(
    tabela.to_string(
        index=False
    )
)

tabela.to_csv(
    arquivo_saida,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print("\nArquivo salvo em:")
print(arquivo_saida)
