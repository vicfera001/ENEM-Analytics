import pandas as pd
from pathlib import Path

arquivo_entrada = Path(
    "../data/processed/participantes_por_escola_2025.csv"
)

arquivo_saida = Path(
    "../data/processed/dim_escolas_sao_caetano_2025.csv"
)

if not arquivo_entrada.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {arquivo_entrada.resolve()}"
    )

# Catálogo inicialmente conhecido.
# Novas escolas poderão ser adicionadas gradualmente.
nomes_escolas = {
    35006027: (
        "Colégio Universitário da Universidade Municipal "
        "de São Caetano do Sul"
    ),
    35051147: (
        "EME Prof.ª Alcina Dantas Feijão"
    ),
    35049669: (
        "ETEC Jorge Street"
    ),
}

print("Lendo a tabela de escolas...")

df = pd.read_csv(
    arquivo_entrada,
    sep=";",
    encoding="utf-8-sig",
    dtype={"CO_ESCOLA": "Int64"}
)

# Associa o nome oficial quando já conhecido.
df["NO_ESCOLA"] = df["CO_ESCOLA"].map(nomes_escolas)

# Identifica os códigos que ainda não foram catalogados.
df["STATUS_IDENTIFICACAO"] = df["NO_ESCOLA"].apply(
    lambda nome: "Identificada" if pd.notna(nome) else "Pendente"
)

# Reorganiza as colunas.
colunas_saida = [
    "CO_ESCOLA",
    "NO_ESCOLA",
    "NO_MUNICIPIO_ESC",
    "SG_UF_ESC",
    "TP_DEPENDENCIA_ADM_ESC",
    "QT_REGISTROS",
    "STATUS_IDENTIFICACAO",
]

catalogo = df[colunas_saida].sort_values(
    by=["STATUS_IDENTIFICACAO", "QT_REGISTROS"],
    ascending=[True, False]
)

print("\nCatálogo de escolas:\n")
print(catalogo.to_string(index=False))

catalogo.to_csv(
    arquivo_saida,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print("\nArquivo salvo em:")
print(arquivo_saida)

print(
    f"\nEscolas identificadas: "
    f"{(catalogo['STATUS_IDENTIFICACAO'] == 'Identificada').sum()}"
)

print(
    f"Escolas pendentes: "
    f"{(catalogo['STATUS_IDENTIFICACAO'] == 'Pendente').sum()}"
)
