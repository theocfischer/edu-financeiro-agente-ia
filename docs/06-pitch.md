# 06 — Pitch

## Pitch de 3 minutos

Olá, eu sou Theo Fischer e este é o **Edu Financeiro**, um assistente virtual educativo para finanças pessoais.

O problema que motivou o projeto é que muita gente tem dúvidas sobre dinheiro, mas não sabe por onde começar. Conceitos como orçamento, juros, crédito, reserva de emergência e golpes digitais aparecem no dia a dia, mas normalmente são explicados de um jeito técnico demais.

A solução foi criar um agente financeiro simples, claro e seguro. O Edu conversa com o usuário, interpreta perguntas em linguagem natural dentro do escopo financeiro, consulta uma base de conhecimento local e usa dados simulados para responder com contexto.

Na prática, o usuário pode perguntar coisas como: “Como estão meus gastos?”, “Tenho perfil conservador?”, “Qual a diferença entre débito e crédito?” ou “Recebi um SMS com link do banco, o que faço?”. O agente responde usando os dados da pasta `data`, a base de conhecimento e regras de segurança.

O diferencial do projeto é que ele não é apenas uma tela de perguntas prontas. Ele tem documentação do agente, base de conhecimento, prompts, métricas, dados mockados e aplicação funcional em Python com Streamlit. Além disso, ele trata dados sensíveis com cuidado e evita recomendações financeiras específicas.

A versão atual não depende de API externa paga. Ela simula a lógica de um agente de IA de forma local e transparente. Como evolução futura, o projeto pode ser integrado a um modelo generativo, usar embeddings para busca semântica e persistir conversas em banco de dados.

Com isso, o Edu Financeiro demonstra como IA, dados e UX podem ser usados para tornar a educação financeira mais acessível, sem abrir mão de segurança e responsabilidade.

## Versão curta

O Edu Financeiro é um assistente virtual educativo criado em Python com Streamlit. Ele responde dúvidas sobre orçamento, gastos, juros, produtos financeiros básicos e segurança digital. O projeto usa dados mockados, base de conhecimento, documentação de agente, prompts, métricas e uma aplicação funcional. A proposta é mostrar como um agente financeiro pode oferecer orientação clara e segura para usuários iniciantes.

## Pontos para demonstrar

1. Abrir o app.
2. Perguntar: `Como estão meus gastos este mês?`
3. Mostrar a aba de dados.
4. Perguntar: `Recebi um SMS com link do banco. O que faço?`
5. Mostrar a aba de avaliação.
6. Explicar que o agente não recomenda investimento e não coleta dados sensíveis.
