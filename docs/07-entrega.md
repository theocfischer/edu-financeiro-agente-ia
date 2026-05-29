# 07 — Entrega

## O que entregar na DIO

Entregar o link do repositório público no GitHub contendo:

- aplicação funcional;
- documentação do agente;
- base de conhecimento;
- prompts;
- métricas;
- pitch;
- dados mockados;
- README.

## Checklist

- [ ] O repositório está público.
- [ ] O README explica o projeto.
- [ ] O app roda com `python3 -m streamlit run src/app.py`.
- [ ] A pasta `data/` está no repositório.
- [ ] A pasta `docs/` está no repositório.
- [ ] O arquivo `requirements.txt` está correto.
- [ ] O pitch está em `docs/06-pitch.md`.
- [ ] A avaliação está em `docs/05-avaliacao-e-metricas.md`.
- [ ] O projeto não contém chaves de API.
- [ ] O projeto não usa dados reais.

## Descrição para colar na entrega

Protótipo de assistente virtual financeiro educativo desenvolvido em Python com Streamlit. A solução usa dados mockados em CSV e JSON, base de conhecimento local, documentação do agente, prompts, avaliação e pitch. O agente responde dúvidas sobre orçamento, gastos, perfil financeiro, produtos financeiros básicos, juros e segurança digital, evitando recomendações específicas e protegendo dados sensíveis.

## Comandos

```bash
pip install -r requirements.txt
python3 -m streamlit run src/app.py
```
