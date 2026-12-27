import os

from dotenv import load_dotenv
from openai import OpenAI

from src.ferramentas import FERRAMENTAS, executar

load_dotenv()

MAX_RODADAS = 5

INSTRUCOES = """Você é um assistente de análise de vendas de uma loja.
Responda em português do Brasil, em poucas frases.
Para qualquer número, use as ferramentas. Nunca invente nem estime valores.
Se nenhuma ferramenta responder à pergunta, diga que não tem esse dado.
Escreva valores em reais no formato R$ 1.234,56."""


def perguntar(historico: list, df) -> tuple[str, list]:
    cliente = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )
    modelo = os.getenv("OPENROUTER_MODEL", "openrouter/free")

    mensagens = [{"role": "system", "content": INSTRUCOES}] + historico
    usadas = []

    for _ in range(MAX_RODADAS):
        resposta = cliente.chat.completions.create(
            model=modelo, messages=mensagens, tools=FERRAMENTAS
        )
        if not resposta.choices:
            break
        mensagem = resposta.choices[0].message

        # Sem pedido de ferramenta: o modelo já deu a resposta final
        if not mensagem.tool_calls:
            return mensagem.content or "O modelo não respondeu.", usadas

        # Com pedido: o Python calcula e devolve o resultado ao modelo
        mensagens.append(mensagem.model_dump(exclude_none=True))
        for chamada in mensagem.tool_calls:
            nome = chamada.function.name
            resultado = executar(nome, chamada.function.arguments, df)
            usadas.append(nome)
            mensagens.append(
                {
                    "role": "tool",
                    "tool_call_id": chamada.id,
                    "content": resultado,
                }
            )

    return "Não consegui responder agora. Tente de novo.", usadas
