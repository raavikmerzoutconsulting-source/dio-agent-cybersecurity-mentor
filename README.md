# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução prática do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor completo de Cibersegurança Defensiva**, cobrindo **Análise de Vulnerabilidades**, **Revisão de Código Seguro (AppSec)** e **Investigação e Resposta a Incidentes (Blue Team)** no **Hermes Agent**.

---

## 🎯 Sobre a Especialização e Motivação

No projeto original, o **DIO Agent** acompanha estudantes em planos de estudo, explicação de conceitos e desafios de código. Neste projeto, especializei o agente **apenas com arquivos Markdown, base de conhecimento e skills modulares** (sem treinar modelos), criando um conjunto completo com **três pilares complementares de segurança defensiva**:

| Skill | Foco Principal | Quando o Agente Aciona |
| :--- | :--- | :--- |
| [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md) | Falhas de sistemas, CVEs e riscos gerais | Quando o estudante pergunta sobre vulnerabilidades, riscos ou servidores expostos. |
| [`secure-code-review`](skills/secure-code-review/SKILL.md) | Revisão de código-fonte (AppSec) | Quando o estudante envia arquivos/trechos (como `app.py`) para identificar falhas e refatorar com segurança. |
| [`incident-response-lab`](skills/incident-response-lab/SKILL.md) | Investigação de logs, alertas e resposta (Blue Team) | Quando o estudante quer simular resposta a incidentes, analisar logs ou investigar atividades suspeitas. |

---

## 📁 Arquivos Criados e Alterados

| Arquivo | Tipo | Descrição da Contribuição |
| :--- | :---: | :--- |
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Skill com processo em 6 etapas, formato padronizado de análise e classificação de Impacto, Probabilidade e Severidade. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Documentação da skill de análise de vulnerabilidades. |
| [`skills/secure-code-review/SKILL.md`](skills/secure-code-review/SKILL.md) | **Criado** | Skill de AppSec para mapear inputs, explicar padrões inseguros e orientar refatoração segura. |
| [`skills/secure-code-review/README.md`](skills/secure-code-review/README.md) | **Criado** | Documentação da skill de revisão de código seguro. |
| [`skills/incident-response-lab/SKILL.md`](skills/incident-response-lab/SKILL.md) | **Criado** | Skill de Blue Team/SOC para análise de logs, linha do tempo, contenção, erradicação e recuperação. |
| [`skills/incident-response-lab/README.md`](skills/incident-response-lab/README.md) | **Criado** | Documentação da skill de investigação e resposta a incidentes. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Base de conhecimento com Vulnerabilidade, Ameaça, Risco (Probabilidade × Impacto), Tríade CIA e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Adicionada a seção `# Especialização em Segurança`, orientando postura de mentor, perguntas antes de responder e foco defensivo. |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Registrada a base `agent/knowledge/security-basics.md`, as três skills na tabela de `## Skills` e a seção `## Security Skills`. |
| [`agent/app.py`](agent/app.py) | **Criado & Corrigido** | Aplicação Python/SQLite usada no laboratório de AppSec: inicialmente vulnerável a SQL Injection (`CWE-89`) e corrigida com consulta parametrizada (`?`). |
| [`images/`](images/) | **Criado** | Evidências visuais das execuções no terminal do **Hermes Agent** e no **VS Code** (com dados pessoais locais desfocados). |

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

# 4. (Opcional) Listar as skills carregadas no terminal do Hermes
/skills
```

*(Compatível também com outros harnesses que leem `AGENTS.md`, como Google Antigravity, Claude Code, Codex e OpenCode.)*

---

## ✨ Melhoria Escolhida e Testes Realizados

Como evolução além do roteiro base, implementei **três melhorias integradas**:

1. **Conjunto Completo de Cibersegurança Defensiva (3 Skills):** além de `vulnerability-analysis`, o agente agora conta com `secure-code-review` (AppSec) e `incident-response-lab` (SOC/Blue Team), cobrindo prevenção no código, avaliação de exposição e investigação de incidentes.
2. **Formato Padronizado de Saída:** análises de vulnerabilidades seguem estrutura fixa (`Resumo`, `Conceito`, `Impacto`, `Investigação`, `Correção`, `Aprendizado`) com **Severidade** (`Baixa`, `Média`, `Alta`, `Crítica`), facilitando comparação entre cenários.
3. **Validação Prática em Dois Cenários:**
   - **Cenário 1 — Código Vulnerável ([`agent/app.py`](agent/app.py)):** identificação de **SQL Injection (`CWE-89` / MITRE ATT&CK `T1190`)**, reescrita com consulta parametrizada (`?`) e bloco `try/finally`, validação via `py_compile` + testes e re-varredura confirmando a mitigação (com alerta adicional sobre migração de senhas em texto puro para `Argon2id` ou `bcrypt`).
   - **Cenário 2 — Infraestrutura (Servidor Ubuntu de Laboratório):** diante do pedido *"Tenho um servidor Ubuntu exposto na Internet, não sei por onde começar"*, o agente primeiro esclareceu o contexto (laboratório de testes), organizou o que já se sabia vs. o que faltava descobrir e orientou **3 verificações defensivas somente leitura** (`ss -lntup` + `ufw status verbose`, `cat /etc/os-release` + `apt list --upgradable`, `sudo sshd -T`).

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
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                       # Skill 1: Análise de Vulnerabilidades
│   │   └── README.md
│   ├── secure-code-review/
│   │   ├── SKILL.md                       # Skill 2: Revisão de Código Seguro (AppSec)
│   │   └── README.md
│   └── incident-response-lab/
│       ├── SKILL.md                       # Skill 3: Investigação e Resposta a Incidentes
│       └── README.md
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
