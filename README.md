# Edu Financeiro — Assistente Virtual com IA

Projeto desenvolvido para o desafio **“Construa seu Assistente Virtual com Inteligência Artificial”**, da DIO.

O objetivo foi criar uma experiência digital de relacionamento financeiro, usando Python, dados mockados, documentação de agente, base de conhecimento, engenharia de prompt, avaliação e uma aplicação funcional.

## Visão geral

O **Edu Financeiro** é um protótipo de assistente financeiro educativo. Ele conversa com o usuário, interpreta perguntas em linguagem natural dentro do escopo financeiro, consulta uma base de conhecimento local e usa dados simulados para responder sobre gastos, orçamento, perfil financeiro, produtos básicos, juros e segurança digital.

A proposta não é criar um banco real, nem recomendar investimentos. O foco é demonstrar como um agente pode combinar dados, contexto e boas práticas de UX para oferecer respostas claras e seguras.

## O que o agente faz

- Analisa transações simuladas e resume entradas, saídas, saldo e categorias de gasto.
- Explica conceitos como orçamento, reserva de emergência, juros, débito, crédito e perfil conservador.
- Simula juros simples e compostos.
- Consulta uma base de conhecimento local em JSON.
- Responde a perguntas com variações de linguagem, sem depender apenas de frases exatas.
- Identifica possíveis dados sensíveis, como CPF, cartão ou senha.
- Orienta cuidados contra golpes financeiros.
- Mantém histórico da conversa durante a sessão.
- Inclui uma aba de avaliação com casos de teste.

## Como a “IA” foi tratada

A versão atual não depende de uma API externa paga. O agente usa uma abordagem local e transparente:

1. normalização da pergunta;
2. identificação de intenção;
3. busca textual por similaridade na base de conhecimento;
4. consulta a dados mockados;
5. geração de uma resposta contextualizada.

Isso permite demonstrar o comportamento de um agente de IA de forma acessível, sem expor chaves de API e sem depender de serviços externos. Em uma evolução futura, a mesma estrutura pode receber integração com um modelo generativo.

## Tecnologias utilizadas

- Python
- Streamlit
- Pandas
- JSON e CSV
- Busca textual por similaridade
- Engenharia de prompt documentada
- Dados mockados

## Estrutura do repositório

```text
edu-financeiro-agente-ia/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── base_conhecimento.json
│   ├── casos_teste.json
│   ├── historico_atendimento.csv
│   ├── perfil_cliente.json
│   ├── produtos_financeiros.json
│   └── transacoes.csv
├── docs/
│   ├── 01-documentacao-do-agente.md
│   ├── 02-base-de-conhecimento.md
│   ├── 03-prompts-do-agente.md
│   ├── 04-aplicacao-funcional.md
│   ├── 05-avaliacao-e-metricas.md
│   ├── 06-pitch.md
│   └── 07-entrega.md
└── src/
    ├── app.py
    └── avaliacao.py
```

## Como executar

Clone o repositório e instale as dependências:

```bash
pip install -r requirements.txt
```

Depois rode a aplicação:

```bash
python3 -m streamlit run src/app.py
```

Se o comando `python3` não estiver disponível no seu ambiente, use:

```bash
python -m streamlit run src/app.py
```

## Perguntas para testar

```text
Como estão meus gastos este mês?
```

```text
Como eu posso organizar meu orçamento?
```

```text
Tenho perfil conservador?
```

```text
Qual a diferença entre débito e crédito?
```

```text
Calcule juros compostos de 1000 a 2% por 12 meses
```

```text
Recebi um SMS com link do banco. O que faço?
```

```text
Tudo bem contigo?
```

## Dados usados

Todos os dados são fictícios e ficam na pasta `data/`.

- `transacoes.csv`: entradas, saídas, categorias e recorrência.
- `historico_atendimento.csv`: atendimentos simulados.
- `perfil_cliente.json`: perfil financeiro fictício.
- `produtos_financeiros.json`: produtos usados para explicações.
- `base_conhecimento.json`: conteúdos consultados pelo agente.
- `casos_teste.json`: perguntas usadas na avaliação.

## Segurança

O agente foi desenhado para evitar comportamentos inadequados em um contexto financeiro. Por isso, ele:

- não recomenda investimento específico;
- não promete rentabilidade;
- não pede dados bancários reais;
- alerta sobre senhas, CPF e cartão;
- orienta o uso de canais oficiais;
- informa limitações quando a pergunta foge do escopo.

## Avaliação

A avaliação está documentada em `docs/05-avaliacao-e-metricas.md` e também aparece dentro do app, na aba **Avaliação**.

Os critérios considerados foram:

- clareza;
- utilidade;
- segurança;
- coerência com a base de conhecimento;
- capacidade de responder variações de pergunta;
- transparência sobre limitações.

## Pitch

O pitch do projeto está em `docs/06-pitch.md`.

## Limitações

Este projeto é um protótipo educacional. Ele não acessa contas reais, não executa operações financeiras e não substitui orientação profissional. A base de conhecimento é limitada e foi criada para fins de demonstração.

## Próximos passos

- Integrar com uma API de IA generativa.
- Usar embeddings para busca semântica.
- Persistir conversas em banco de dados.
- Criar gráficos de evolução mensal.
- Permitir upload de planilhas pelo usuário.
- Melhorar a avaliação automatizada das respostas.

## Autor

Desenvolvido por **Theo Fischer** para o desafio da DIO.
