# 04 — Aplicação Funcional

## Ferramenta

A aplicação foi criada em **Python com Streamlit**.

## Arquivo principal

```text
src/app.py
```

## Execução

```bash
python3 -m streamlit run src/app.py
```

## Funcionalidades

A aplicação possui três abas:

### 1. Chat

Interface principal de conversa com o agente.

O usuário pode perguntar livremente dentro do escopo financeiro. O agente responde usando:

- identificação de intenção;
- dados mockados;
- base de conhecimento;
- cálculo financeiro;
- alertas de segurança.

### 2. Base e dados

Mostra os dados usados pelo agente:

- transações;
- histórico de atendimento;
- perfil;
- produtos;
- base de conhecimento.

Isso torna o funcionamento mais transparente.

### 3. Avaliação

Exibe casos de teste e a resposta atual do agente para cada caso.

## Exemplos de uso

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

## Decisões técnicas

A aplicação não usa HTML, CSS ou JavaScript diretamente. O Streamlit gera a interface web a partir do código Python.

A lógica do agente foi mantida local para evitar dependência de API paga. Mesmo assim, a arquitetura foi pensada para permitir integração futura com um modelo generativo.

## Critérios de qualidade

- Interface simples.
- Linguagem clara.
- Dados visíveis.
- Respostas seguras.
- Sem recomendação financeira específica.
- Sem coleta de dados sensíveis.
