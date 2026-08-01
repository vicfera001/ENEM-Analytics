import pandas as pd
from pathlib import Path

arquivo_bruto = Path(
    "../data/raw/microdados_enem_2025/DADOS/RESULTADOS_2025.csv"
)

pasta_saida = Path("../data/processed/postgresql")
pasta_saida.mkdir(parents=True, exist_ok=True)

arquivo_fato = (
    pasta_saida / "fato_resultados_sao_caetano_2025.csv"
)

arquivo_dim = (
    pasta_saida / "dim_escolas_sao_caetano_2025.csv"
)

if not arquivo_bruto.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {arquivo_bruto.resolve()}"
    )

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

print("Lendo o arquivo bruto em blocos...")

blocos_sao_caetano = []

for numero_bloco, bloco in enumerate(
    pd.read_csv(
        arquivo_bruto,
        sep=";",
        encoding="latin1",
        usecols=colunas,
        chunksize=200_000,
        low_memory=False,
    ),
    start=1,
):
    filtro = (
        bloco["NO_MUNICIPIO_ESC"]
        .fillna("")
        .str.strip()
        .str.upper()
        == "SÃO CAETANO DO SUL"
    )

    recorte = bloco.loc[filtro].copy()

    if not recorte.empty:
        blocos_sao_caetano.append(recorte)
        print(
            f"Bloco {numero_bloco}: "
            f"{len(recorte)} registros encontrados"
        )

if not blocos_sao_caetano:
    raise RuntimeError(
        "Nenhum registro de São Caetano do Sul foi encontrado."
    )

df = pd.concat(
    blocos_sao_caetano,
    ignore_index=True,
)

colunas_inteiras = [
    "NU_SEQUENCIAL",
    "NU_ANO",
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

for coluna in colunas_inteiras:
    df[coluna] = df[coluna].astype("Int64")

# Arquivo de fatos
df.to_csv(
    arquivo_fato,
    sep=";",
    index=False,
    encoding="utf-8",
    na_rep="",
)

# Dimensão de escolas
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

dim.insert(
    1,
    "NO_ESCOLA",
    pd.NA,
)

dim.to_csv(
    arquivo_dim,
    sep=";",
    index=False,
    encoding="utf-8",
    na_rep="",
)

print("\nArquivos criados:")
print(arquivo_fato)
print(arquivo_dim)
print(f"\nResultados: {len(df):,}")
print(f"Escolas: {len(dim):,}")
