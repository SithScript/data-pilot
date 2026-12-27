import json

from src import metricas


def receita_mensal(df):
    return metricas.receita_por_mes(df).to_dict(orient="records")


# Nome que o modelo conhece -> função Python que calcula
FUNCOES = {
    "receita_total": metricas.receita_total,
    "total_pedidos": metricas.total_pedidos,
    "ticket_medio": metricas.ticket_medio,
    "clientes_unicos": metricas.clientes_unicos,
    "taxa_cancelamento": metricas.taxa_cancelamento,
    "receita_por_mes": receita_mensal,
    "receita_por_periodo": metricas.receita_por_periodo,
}


def descrever(nome: str, descricao: str, parametros: dict | None = None) -> dict:
    parametros = parametros or {}
    return {
        "type": "function",
        "function": {
            "name": nome,
            "description": descricao,
            "parameters": {
                "type": "object",
                "properties": parametros,
                "required": list(parametros),
            },
        },
    }


# O "cardápio" que o modelo lê para escolher
FERRAMENTAS = [
    descrever(
        "receita_total",
        "Receita total em reais, somando todos os pedidos concluídos. "
        "Use para faturamento ou total vendido em dinheiro.",
    ),
    descrever(
        "total_pedidos",
        "Quantidade de pedidos concluídos. Use para número de vendas.",
    ),
    descrever(
        "ticket_medio",
        "Valor médio em reais de cada pedido concluído.",
    ),
    descrever(
        "clientes_unicos",
        "Quantidade de clientes diferentes com pedido concluído.",
    ),
    descrever(
        "taxa_cancelamento",
        "Percentual de pedidos cancelados sobre todos os pedidos.",
    ),
    descrever(
        "receita_por_mes",
        "Receita em reais de cada mês. Use para comparar meses ou "
        "achar o melhor e o pior mês.",
    ),
    descrever(
        "receita_por_periodo",
        "Receita em reais e quantidade de pedidos concluídos entre duas "
        "datas. Use para trimestre, semestre, quinzena ou qualquer "
        "intervalo de dias. Os dados são de 2025: se a pergunta não "
        "disser o ano, use 2025.",
        {
            "inicio": {
                "type": "string",
                "description": "Primeiro dia, no formato AAAA-MM-DD",
            },
            "fim": {
                "type": "string",
                "description": "Último dia, no formato AAAA-MM-DD",
            },
        },
    ),
]


def executar(nome: str, argumentos: str, df) -> str:
    if nome not in FUNCOES:
        return json.dumps({"erro": f"Ferramenta desconhecida: {nome}"})
    try:
        parametros = json.loads(argumentos or "{}")
        resultado = FUNCOES[nome](df, **parametros)
    except (TypeError, ValueError) as erro:
        return json.dumps({"erro": str(erro)}, ensure_ascii=False)
    return json.dumps({"resultado": resultado}, ensure_ascii=False)
