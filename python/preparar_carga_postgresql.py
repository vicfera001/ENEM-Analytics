import pandas as pd
from pathlib import Path

arquivo_entrada = Path(
    "../data/raw/microdados_enem_2025/DADOS/RESULTADOS_2025.csv"
)

pasta_saida = Path("../data/processed/postgresql")
pasta_saida.mkdir(parents=True, exist_ok=True)

arquivo_fato = pasta_saida / "fato_resultados_enem_2025.csv"
arquivo_escolas = pasta_saida / "dim_escolas_2025.csv"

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

if not arquivo_entrada.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {arquivo_entrada.resolve()}"
    )

print("Preparando arquivos para carga no PostgreSQL...")

primeiro_bloco = True
escolas_acumuladas = []

for numero_bloco, bloco in enumerate(
    pd.read_csv(
        arquivo_entrada,
        sep=";",
        encoding="latin1",
        usecols=colunas,
        chunksize=200_000,
        low_memory=False,
    ),
    start=1,
):
    print(f"Processando bloco {numero_bloco}...")

    bloco["CO_ESCOLA"] = bloco["CO_ESCOLA"].astype("Int64")
    bloco["CO_MUNICIPIO_ESC"] = bloco[
        "CO_MUNICIPIO_ESC"
    ].astype("Int64")
    bloco["CO_UF_ESC"] = bloco["CO_UF_ESC"].astype("Int64")

    bloco.to_csv(
        arquivo_fato,
        sep=";",
        index=False,
        encoding="utf-8",
        mode="w" if primeiro_bloco else "a",
        header=primeiro_bloco,
        na_rep="",
    )

    escolas = bloco[
        [
            "CO_ESCOLA",
            "NO_MUNICIPIO_ESC",
            "SG_UF_ESC",
            "TP_DEPENDENCIA_ADM_ESC",
            "TP_LOCALIZACAO_ESC",
            "TP_SIT_FUNC_ESC",
        ]
    ].dropna(subset=["CO_ESCOLA"])

    escolas_acumuladas.append(escolas)

    primeiro_bloco = False

dim_escolas = pd.concat(
    escolas_acumuladas,
    ignore_index=True,
)

dim_escolas["CO_ESCOLA"] = dim_escolas["CO_ESCOLA"].astype("Int64")

dim_escolas = (
    dim_escolas
    .drop_duplicates(subset=["CO_ESCOLA"])
    .rename(
        columns={
            "CO_ESCOLA": "co_escola",
            "NO_MUNICIPIO_ESC": "no_municipio",
            "SG_UF_ESC": "sg_uf",
            "TP_DEPENDENCIA_ADM_ESC": "tp_dependencia_adm",
            "TP_LOCALIZACAO_ESC": "tp_localizacao",
            "TP_SIT_FUNC_ESC": "tp_situacao_funcionamento",
        }
    )
)

dim_escolas["no_escola"] = pd.NA

dim_escolas = dim_escolas[
    [
        "co_escola",
        "no_escola",
        "no_municipio",
        "sg_uf",
        "tp_dependencia_adm",
        "tp_localizacao",
        "tp_situacao_funcionamento",
    ]
]

dim_escolas.to_csv(
    arquivo_escolas,
    sep=";",
    index=False,
    encoding="utf-8",
    na_rep="",
)

print("\nArquivos criados:")
print(arquivo_fato)
print(arquivo_escolas)
