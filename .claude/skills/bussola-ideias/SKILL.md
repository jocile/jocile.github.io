---
name: bussola-ideias
description: Use sempre que criar ou revisar uma nota do jocile.com, mesmo sem pedido de ligações, e ao escrever a seção "Conexões" de uma nota do jocile.com, ao ligar notas entre si ou ao preencher as propriedades do K-Plex (Parent, Friend, Challenger, Child). Também quando o usuário pedir "bússola", "conexões com a bússola", "ligar estas notas", "de onde vem esta ideia" ou "qual é o contraponto desta nota".
---

# Bússola de ideias

**Padrão de toda nota criada ou revisada** (decisão do autor em 27/12/2026), menos `index.md`. Cada nota tem uma **ideia central**, e cada ligação diz **que relação** tem com ela. A posição já tem sentido: o leste sempre desafia. O conceito, para o leitor, está em `content/notas/Obsidian/Organizacao/Bussola de ideias.md`.

## Os quatro lados

| Lado | Pergunta | Rótulo no texto | Propriedade do K-Plex |
| --- | --- | --- | --- |
| Norte | De onde vem? | ⬆️ **De onde vem:** | `Parent` |
| Oeste | O que apoia ou se parece? | ⬅️ **Apoia:** ou **Parecido:** | `Friend` |
| Leste | O que contesta ou falta? | ➡️ **Contesta:** | `Challenger` |
| Sul | Aonde leva? | ⬇️ **Leva a:** | `Child` |

## Procedimento

1. **Escreva a ideia central** como afirmação que alguém possa contestar: "organize pelo uso, não pelo assunto". "Método PARA" é tópico, e tópico não tem contraponto.
2. **Leia as notas candidatas** em `content/`, inteiras. O título não basta para dizer a relação.
3. **Escolha até um link por lado.** Nota que reúne outras pode ter mais de um no sul.
4. **Escreva o motivo** de cada ligação em uma frase, ligada à ideia central. Se a frase servir para qualquer par de notas ("também fala de organização"), tire o link.
5. **Cobre o leste.** A objeção deve ser a que faria quem discorda. Sem nota que conteste, deixe vazio.
6. **Rode o script**, que confere os links e copia as ligações do texto para as propriedades: `python -X utf8 scripts/curadoria/bussola.py "<nota>" --gravar`. Não escreva as propriedades à mão. Repita sempre que mudar "Conexões".

Lado sem resposta honesta fica vazio, no texto e nas propriedades. Assunto sem nota não vira link: avise o usuário.

## Exemplo

Da nota _Método PARA_:

```markdown
---
Parent: "[[Metodologias de organizacao]]"
Friend: "[[Sistema Johnny.Decimal.md]]"
Challenger: "[[Zettelkasten]]"
Child: "[[Obsidian]]"
---

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **organize pelo uso, não pelo assunto.**

- ⬆️ **De onde vem:** [[Metodologias de organizacao|Metodologias de organização]], que compara este método com os outros
- ⬅️ **Parecido:** [[Sistema Johnny.Decimal.md|Johnny.Decimal]], que também limita as opções para decidir rápido
- ➡️ **Contesta:** [[Zettelkasten]], porque uma ideia serve a vários projetos e não cabe em uma pasta
- ⬇️ **Leva a:** [[Obsidian]], onde dá para criar as quatro pastas hoje
```

- Dois links no mesmo lado viram lista YAML na propriedade.
- Nota com ponto no nome leva `.md` no link, como `[[Sistema Johnny.Decimal.md]]`.

## Quando usar cada parte

| A nota | O que vai no centro | Os lados | Desenho |
| --- | --- | --- | --- |
| Defende uma ideia que se discute | a afirmação | os quatro da tabela acima | se ajudar a entender a nota |
| Ensina um comando ou um passo a passo | o que ela permite fazer | norte: pré-requisito · oeste: parecido · leste: alternativa, ou quando não usar · sul: próximo passo | não |
| É aula de `turmas/` | o que o aluno passa a saber fazer | norte: aula anterior · oeste: teoria em `notas/` · leste: alternativa, se houver · sul: próxima aula | não |
| É `index.md` | sem bússola | só por onde começar | não |

Em nota sem controvérsia, o leste costuma ficar vazio. Não invente objeção. Nota pronta que ninguém pediu para revisar fica como está: a bússola entra na próxima revisão dela.

O desenho é em Mermaid: copie o modelo de `.claude/skills/mermaid-quartz/references/bussola.md`. Excalidraw (skill `excalidraw-quartz`, tipo `bussola`) só quando o usuário pedir.
