import pandas as pd

ARQUIVO = "data/sales_clean.csv"


def carregar_dados() -> pd.DataFrame:
    return pd.read_csv(ARQUIVO, sep=";", decimal=",", parse_dates=["data"])


def concluidos(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["status"] == "concluido"]


def receita_total(df: pd.DataFrame) -> float:
    return round(float(concluidos(df)["receita"].sum()), 2)


def total_pedidos(df: pd.DataFrame) -> int:
    return int(concluidos(df)["pedido_id"].nunique())


def ticket_medio(df: pd.DataFrame) -> float:
    pedidos = total_pedidos(df)
    if pedidos == 0:
        return 0.0
    return round(receita_total(df) / pedidos, 2)


def clientes_unicos(df: pd.DataFrame) -> int:
    return int(concluidos(df)["cliente_id"].nunique())


def taxa_cancelamento(df: pd.DataFrame) -> float:
    total = df["pedido_id"].nunique()
    if total == 0:
        return 0.0
    cancelados = df[df["status"] == "cancelado"]["pedido_id"].nunique()
    return round(cancelados / total * 100, 2)


def receita_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    return concluidos(df).groupby("mes", as_index=False)["receita"].sum().round(2)

def receita_por_periodo(df: pd.DataFrame, inicio: str, fim: str) -> dict:
    data_inicio = pd.to_datetime(inicio, format="%Y-%m-%d")
    data_fim = pd.to_datetime(fim, format="%Y-%m-%d")
    if data_inicio > data_fim:
        raise ValueError("A data de início é maior que a data de fim.")

    periodo = df[df["data"].between(data_inicio, data_fim)]
    return {
        "inicio": inicio,
        "fim": fim,
        "receita": receita_total(periodo),
        "pedidos": total_pedidos(periodo),
    }

if __name__ == "__main__":
    df = carregar_dados()
    print("Receita total:       ", receita_total(df))
    print("Pedidos:             ", total_pedidos(df))
    print("Ticket médio:        ", ticket_medio(df))
    print("Clientes únicos:     ", clientes_unicos(df))
    print("Taxa de cancelamento:", taxa_cancelamento(df))
    print(receita_por_mes(df))
    print(receita_por_periodo(df, "2025-01-01", "2025-03-31"))
