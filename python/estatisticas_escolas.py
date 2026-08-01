import pandas as pd
from pathlib import Path

arquivo_resultados = Path(
    "../data/processed/resultados_sao_caetano_2025.csv"
)

arquivo_catalogo = Path(
    "../data/processed/dim_escolas_sao_caetano_2025.csv"
)

arquivo_saida = Path(
    "../data/processed/estatisticas_escolas_2025.csv"
)

if not arquivo_resultados.exists():
    raise FileNotFoundError(
        f"Arquivo de resultados não encontrado: "
        f"{arquivo_resultados.resolve()}"
    )

print("Lendo os resultados de São Caetano do Sul...")

df = pd.read_csv(
    arquivo_resultados,
    sep=";",
    encoding="utf-8-sig",
    low_memory=False,
)

df = df.dropna(subset=["CO_ESCOLA"]).copy()
df["CO_ESCOLA"] = df["CO_ESCOLA"].astype("Int64")

colunas_presenca = [
    "TP_PRESENCA_CN",
    "TP_PRESENCA_CH",
    "TP_PRESENCA_LC",
    "TP_PRESENCA_MT",
]

colunas_notas_objetivas = [
    "NU_NOTA_CN",
    "NU_NOTA_CH",
    "NU_NOTA_LC",
    "NU_NOTA_MT",
]

colunas_notas_completas = [
    "NU_NOTA_CN",
    "NU_NOTA_CH",
    "NU_NOTA_LC",
    "NU_NOTA_MT",
    "NU_NOTA_REDACAO",
]

# Presença 1 = participante presente.
df["PRESENTE_4_PROVAS"] = (
    df[colunas_presenca].eq(1).all(axis=1)
)

# Resultado completo: presença nas quatro provas objetivas
# e nota de redação disponível.
df["RESULTADO_COMPLETO"] = (
    df["PRESENTE_4_PROVAS"]
    & df["NU_NOTA_REDACAO"].notna()
    & df[colunas_notas_objetivas].notna().all(axis=1)
)

# Médias individuais.
df["MEDIA_OBJETIVAS"] = df[colunas_notas_objetivas].mean(
    axis=1
)

df["MEDIA_GERAL_5_AREAS"] = df[colunas_notas_completas].mean(
    axis=1
)

resultados = []

for codigo, grupo in df.groupby("CO_ESCOLA"):
    presentes = grupo[
        grupo["PRESENTE_4_PROVAS"]
    ].copy()

    completos = grupo[
        grupo["RESULTADO_COMPLETO"]
    ].copy()

    resultados.append(
        {
            "CO_ESCOLA": int(codigo),
            "NO_MUNICIPIO_ESC": grupo[
                "NO_MUNICIPIO_ESC"
            ].iloc[0],
            "SG_UF_ESC": grupo["SG_UF_ESC"].iloc[0],
            "TP_DEPENDENCIA_ADM_ESC": grupo[
                "TP_DEPENDENCIA_ADM_ESC"
            ].iloc[0],
            "QT_REGISTROS": len(grupo),
            "QT_PRESENTES_4_PROVAS": len(presentes),
            "QT_RESULTADOS_COMPLETOS": len(completos),
            "TAXA_RESULTADOS_COMPLETOS": (
                len(completos) / len(grupo) * 100
                if len(grupo) > 0
                else 0
            ),
            "MEDIA_CN": completos["NU_NOTA_CN"].mean(),
            "MEDIANA_CN": completos["NU_NOTA_CN"].median(),
            "MEDIA_CH": completos["NU_NOTA_CH"].mean(),
            "MEDIANA_CH": completos["NU_NOTA_CH"].median(),
            "MEDIA_LC": completos["NU_NOTA_LC"].mean(),
            "MEDIANA_LC": completos["NU_NOTA_LC"].median(),
            "MEDIA_MT": completos["NU_NOTA_MT"].mean(),
            "MEDIANA_MT": completos["NU_NOTA_MT"].median(),
            "MEDIA_REDACAO": completos[
                "NU_NOTA_REDACAO"
            ].mean(),
            "MEDIANA_REDACAO": completos[
                "NU_NOTA_REDACAO"
            ].median(),
            "MEDIA_OBJETIVAS": completos[
                "MEDIA_OBJETIVAS"
            ].mean(),
            "MEDIA_GERAL_5_AREAS": completos[
                "MEDIA_GERAL_5_AREAS"
            ].mean(),
            "DESVIO_PADRAO_MT": completos[
                "NU_NOTA_MT"
            ].std(),
            "DESVIO_PADRAO_REDACAO": completos[
                "NU_NOTA_REDACAO"
            ].std(),
        }
    )

