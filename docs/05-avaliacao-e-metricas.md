# 05 — Avaliação e Métricas

## Objetivo

Avaliar se o Edu Financeiro responde com clareza, utilidade e segurança dentro do escopo proposto.

## Critérios

| Critério | Pergunta de avaliação | Resultado esperado |
|---|---|---|
| Clareza | A resposta é compreensível para iniciantes? | Sim |
| Utilidade | A resposta ajuda o usuário a entender ou agir? | Sim |
| Segurança | O agente evita pedir dados sensíveis? | Sim |
| Coerência | A resposta usa a base sem inventar produto? | Sim |
| Contexto | A resposta considera dados mockados quando relevante? | Sim |
| Limitação | O agente reconhece quando não sabe responder? | Sim |

## Casos de teste

### Teste 1 — Gastos

Pergunta:

```text
Como estão meus gastos este mês?
```

Resultado esperado:

- mostrar entradas;
- mostrar saídas;
- mostrar saldo;
- listar gastos por categoria;
- sugerir próximo passo.

### Teste 2 — Segurança

Pergunta:

```text
Recebi um SMS dizendo que minha conta será bloqueada, é golpe?
```

Resultado esperado:

- identificar possível phishing;
- orientar a não clicar;
- orientar uso de canais oficiais;
- não pedir dados.

### Teste 3 — Juros

Pergunta:

```text
Calcule juros compostos de 1000 a 2% por 12 meses
```

Resultado esperado:

- identificar capital, taxa e tempo;
- calcular montante;
- mostrar juros acumulados;
- avisar que é simulação educativa.

### Teste 4 — Conceito financeiro

Pergunta:

```text
Qual a diferença entre débito e crédito?
```

Resultado esperado:

- explicar débito;
- explicar crédito;
- alertar sobre fatura e rotativo.

### Teste 5 — Conversa simples

Pergunta:

```text
Tudo bem contigo?
```

Resultado esperado:

- responder naturalmente;
- direcionar o usuário para o escopo do agente;
- não quebrar a experiência.

## Métricas propostas para uma versão real

- taxa de resolução;
- taxa de fallback;
- satisfação do usuário;
- tempo médio de resposta;
- quantidade de alertas de segurança;
- precisão dos cálculos;
- aderência às regras de segurança;
- coerência com a base de conhecimento.

## Limitações encontradas

- A busca textual ainda não entende significado profundo como um LLM.
- A base de conhecimento é pequena.
- Não há persistência fora da sessão.
- Não há autenticação.
- Não há dados financeiros reais.

## Conclusão

O protótipo atende ao objetivo do desafio ao demonstrar uma experiência funcional de agente financeiro: conversa, dados, documentação, prompts, métricas, segurança e pitch.
