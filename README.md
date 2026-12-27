# 📊 Data Pilot

Painel de vendas em Python que também conversa: você pergunta em português, e um agente de IA responde com métricas calculadas pelo código.

**O Python calcula, a IA só explica.** O modelo escolhe qual função chamar, e o número vem dos dados.

![Painel de vendas](prints/painel.png)

![Conversa com os dados](prints/chat.png)

## Funcionalidades

- Painel com receita total, pedidos, ticket médio e receita por mês, com filtro por categoria
- Chat que escolhe a ferramenta para cada pergunta e mostra qual foi usada

## Dados

O arquivo `data/sales.csv` tem 225 pedidos de uma loja em 2025, usados para estudo. Ele veio do [projeto de Jaine do Prado](https://github.com/jainedoprado/analise-inteligentes-de-dados-com-agentes-ia), do mesmo curso, que informa ter gerado parte das linhas. Os números não representam vendas reais.

A limpeza converte datas, padroniza o status, remove duplicados e cria as colunas `receita` e `mes`. Quatro pedidos com data inválida são descartados, e restam 221 em `data/sales_clean.csv`.

## Como rodar

No Windows (PowerShell):

```powershell
git clone https://github.com/SithScript/data-pilot.git
cd data-pilot
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Crie uma chave em [openrouter.ai](https://openrouter.ai) e coloque no arquivo `.env`. Depois:

```powershell
python src/preprocessamento.py
streamlit run app.py
```

## Ferramentas do agente

| Ferramenta | O que devolve |
|---|---|
| `receita_total` | Receita dos pedidos concluídos |
| `total_pedidos` | Quantidade de pedidos concluídos |
| `ticket_medio` | Valor médio por pedido |
| `clientes_unicos` | Clientes diferentes com pedido concluído |
| `taxa_cancelamento` | Percentual de pedidos cancelados |
| `receita_por_mes` | Receita de cada mês |
| `receita_por_periodo` | Receita e pedidos entre duas datas |

## Melhoria escolhida

A ferramenta `receita_por_periodo` recebe data de início e de fim. Em "Quanto vendemos no primeiro trimestre?", o modelo transforma a pergunta em `2025-01-01` e `2025-03-31`, e o Python calcula o resultado.

## Estrutura

```
data-pilot/
├── app.py                    # Menu e início do app
├── data/
│   ├── sales.csv             # Dados originais
│   └── sales_clean.csv       # Dados limpos
├── prints/                   # Imagens deste README
├── src/
│   ├── preprocessamento.py   # Limpeza
│   ├── metricas.py           # Cálculos
│   ├── painel.py             # Tela do painel
│   ├── ferramentas.py        # Funções que o modelo pode chamar
│   ├── agente.py             # Conversa com o OpenRouter
│   └── chat.py               # Tela do chat
├── .env.example
└── requirements.txt
```

## Limitações

- O modelo gratuito tem limite de uso e pode falhar ou demorar.
- O chat responde sobre a base inteira e não segue o filtro do painel.

## Autor

Leofredo Junior · [GitHub](https://github.com/SithScript) · [LinkedIn](https://www.linkedin.com/in/leofredomrjunior)

Desafio do curso Data Pilot - Análise Inteligente de Dados com Agentes de IA, da DIO.