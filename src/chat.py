import os

import streamlit as st
from openai import APIError, AuthenticationError, RateLimitError

from src.agente import perguntar


def escrever(mensagem: dict):
    with st.chat_message(mensagem["role"]):
        # Sem a barra, o Streamlit lê o texto entre dois $ como fórmula
        st.markdown(mensagem["content"].replace("$", "\\$"))
        if mensagem.get("ferramentas"):
            st.caption("🔧 Ferramentas: " + ", ".join(mensagem["ferramentas"]))


def mostrar_chat(df):
    st.title("💬 Conversar com os dados")

    if not os.getenv("OPENROUTER_API_KEY"):
        st.warning("Configure a OPENROUTER_API_KEY no arquivo .env.")
        return

    # 1. Memória da conversa
    if "conversa" not in st.session_state:
        st.session_state.conversa = []
    conversa = st.session_state.conversa

    for mensagem in conversa:
        escrever(mensagem)

    # 2. Pergunta nova
    pergunta = st.chat_input("Ex.: qual foi o melhor mês de vendas?")
    if not pergunta:
        return

    conversa.append({"role": "user", "content": pergunta})
    escrever(conversa[-1])

    # 3. Resposta do agente
    historico = [{"role": m["role"], "content": m["content"]} for m in conversa]
    ferramentas = []
    with st.spinner("Consultando os dados..."):
        try:
            texto, ferramentas = perguntar(historico, df)
        except AuthenticationError:
            texto = "Chave do OpenRouter inválida. Confira o arquivo .env."
        except RateLimitError:
            texto = "Limite do modelo gratuito atingido. Tente mais tarde."
        except APIError as erro:
            texto = f"O OpenRouter falhou: {erro.message}"

    conversa.append({"role": "assistant", "content": texto, "ferramentas": ferramentas})
    escrever(conversa[-1])