estatisticas = pd.DataFrame(resultados)

# Acrescenta o nome da escola, quando disponível.
if arquivo_catalogo.exists():
    catalogo = pd.read_csv(
        arquivo_catalogo,
        sep=";",
        encoding="utf-8-sig",
        dtype={"CO_ESCOLA": "Int64"},
    )

    catalogo = catalogo[
        ["CO_ESCOLA", "NO_ESCOLA"]
    ].drop_duplicates()

    estatisticas = estatisticas.merge(
        catalogo,
        on="CO_ESCOLA",
        how="left",
    )
else:
    estatisticas["NO_ESCOLA"] = pd.NA

colunas_decimais = [
    "TAXA_RESULTADOS_COMPLETOS",
    "MEDIA_CN",
    "MEDIANA_CN",
    "MEDIA_CH",
    "MEDIANA_CH",
    "MEDIA_LC",
    "MEDIANA_LC",
    "MEDIA_MT",
    "MEDIANA_MT",
    "MEDIA_REDACAO",
    "MEDIANA_REDACAO",
    "MEDIA_OBJETIVAS",
    "MEDIA_GERAL_5_AREAS",
    "DESVIO_PADRAO_MT",
    "DESVIO_PADRAO_REDACAO",
]

estatisticas[colunas_decimais] = (
    estatisticas[colunas_decimais].round(2)
)

colunas_saida = [
    "CO_ESCOLA",
    "NO_ESCOLA",
    "NO_MUNICIPIO_ESC",
    "SG_UF_ESC",
    "TP_DEPENDENCIA_ADM_ESC",
    "QT_REGISTROS",
    "QT_PRESENTES_4_PROVAS",
    "QT_RESULTADOS_COMPLETOS",
    "TAXA_RESULTADOS_COMPLETOS",
    "MEDIA_CN",
    "MEDIANA_CN",
    "MEDIA_CH",
    "MEDIANA_CH",
    "MEDIA_LC",
    "MEDIANA_LC",
    "MEDIA_MT",
    "MEDIANA_MT",
    "MEDIA_REDACAO",
    "MEDIANA_REDACAO",
    "MEDIA_OBJETIVAS",
    "MEDIA_GERAL_5_AREAS",
    "DESVIO_PADRAO_MT",
    "DESVIO_PADRAO_REDACAO",
]

estatisticas = estatisticas[colunas_saida]

estatisticas = estatisticas.sort_values(
    by="MEDIA_GERAL_5_AREAS",
    ascending=False,
    na_position="last",
)

print("\nEstatísticas por escola:\n")

colunas_resumo = [
    "CO_ESCOLA",
    "NO_ESCOLA",
    "QT_REGISTROS",
    "QT_RESULTADOS_COMPLETOS",
    "MEDIA_MT",
    "MEDIA_REDACAO",
    "MEDIA_GERAL_5_AREAS",
]

print(
    estatisticas[colunas_resumo].to_string(
        index=False
    )
)

estatisticas.to_csv(
    arquivo_saida,
    sep=";",
    index=False,
    encoding="utf-8-sig",
)

print("\nArquivo salvo em:")
print(arquivo_saida)
