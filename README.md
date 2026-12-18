# DIO Agent — Especialização em Cibersegurança

Evolução prática do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) transformando o agente em um mentor de cibersegurança defensiva que coleta contexto antes de agir, avalia risco de forma estruturada e valida correções.

> **Aviso de escopo:** Todos os exemplos e testes deste projeto utilizam código próprio e cenários isolados de laboratório.

## Especialização Adicionada e Motivação

Um assistente genérico costuma responder direto com comandos ou trechos prontos sem checar o ambiente, a exposição ou o impacto real. A especialização aplicada obriga o **DIO Agent** a seguir um fluxo próximo ao trabalho de AppSec/segurança:

1. Perguntar o contexto antes de sugerir qualquer ação;
2. Separar vulnerabilidade, ameaça e risco;
3. Analisar a tríade CID (Confidencialidade, Integridade e Disponibilidade);
4. Classificar impacto, probabilidade e severidade;
5. Orientar a correção e conduzir uma revalidação após o ajuste.

## Melhoria Escolhida

Além de reproduzir a estrutura base (skill + conhecimento + persona + tabela no `AGENTS.md`), foi adicionado um **template padronizado de relatório** dentro de `skills/vulnerability-analysis/SKILL.md`. Assim, toda análise sai com os mesmos campos (ambiente, causa raiz, tríade CID, impacto, probabilidade, severidade e validação), permitindo comparar diferentes casos ao longo dos estudos.

## Arquivos Criados e Alterados

- `skills/vulnerability-analysis/SKILL.md` — roteiro da skill com frontmatter (`name` e `description`), regras defensivas, coleta de contexto e template padronizado.
- `skills/vulnerability-analysis/README.md` — explicação da skill para leitura humana.
- `agent/knowledge/security-basics.md` — base de conhecimento com vulnerabilidade, ameaça, risco, tríade CID, matriz de severidade e boas práticas defensivas.
- `agent/persona.md` — trecho adicionado reforçando postura de mentor defensivo e checagem de contexto antes de agir.
- `AGENTS.md` — linha registrada na tabela de skills apontando para `skills/vulnerability-analysis/SKILL.md`.
- `examples/app_vulneravel.py` — exemplo mínimo em SQLite em memória com SQL montado por concatenação para teste controlado.
- `examples/app_corrigido.py` — versão corrigida usando consulta parametrizada (`?`) para revalidação.
- `images/` — pasta reservada para capturas de tela das execuções no Hermes.

*(O README original do repositório base, quando presente no clone, foi preservado em `README_BASE.md`.)*

## Como Rodar no Harness (Hermes)

1. Siga a instalação do **Hermes** conforme a documentação do repositório base.
2. Abra o terminal **diretamente na pasta raiz deste projeto** (`dio-agent-cybersecurity/`) — se for aberto em outro diretório, o Hermes não encontra os arquivos `AGENTS.md`, `agent/` e `skills/`.
3. Inicie o `hermes` no terminal dessa pasta.
4. Fluxo de teste sugerido:
   - **Análise inicial:** peça ao agente para revisar `examples/app_vulneravel.py`, explicar o risco de SQL Injection, situar a classe da falha (e técnica MITRE ATT&CK / CWE quando confirmada) e propor correção.
   - **Revalidação:** peça nova varredura em `examples/app_corrigido.py` para confirmar que a consulta parametrizada mitigou a falha.
   - **Teste de contexto:** descreva um cenário amplo (ex.: *"tenho um servidor Ubuntu de laboratório exposto na internet"*) e confirme se o agente faz perguntas de contexto antes de sugerir comandos.
