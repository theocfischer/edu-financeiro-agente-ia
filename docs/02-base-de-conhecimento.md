# 02 — Base de Conhecimento

## Objetivo

A base de conhecimento reúne os dados e conteúdos usados pelo Edu Financeiro para responder ao usuário.

## Arquivos

### `base_conhecimento.json`

Contém os principais temas financeiros do agente:

- orçamento;
- regra 50/30/20;
- reserva de emergência;
- juros;
- débito e crédito;
- segurança financeira;
- perfil conservador;
- produtos financeiros básicos.

Cada item possui:

- `id`;
- `titulo`;
- `perguntas_relacionadas`;
- `conteudo`;
- `resposta_curta`.

O agente usa esse arquivo para buscar respostas por similaridade textual.

### `transacoes.csv`

Contém entradas e saídas simuladas. É usado para calcular:

- total de entradas;
- total de saídas;
- saldo;
- gastos por categoria;
- principal categoria de gasto.

### `perfil_cliente.json`

Representa o perfil fictício do cliente:

- renda mensal;
- objetivo principal;
- perfil financeiro;
- tolerância a risco;
- preferências de atendimento;
- limites do agente.

### `produtos_financeiros.json`

Lista produtos financeiros usados apenas para explicação educativa:

- Conta Digital;
- CDB com liquidez diária;
- Tesouro Selic;
- Cartão de Crédito;
- Empréstimo Pessoal.

O agente não recomenda contratação. Ele apenas explica função, risco, liquidez e cuidados.

### `historico_atendimento.csv`

Simula atendimentos anteriores, permitindo demonstrar contexto de relacionamento.

### `casos_teste.json`

Guarda perguntas usadas na avaliação manual do agente.

## Busca na base

A busca não depende de frase exata. O app normaliza o texto, remove palavras pouco relevantes e calcula similaridade entre a pergunta e os conteúdos da base.

Isso permite que perguntas diferentes cheguem ao mesmo tema, por exemplo:

```text
Como guardar dinheiro?
```

```text
Como começar uma reserva?
```

```text
Quanto devo poupar por mês?
```

Todas podem se aproximar do tema de reserva de emergência ou orçamento.

## Limitações da base

A base é pequena e foi criada para demonstração. Ela não representa uma instituição financeira real, não usa dados bancários reais e não cobre todos os produtos existentes no mercado.

## Evolução futura

- Ampliar conteúdos.
- Usar embeddings.
- Conectar a uma base vetorial.
- Permitir atualização da base por arquivos externos.
- Integrar com modelo generativo.
