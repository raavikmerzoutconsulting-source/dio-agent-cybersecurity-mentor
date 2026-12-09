# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução prática do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor de Cibersegurança e AppSec**, analisando vulnerabilidades de forma estruturada, avaliando impacto, probabilidade e severidade e conduzindo correções defensivas sem entregar soluções prontas de ataque.

---

## 🎯 Sobre a Especialização e Motivação

No projeto original, o **DIO Agent** acompanha estudantes em planos de estudo, explicação de conceitos e desafios de código. Neste desafio prático, especializei o agente **apenas com arquivos de Markdown e instruções estruturadas** (sem treinar modelos), transformando-o em um mentor capaz de:

1. **Coletar contexto antes de agir:** entender se o ambiente é de estudo ou produção, qual tecnologia está envolvida e qual comportamento foi observado;
2. **Avaliar risco de forma profissional:** identificar a falha, explicar o princípio da tríade **CIA** (*Confidencialidade, Integridade e Disponibilidade*) afetado e classificar **Impacto, Probabilidade e Severidade**;
3. **Orientar investigação e correção defensiva:** explicar o porquê de cada verificação antes de sugerir comandos ou refatorações seguras (como consultas SQL parametrizadas).

---

## 📁 Arquivos Criados e Alterados

| Arquivo | Tipo | Descrição da Contribuição |
| :--- | :---: | :--- |
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Skill completa com frontmatter (`name`, `description`), processo em 6 etapas, formato padronizado de análise de risco e regras estritamente defensivas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Documentação humana explicando objetivo e fluxo da skill de análise de vulnerabilidades. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Base de conhecimento com definições de Vulnerabilidade, Ameaça, Risco (Probabilidade × Impacto), Tríade CIA e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Adicionada a seção `# Especialização em Segurança`, orientando postura de mentor, perguntas de contexto e foco defensivo. |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Registrada a base `agent/knowledge/security-basics.md`, a skill `vulnerability-analysis` na tabela principal de `## Skills` e a seção `## Security Skills`. |
| [`agent/app.py`](agent/app.py) | **Criado & Corrigido** | Aplicação Python/SQLite usada no laboratório de AppSec: inicialmente vulnerável a SQL Injection (`CWE-89`) e posteriormente corrigida com consulta parametrizada (`?`). |
| [`images/`](images/) | **Criado** | Evidências visuais das execuções no terminal do **Hermes Agent** e no **VS Code**. |

---

## 🚀 Como Rodar no Harness (**Hermes Agent**)

> ⚠️ **Atenção:** execute o comando `hermes` **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`), para que o harness carregue automaticamente a persona, o conhecimento de segurança e todas as skills.

```powershell
# 1. Clonar este repositório
git clone https://github.com/raavikmerzoutconsulting-source/dio-agent-cybersecurity-mentor.git

# 2. Entrar na pasta que contém o AGENTS.md
cd dio-agent-cybersecurity-mentor

# 3. Iniciar o Hermes Agent
hermes
```

*(Compatível também com outros harnesses que leem `AGENTS.md`, como Google Antigravity, Claude Code, Codex e OpenCode.)*

---

## ✨ Melhoria Escolhida e Testes Realizados

Como evolução além do roteiro base, implementei **duas melhorias integradas**:

1. **Formato Padronizado de Análise (`skills/vulnerability-analysis/SKILL.md`):**  
   Toda análise segue uma estrutura fixa (`Resumo`, `Conceito`, `Impacto`, `Investigação`, `Correção` e `Aprendizado`) com classificação explícita de **Severidade** (`Baixa`, `Média`, `Alta`, `Crítica`), **Impacto** e **Probabilidade**, permitindo comparar diferentes casos com clareza.
2. **Validação em Dois Cenários Distintos (AppSec + Infraestrutura):**
   - **Cenário 1 — Código Vulnerável ([`agent/app.py`](agent/app.py)):**  
     - *Prompt enviado ao Hermes:* atuação como especialista em AppSec para auditar `app.py`, explicar a exploração, citar a técnica **MITRE ATT&CK** e corrigir com segurança.
     - *Diagnóstico do agente:* identificou **SQL Injection (`CWE-89`)** por interpolação direta via f-string, mapeou para **MITRE ATT&CK `T1190` (*Exploit Public-Facing Application*)** e aplicou consulta parametrizada (`WHERE username = ? AND password = ? LIMIT 1`) com bloco `try/finally` para fechar a conexão.
     - *Revalidação:* após atualização do arquivo, nova varredura confirmou a mitigação da injeção SQL (e apontou o risco residual de senhas em texto puro, recomendando migração futura para `Argon2id` ou `bcrypt`).
   - **Cenário 2 — Infraestrutura (Servidor Ubuntu de Laboratório):**  
     - Ao relatar *"Tenho um servidor Ubuntu exposto na Internet, não sei por onde começar"* e esclarecer que era um servidor de laboratório para site de testes, o agente separou **"O que já sabemos"**, **"O que ainda precisamos descobrir"** e propôs **3 verificações defensivas somente leitura** (`ss -lntup` + `ufw status verbose`, `cat /etc/os-release` + `apt list --upgradable`, `sudo sshd -T`) explicando o raciocínio antes de alterar qualquer configuração.

---

## 📸 Evidências do Projeto (`images/`)

### 1. Inicialização do Hermes Agent na pasta do projeto
![Hermes Agent iniciado na pasta do projeto](images/01-hermes-startup.jpg)

### 2. Análise inicial de AppSec e revisão de `agent/app.py`
![Análise de AppSec no Hermes](images/02-app-py-analise-hermes.jpg)

### 3. Estrutura no VS Code e condução defensiva no cenário Ubuntu
![VS Code com estrutura de arquivos e resposta do mentor Hermes](images/03-vscode-estrutura-e-mentor.jpg)

---

## 🗂️ Estrutura do Repositório

```text
dio-agent-cybersecurity-mentor/
├── README.md                              # Documentação completa do projeto e evidências
├── AGENTS.md                              # Definição central do agente e tabela de skills
├── CLAUDE.md                              # Atalho para Claude Code
├── .gitignore                             # Exclusões locais e artefatos temporários
├── agent/
│   ├── persona.md                         # Personalidade do mentor + Especialização em Segurança
│   ├── app.py                             # Código Python corrigido (consulta SQL parametrizada)
│   └── knowledge/
│       ├── dio-platform.md                # Contexto da plataforma DIO
│       ├── learning-experiences.md        # Formatos educacionais da DIO
│       └── security-basics.md             # Fundamentos de segurança (CIA, Risco, Boas Práticas)
├── skills/
│   ├── README.md                          # Guia de criação e uso de skills
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── ai-builder-path/SKILL.md
│   └── vulnerability-analysis/
│       ├── SKILL.md                       # Roteiro completo da skill de segurança
│       └── README.md                      # Documentação da skill
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
└── images/
    ├── 01-hermes-startup.jpg
    ├── 02-app-py-analise-hermes.jpg
    └── 03-vscode-estrutura-e-mentor.jpg
```

---

## 🔗 Referências

- Repositório base oficial: [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent)
- Harness utilizado nos testes: [`NousResearch/hermes-agent`](https://github.com/NousResearch/hermes-agent)
- Framework de técnicas de ataque e defesa: [MITRE ATT&CK — T1190](https://attack.mitre.org/techniques/T1190/)
- Classificação de fraquezas de software: [CWE-89 (SQL Injection)](https://cwe.mitre.org/data/definitions/89.html)
