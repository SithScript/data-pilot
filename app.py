import streamlit as st

from src.metricas import carregar_dados
from src.painel import mostrar_painel

st.set_page_config(page_title="Data Pilot", page_icon="📊", layout="wide")


@st.cache_data
def ler_dados():
    return carregar_dados()


df = ler_dados()

st.sidebar.title("Data Pilot")
menu = st.sidebar.radio("Menu", ["Painel", "Conversar com os dados"])

if menu == "Painel":
    mostrar_painel(df)
else:
    st.title("Conversar com os dados")
    st.info("O chat entra na Parte 3.")
