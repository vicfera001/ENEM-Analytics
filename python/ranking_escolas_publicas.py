import pandas as pd
from pathlib import Path

arquivo_entrada = Path(
    "../data/processed/estatisticas_escolas_2025.csv"
)

arquivo_saida = Path(
    "../data/processed/ranking_escolas_publicas_2025.csv"
)

if not arquivo_entrada.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {arquivo_entrada.resolve()}"
    )

print("Lendo as estatísticas das escolas...")

df = pd.read_csv(
    arquivo_entrada,
    sep=";",
    encoding="utf-8-sig",
    dtype={"CO_ESCOLA": "Int64"},
)

# Dependência administrativa:
# 1 = federal
# 2 = estadual
# 3 = municipal
# 4 = privada
publicas = df[
    df["TP_DEPENDENCIA_ADM_ESC"].isin([1, 2, 3])
].copy()

# Exige pelo menos um resultado completo para entrar no ranking.
publicas = publicas[
    publicas["QT_RESULTADOS_COMPLETOS"] > 0
].copy()

# Nome provisório para escolas ainda não identificadas.
publicas["NO_ESCOLA_EXIBICAO"] = publicas["NO_ESCOLA"].fillna(
    "Escola não identificada"
)

# Ranking principal: média geral das cinco áreas.
publicas = publicas.sort_values(
    by=[
        "MEDIA_GERAL_5_AREAS",
        "QT_RESULTADOS_COMPLETOS",
    ],
    ascending=[False, False],
    na_position="last",
).reset_index(drop=True)

publicas.insert(
    0,
    "POSICAO_MEDIA_GERAL",
    range(1, len(publicas) + 1),
)

# Rankings por área.
publicas["POSICAO_MT"] = publicas["MEDIA_MT"].rank(
    method="min",
    ascending=False,
).astype("Int64")

publicas["POSICAO_REDACAO"] = publicas["MEDIA_REDACAO"].rank(
    method="min",
    ascending=False,
).astype("Int64")

publicas["POSICAO_CN"] = publicas["MEDIA_CN"].rank(
    method="min",
    ascending=False,
).astype("Int64")

publicas["POSICAO_CH"] = publicas["MEDIA_CH"].rank(
    method="min",
    ascending=False,
).astype("Int64")

publicas["POSICAO_LC"] = publicas["MEDIA_LC"].rank(
    method="min",
    ascending=False,
).astype("Int64")

colunas_saida = [
    "POSICAO_MEDIA_GERAL",
    "CO_ESCOLA",
    "NO_ESCOLA_EXIBICAO",
    "TP_DEPENDENCIA_ADM_ESC",
    "QT_REGISTROS",
    "QT_PRESENTES_4_PROVAS",
    "QT_RESULTADOS_COMPLETOS",
    "TAXA_RESULTADOS_COMPLETOS",
    "MEDIA_CN",
    "POSICAO_CN",
    "MEDIA_CH",
    "POSICAO_CH",
    "MEDIA_LC",
    "POSICAO_LC",
    "MEDIA_MT",
    "POSICAO_MT",
    "MEDIA_REDACAO",
    "POSICAO_REDACAO",
    "MEDIA_OBJETIVAS",
    "MEDIA_GERAL_5_AREAS",
]

ranking = publicas[colunas_saida].copy()

print("\nRanking das escolas públicas de São Caetano do Sul:\n")

colunas_resumo = [
    "POSICAO_MEDIA_GERAL",
    "CO_ESCOLA",
    "NO_ESCOLA_EXIBICAO",
    "QT_RESULTADOS_COMPLETOS",
    "MEDIA_MT",
    "MEDIA_REDACAO",
    "MEDIA_GERAL_5_AREAS",
]

print(
    ranking[colunas_resumo].to_string(
        index=False
    )
)

ranking.to_csv(
    arquivo_saida,
    sep=";",
    index=False,
    encoding="utf-8-sig",
)

print("\nArquivo salvo em:")
print(arquivo_saida)

print(
    f"\nTotal de escolas públicas no ranking: {len(ranking)}"
)
