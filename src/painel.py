import plotly.express as px
import streamlit as st

from src.metricas import (
    receita_por_mes,
    receita_total,
    ticket_medio,
    total_pedidos,
)


def formatar_reais(valor: float) -> str:
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def mostrar_painel(df):
    st.title("Painel de vendas")

    # 1. Filtro
    categorias = sorted(df["categoria"].unique())
    escolhidas = st.sidebar.multiselect("Categorias", categorias, placeholder="Todas")
    if escolhidas:
        df = df[df["categoria"].isin(escolhidas)]

    # 2. Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita total", formatar_reais(receita_total(df)))
    col2.metric("Pedidos", total_pedidos(df))
    col3.metric("Ticket médio", formatar_reais(ticket_medio(df)))

    # 3. Gráfico
    st.subheader("Receita por mês")
    fig = px.bar(
        receita_por_mes(df),
        x="mes",
        y="receita",
        labels={"mes": "Mês", "receita": "Receita (R$)"},
    )
    fig.update_xaxes(type="category")
    fig.update_layout(separators=",.")
    fig.update_yaxes(tickformat=",.0f")
    fig.update_traces(hovertemplate="%{x}<br>R$ %{y:,.2f}<extra></extra>")
    st.plotly_chart(fig)
