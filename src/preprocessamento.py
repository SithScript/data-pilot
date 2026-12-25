from pathlib import Path

import pandas as pd

ORIGEM = Path("data/sales.csv")
DESTINO = Path("data/sales_clean.csv")


def limpar(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 1. Texto em data de verdade; o que não for data vira vazio (NaT)
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    # 2. " Concluido", "CONCLUIDO" e "concluído" viram "concluido"
    df["status"] = df["status"].str.strip().str.lower().str.replace("í", "i")

    # 3. Duplicados: só depois de padronizar o status
    df = df.drop_duplicates()

    # 4. Sem estes campos não dá para calcular receita nem mês
    df = df.dropna(subset=["data", "quantidade", "preco_unitario", "status"])

    # 5. Colunas novas
    df["receita"] = (df["quantidade"] * df["preco_unitario"]).round(2)
    df["mes"] = df["data"].dt.strftime("%Y-%m")

    return df


if __name__ == "__main__":
    bruto = pd.read_csv(ORIGEM)
    limpo = limpar(bruto)
    limpo.to_csv(DESTINO, sep=";", decimal=",", index=False)

    print(f"Linhas lidas:  {len(bruto)}")
    print(f"Linhas salvas: {len(limpo)}")
    print(f"IDs repetidos: {limpo['pedido_id'].duplicated().sum()}")
    print(f"Vazios:        {limpo.isna().sum().sum()}")
    print(limpo["status"].value_counts())
