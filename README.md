Sobre o projeto

Este repositório reúne o DIO Agent configurado com a skill malware-analysis, criada como especialização do projeto. A skill foi desenvolvida como uma skill única com toda documentação necessária (SKILL.MD E README.MD), onde ela é complementar à skill vulnerability-analysis, criada em um exercício do curso.

A escolha por essa especialização veio do principio de que a análise de malware é uma habilidade diretamente aplicável em rotinas de segurança defensiva.

A skill malware-analysis foi adicionada ao arquivo persona.md do agente como uma skill complementar à de análise de vulnerabilidades.

Na pasta images se encontram capturas do processo do projeto assim como os testes realizados, inclusive usando outros projetos realizados neste mesmo curso.


 Pré-requisitos

Para rodar o agente, você vai precisar de:

1. Um harness de agentes de IA

O harness é o ambiente que executa o agente. Neste projeto foi utilizado o **Hermes**, mas você pode usar qualquer um dos abaixo:

| Harness | Documentação |
|---------|--------------|
| **Hermes** *(utilizado neste projeto)* |(https://hermes-agent.nousresearch.com/docs) |
| Google Antigravity | (https://antigravity.google/docs)|
| Claude Code | (https://code.claude.com/docs) |
| Codex | (https://developers.openai.com/codex) |
| OpenCode | (https://opencode.ai/docs) |

Escolha o que for mais confortável para você.

 2. Python

É necessário ter o Python instalado na máquina, além de um editor ou IDE que leia a linguagem.

Neste projeto foi utilizado o Visual Studio Code, mas você pode usar qualquer editor de sua preferência (PyCharm, Vim, Sublime, etc.).

Como executar o projeto

1. Clone o repositório

Escolha o método mais simples para você:

Com Git

No terminal, execute:

git clone https://github.com/leandrofilho-png/agentedio.git

Sem Git

No topo desta página, clique no botão verde Code;

Clique em Download ZIP;

Extraia a pasta baixada.

2. Abra a pasta no seu editor
No seu editor (no caso deste projeto, o Visual Studio Code), abra a pasta do projeto clonado/extraído.

3. Execute o comando do seu agente de IA
Dentro do editor, no terminal integrado, execute o comando correspondente ao harness que você escolheu.

Consulte a documentação do harness para o comando exato.

