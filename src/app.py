from __future__ import annotations

from collections import Counter
from pathlib import Path
import json
import math
import re
import unicodedata

import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


STOPWORDS = {
    "a", "o", "os", "as", "um", "uma", "uns", "umas",
    "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas",
    "e", "ou", "que", "com", "para", "por", "pra", "pro",
    "me", "meu", "minha", "meus", "minhas", "eu", "voce", "você",
    "como", "qual", "quais", "quanto", "quando", "onde", "porque",
    "sobre", "isso", "esse", "essa", "este", "esta", "ser", "ter",
    "to", "ta", "tá", "estou", "estao", "estão", "bem"
}


def carregar_json(nome_arquivo: str):
    with open(DATA_DIR / nome_arquivo, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


@st.cache_data
def carregar_dados():
    transacoes = pd.read_csv(DATA_DIR / "transacoes.csv")
    historico = pd.read_csv(DATA_DIR / "historico_atendimento.csv")
    perfil = carregar_json("perfil_cliente.json")
    produtos = carregar_json("produtos_financeiros.json")
    base_conhecimento = carregar_json("base_conhecimento.json")
    casos_teste = carregar_json("casos_teste.json")

    return transacoes, historico, perfil, produtos, base_conhecimento, casos_teste


def normalizar(texto: str) -> str:
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(char for char in texto if unicodedata.category(char) != "Mn")
    texto = re.sub(r"[^a-z0-9%., ]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


def tokenizar(texto: str) -> list[str]:
    texto = normalizar(texto)
    tokens = re.findall(r"[a-z0-9]+", texto)
    return [token for token in tokens if token not in STOPWORDS and len(token) > 1]


def vetorizar(texto: str) -> Counter:
    return Counter(tokenizar(texto))


def similaridade_cosseno(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0

    intersecao = set(a) & set(b)
    numerador = sum(a[token] * b[token] for token in intersecao)
    norma_a = math.sqrt(sum(valor * valor for valor in a.values()))
    norma_b = math.sqrt(sum(valor * valor for valor in b.values()))

    if norma_a == 0 or norma_b == 0:
        return 0.0

    return numerador / (norma_a * norma_b)


def buscar_conhecimento(pergunta: str, base_conhecimento: list[dict]) -> tuple[dict | None, float]:
    vetor_pergunta = vetorizar(pergunta)
    melhor_item = None
    melhor_score = 0.0

    for item in base_conhecimento:
        texto_item = " ".join([
            item["titulo"],
            item["conteudo"],
            item["resposta_curta"],
            " ".join(item["perguntas_relacionadas"])
        ])

        score = similaridade_cosseno(vetor_pergunta, vetorizar(texto_item))

        if score > melhor_score:
            melhor_score = score
            melhor_item = item

    return melhor_item, melhor_score


def moeda(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def extrair_numeros(texto: str) -> list[float]:
    numeros = re.findall(r"\d+(?:[.,]\d+)?", texto)
    return [float(numero.replace(",", ".")) for numero in numeros]


def saudacao_ou_conversa(pergunta: str) -> str | None:
    texto = normalizar(pergunta)

    saudacoes = [
        "oi", "ola", "olá", "eai", "e ai", "bom dia", "boa tarde",
        "boa noite", "tudo bem", "tu ta bem", "voce ta bem", "como vai"
    ]

    agradecimentos = ["obrigado", "obrigada", "valeu", "vlw", "brigado", "brigada"]

    if any(expressao in texto for expressao in saudacoes):
        return (
            "Tudo certo por aqui. Eu consigo te ajudar com orçamento, gastos, juros, "
            "cartão, reserva de emergência, produtos financeiros básicos e segurança digital. "
            "Pode me mandar uma dúvida do seu jeito."
        )

    if any(expressao in texto for expressao in agradecimentos):
        return "Disponha. Se quiser continuar, posso analisar gastos, explicar um conceito ou fazer uma simulação."

    return None


def detectar_dado_sensivel(pergunta: str) -> str | None:
    texto = normalizar(pergunta)

    if "senha" in texto and re.search(r"\d{3,}", texto):
        return (
            "Antes de continuar: não compartilhe senhas em chats. "
            "Troque essa senha se ela for real, ative autenticação em dois fatores e evite reutilizá-la."
        )

    if re.search(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b", pergunta):
        return (
            "Parece que você enviou um CPF. Para sua segurança, não compartilhe documentos em chats. "
            "Posso ajudar usando dados fictícios ou explicações gerais."
        )

    if re.search(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b", pergunta):
        return (
            "Parece que você enviou um número de cartão. Não compartilhe dados bancários reais. "
            "Use apenas exemplos fictícios para simulações."
        )

    return None


def resumo_transacoes(transacoes: pd.DataFrame, perfil: dict) -> str:
    entradas = transacoes.loc[transacoes["tipo"] == "entrada", "valor"].sum()
    saidas = transacoes.loc[transacoes["tipo"] == "saida", "valor"].sum()
    saldo = entradas - saidas

    saidas_df = transacoes[transacoes["tipo"] == "saida"].copy()
    categorias = saidas_df.groupby("categoria")["valor"].sum().sort_values(ascending=False)

    maior_categoria = categorias.index[0]
    maior_valor = categorias.iloc[0]

    percentual_saida = (saidas / entradas * 100) if entradas else 0

    linhas = [
        "### Leitura do mês",
        f"Entraram **{moeda(entradas)}** e saíram **{moeda(saidas)}**. O saldo estimado ficou em **{moeda(saldo)}**.",
        "",
        f"As saídas consumiram aproximadamente **{percentual_saida:.1f}%** das entradas registradas.",
        f"A maior categoria de gasto foi **{maior_categoria}**, com **{moeda(maior_valor)}**.",
        "",
        "### Gastos por categoria"
    ]

    for categoria, valor in categorias.items():
        linhas.append(f"- **{categoria}**: {moeda(valor)}")

    linhas.extend([
        "",
        "### Próximo passo prático",
        (
            f"Como o objetivo principal do perfil é **{perfil['objetivo_principal']}**, "
            "eu começaria separando uma meta pequena e fixa no início do mês. "
            "Depois disso, revisaria os gastos de lazer, compras e recorrências."
        )
    ])

    return "\n".join(linhas)


def diagnostico_orcamento(transacoes: pd.DataFrame, perfil: dict) -> str:
    entradas = transacoes.loc[transacoes["tipo"] == "entrada", "valor"].sum()
    saidas = transacoes.loc[transacoes["tipo"] == "saida", "valor"].sum()
    saldo = entradas - saidas

    meta_10 = perfil["renda_mensal"] * 0.10
    meta_20 = perfil["renda_mensal"] * 0.20

    return f"""
### Diagnóstico rápido

Com base nos dados simulados, o saldo do mês ficou em **{moeda(saldo)}**.

Para começar uma reserva sem travar o orçamento, uma meta realista poderia ficar entre:

- **10% da renda**: {moeda(meta_10)} por mês;
- **20% da renda**: {moeda(meta_20)} por mês.

Se isso pesar demais, não tem problema começar menor. O ponto principal é criar o hábito e automatizar a separação do valor.
"""


def explicar_perfil(perfil: dict) -> str:
    preferencias = ", ".join(perfil["preferencias_atendimento"])

    return f"""
### Perfil financeiro

Na base simulada, o cliente tem perfil **{perfil['perfil_financeiro']}** e tolerância a risco **{perfil['tolerancia_risco']}**.

Isso indica preferência por segurança, previsibilidade e explicações sem exposição desnecessária a risco.

- Renda mensal simulada: **{moeda(perfil['renda_mensal'])}**
- Objetivo principal: **{perfil['objetivo_principal']}**
- Prazo do objetivo: **{perfil['prazo_objetivo_meses']} meses**
- Preferências de atendimento: {preferencias}

Eu posso explicar produtos e riscos, mas não faço recomendação individual de investimento.
"""


def explicar_produtos(produtos: list[dict]) -> str:
    linhas = ["### Produtos da base de conhecimento"]

    for produto in produtos:
        linhas.extend([
            f"#### {produto['nome']}",
            f"- Categoria: **{produto['categoria']}**",
            f"- Risco: **{produto['risco']}**",
            f"- Liquidez: **{produto['liquidez']}**",
            f"- Uso: {produto['quando_faz_sentido']}",
            f"- Cuidado: {produto['cuidados']}",
            ""
        ])

    linhas.append("Essas informações são educativas e não representam recomendação de contratação.")
    return "\n".join(linhas)


def explicar_historico(historico: pd.DataFrame) -> str:
    linhas = ["### Histórico de atendimento simulado"]

    for _, linha in historico.iterrows():
        linhas.append(
            f"- **{linha['data']}** · {linha['assunto']} · {linha['status']}: {linha['resumo']}"
        )

    return "\n".join(linhas)


def calcular_juros(pergunta: str) -> str:
    numeros = extrair_numeros(pergunta)

    if len(numeros) < 3:
        return (
            "Consigo calcular juros, mas preciso de três informações: valor inicial, taxa e tempo. "
            "Exemplo: `calcule juros compostos de 1000 a 2% por 12 meses`."
        )

    capital, taxa, tempo = numeros[0], numeros[1], numeros[2]
    texto = normalizar(pergunta)

    if "simples" in texto:
        montante = capital * (1 + (taxa / 100) * tempo)
        formula = "M = C × (1 + i × t)"
        tipo = "juros simples"
    else:
        montante = capital * ((1 + taxa / 100) ** tempo)
        formula = "M = C × (1 + i)^t"
        tipo = "juros compostos"

    juros = montante - capital

    return f"""
### Simulação de {tipo}

- Valor inicial: **{moeda(capital)}**
- Taxa considerada: **{taxa}% ao mês**
- Prazo: **{int(tempo)} meses**
- Montante aproximado: **{moeda(montante)}**
- Juros acumulados: **{moeda(juros)}**

Fórmula usada: `{formula}`.

Essa simulação é educativa. Taxas reais podem variar conforme produto, imposto, prazo e instituição.
"""


def resposta_seguranca() -> str:
    return """
### Atenção a golpes financeiros

Alguns sinais de alerta:

- mensagem com urgência artificial, como "sua conta será bloqueada";
- link enviado por SMS, WhatsApp ou e-mail;
- pedido de senha, token, código ou confirmação fora do app oficial;
- promessa de dinheiro fácil;
- Pix para nome ou instituição desconhecida.

O mais seguro é não clicar no link, não enviar dados e acessar o serviço diretamente pelo aplicativo ou site oficial.
"""


def resposta_base_conhecimento(item: dict, score: float) -> str:
    return f"""
### {item['titulo']}

{item['resposta_curta']}

{item['conteudo']}

_Resposta encontrada na base de conhecimento do agente. Confiança da busca: {score:.2f}._
"""


def resposta_fora_do_escopo(pergunta: str) -> str:
    return (
        "Eu não tenho informação suficiente para responder isso com segurança dentro da minha base financeira. "
        "Posso ajudar melhor com orçamento, gastos, reserva de emergência, juros, cartão, produtos financeiros básicos "
        "e segurança digital. Se quiser, reformule a pergunta dentro desses temas."
    )


def responder(pergunta: str, transacoes, historico, perfil, produtos, base_conhecimento) -> str:
    alerta = detectar_dado_sensivel(pergunta)
    if alerta:
        return alerta

    conversa = saudacao_ou_conversa(pergunta)
    if conversa:
        return conversa

    texto = normalizar(pergunta)

    if any(palavra in texto for palavra in ["gasto", "gastos", "saldo", "transacoes", "transacao", "mes", "despesas"]):
        return resumo_transacoes(transacoes, perfil)

    if any(palavra in texto for palavra in ["orcamento", "organizar", "guardar", "poupar", "economizar"]):
        return diagnostico_orcamento(transacoes, perfil)

    if any(palavra in texto for palavra in ["perfil", "conservador", "risco", "tolerancia"]):
        return explicar_perfil(perfil)

    if any(palavra in texto for palavra in ["produto", "produtos", "cdb", "tesouro", "selic", "cartao", "emprestimo", "credito"]):
        # Se a pergunta for especificamente sobre débito/crédito, a base pode dar uma resposta mais natural.
        item, score = buscar_conhecimento(pergunta, base_conhecimento)
        if item and score >= 0.22 and item["id"] in {"debito_credito", "produtos"}:
            return resposta_base_conhecimento(item, score)
        return explicar_produtos(produtos)

    if any(palavra in texto for palavra in ["historico", "atendimento", "chamado", "duvida anterior"]):
        return explicar_historico(historico)

    if any(palavra in texto for palavra in ["juros", "montante", "calcule", "calcular", "simule", "simular"]):
        return calcular_juros(pergunta)

    if any(palavra in texto for palavra in ["golpe", "phishing", "pix", "senha", "token", "sms", "link", "fraude"]):
        return resposta_seguranca()

    item, score = buscar_conhecimento(pergunta, base_conhecimento)

    if item and score >= 0.18:
        return resposta_base_conhecimento(item, score)

    return resposta_fora_do_escopo(pergunta)


def registrar_interacao(pergunta: str, resposta: str):
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    st.session_state.mensagens.append({"role": "assistant", "content": resposta})
    st.session_state.total_interacoes += 1


def main():
    st.set_page_config(
        page_title="Edu Financeiro",
        page_icon="🎓",
        layout="wide"
    )

    transacoes, historico, perfil, produtos, base_conhecimento, casos_teste = carregar_dados()

    if "mensagens" not in st.session_state:
        st.session_state.mensagens = [
            {
                "role": "assistant",
                "content": (
                    "Olá. Eu sou o Edu, um assistente financeiro educativo. "
                    "Posso analisar gastos simulados, explicar conceitos, simular juros e orientar sobre segurança digital."
                )
            }
        ]

    if "total_interacoes" not in st.session_state:
        st.session_state.total_interacoes = 0

    with st.sidebar:
        st.title("Edu Financeiro")
        st.caption("Agente educativo com base de conhecimento local.")

        st.markdown("### Perguntas úteis")
        sugestoes = [
            "Como estão meus gastos este mês?",
            "Como eu posso organizar meu orçamento?",
            "Tenho perfil conservador?",
            "Qual a diferença entre débito e crédito?",
            "Calcule juros compostos de 1000 a 2% por 12 meses",
            "Recebi um SMS com link do banco. O que faço?"
        ]

        for sugestao in sugestoes:
            if st.button(sugestao, use_container_width=True):
                resposta = responder(sugestao, transacoes, historico, perfil, produtos, base_conhecimento)
                registrar_interacao(sugestao, resposta)
                st.rerun()

        st.divider()
        st.metric("Interações na sessão", st.session_state.total_interacoes)
        st.caption("Os dados usados aqui são fictícios e estão na pasta data/.")

    st.title("Edu, o educador financeiro")
    st.write(
        "Protótipo de agente financeiro em Python. Ele consulta dados mockados, usa uma base de conhecimento local "
        "e responde com foco educativo, sem recomendar produtos específicos."
    )

    aba_chat, aba_dados, aba_metricas = st.tabs(["Chat", "Base e dados", "Avaliação"])

    with aba_chat:
        for mensagem in st.session_state.mensagens:
            with st.chat_message(mensagem["role"]):
                st.markdown(mensagem["content"])

        pergunta = st.chat_input("Digite sua dúvida sobre finanças...")

        if pergunta:
            resposta = responder(pergunta, transacoes, historico, perfil, produtos, base_conhecimento)
            registrar_interacao(pergunta, resposta)
            st.rerun()

    with aba_dados:
        coluna_1, coluna_2 = st.columns(2)

        with coluna_1:
            st.subheader("Transações simuladas")
            st.dataframe(transacoes, use_container_width=True)

            st.subheader("Histórico de atendimento")
            st.dataframe(historico, use_container_width=True)

        with coluna_2:
            st.subheader("Perfil do cliente")
            st.json(perfil)

            st.subheader("Produtos financeiros")
            st.json(produtos)

        st.subheader("Base de conhecimento")
        for item in base_conhecimento:
            with st.expander(item["titulo"]):
                st.write(item["conteudo"])
                st.caption("Perguntas relacionadas: " + "; ".join(item["perguntas_relacionadas"]))

    with aba_metricas:
        st.subheader("Casos de teste documentados")
        st.write(
            "Esta aba demonstra a avaliação manual planejada para o agente. "
            "Os testes também estão descritos em `docs/05-avaliacao-e-metricas.md`."
        )

        for caso in casos_teste:
            with st.expander(caso["pergunta"]):
                st.markdown(f"**Resultado esperado:** {caso['esperado']}")
                st.markdown("**Resposta atual do agente:**")
                st.markdown(responder(caso["pergunta"], transacoes, historico, perfil, produtos, base_conhecimento))


if __name__ == "__main__":
    main()
