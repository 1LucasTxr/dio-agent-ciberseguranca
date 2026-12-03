# 🛡️ DIO Agent: Mentor de Cibersegurança

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) com uma especialização em análise defensiva de vulnerabilidades, feita só com arquivos Markdown. Nenhum modelo foi treinado.

## 🎯 A especialização e o porquê

O objetivo é que o agente não responda de imediato: ele deve entender o contexto, avaliar impacto, probabilidade e severidade, e só então orientar a correção. Em segurança, um comando sugerido sem contexto pode derrubar um serviço ou cortar o acesso a um servidor.

## 📁 Arquivos criados e alterados

| Arquivo | Mudança | Função |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro e regras defensivas que o agente segue |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Criado | Vulnerabilidade, ameaça, risco, tríade CID e boas práticas |
| `agent/persona.md` | Alterado | Postura do agente em temas de segurança |
| `AGENTS.md` | Alterado | Registro da skill e de quando usá-la |
| `agent/app.py` | Criado | Login de laboratório, vulnerável a SQL Injection |

## 🚀 Como rodar no Hermes

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Baixe este repositório (`git clone` ou **Code > Download ZIP**).
3. Abra a pasta do projeto no VS Code.
4. No terminal, **dentro da pasta que contém o `AGENTS.md`**, execute:

```bash
hermes
```

## ✨ Melhoria escolhida: formato fixo de análise

Para comparar casos diferentes, cada análise deve seguir o mesmo formato:

| Campo | Conteúdo |
|---|---|
| Contexto | Sistema, ambiente, exposição e autorização |
| Falha | O que foi encontrado e onde |
| Impacto | Baixo, médio ou alto, com justificativa |
| Probabilidade | Baixa, média ou alta, com justificativa |
| Severidade | Baixa, média, alta ou crítica |
| MITRE ATT&CK | Técnica relacionada |
| Correção | Mudança recomendada |
| Validação | Como confirmar que a falha foi mitigada |

## 🧪 Cenários de teste

### 1. SQL Injection no login

O `agent/app.py` monta a consulta juntando o texto digitado, o que permite alterar a lógica do SQL e burlar a autenticação. A técnica relacionada no MITRE ATT&CK é a [T1190, Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/), quando a aplicação está exposta.

Prompt:

```
Atue como especialista em AppSec. Analise o agent/app.py, encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.
```

Correção esperada, com consulta parametrizada:

```python
query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
cursor.execute(query, (usuario, senha))
```

A parametrização trata o SQL Injection. As senhas também devem ser armazenadas como hash (Argon2id ou bcrypt), o que exige mudar a forma de verificação.

### 2. Servidor Ubuntu de laboratório exposto

Prompt:

```
Tenho um servidor Ubuntu de laboratório exposto na internet. Analise os riscos.
```

Comportamento esperado: o agente pergunta o contexto antes de sugerir qualquer comando.

## ⚠️ Uso responsável

Use apenas em código e servidores próprios, de laboratório ou com autorização. A análise do agente não substitui um pentest ou uma auditoria profissional.

## 🙏 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me).
