---
name: excalidraw-quartz
description: Use quando o usuário pedir um desenho do Excalidraw para uma nota do jocile.com (Quartz v5), um visual mais elaborado que o Mermaid ou um desenho que ele possa ajustar à mão no Obsidian. Também para trocar texto ou cor em um desenho do Excalidraw que já existe. Gera mapa em árvore (tópico que se divide em subtópicos), mapa de conceitos (um centro com 4 a 6 blocos em volta), bússola de ideias (uma afirmação e quatro perguntas: de onde vem, aonde leva, o que apoia, o que contesta ou falta) e quadros em sequência (3 a 8 etapas com emoji e uma frase, como história em quadrinhos ou storyboard). Também quando um .excalidraw.md gerado sai cortado, pequeno no celular ou com cor errada no modo escuro. Pedido genérico de diagrama, mapa mental ou visual, sem citar Excalidraw nem algo mais elaborado, começa na mermaid-quartz, que é o padrão do site.
---

# Desenhos do Excalidraw publicáveis no Quartz

Escreva só o **tópico**, em lista Markdown. O script calcula posições, tamanhos, cores e setas e grava o `.excalidraw.md`, que abre no Obsidian e aparece no site. Não escreva coordenadas nem edite o JSON: é onde nascem os textos cortados e as caixas sobrepostas.

## Excalidraw ou Mermaid

O padrão do site é Mermaid, por escolha do usuário: fica dentro da nota e se corrige como texto. O Excalidraw é a opção mais elaborada, para organizar ideias e conceitos. Se um pedido genérico ganharia muito com ele, sugira em uma linha e siga com o Mermaid.

| Situação                                                         | Use                              |
| ---------------------------------------------------------------- | -------------------------------- |
| Mapa mental elaborado, com um assunto e suas divisões            | Excalidraw, `arvore`             |
| Mapa de conceitos elaborado, com uma ideia e 4 a 6 partes        | Excalidraw, `conceitos`          |
| Examinar uma ideia que se discute, com apoios e contrapontos     | Mermaid (skill `bussola-ideias`) |
| O usuário pede a bússola no Excalidraw, ou em branco para a turma | Excalidraw, `bussola`            |
| Etapas, história ou cronologia em sequência                      | Mermaid, `timeline TD`           |
| O usuário pede quadrinhos ou storyboard, com 3 a 8 cenas         | Excalidraw, `quadros`            |
| Mapa mental ou diagrama simples                                  | Mermaid (skill `mermaid-quartz`) |
| O usuário quer ajustar à mão no Obsidian                         | Excalidraw                       |
| Processo com decisões, sequência, classes, ER, estados, Gantt    | Mermaid (skill `mermaid-quartz`) |
| O conteúdo muda com frequência ou precisa aparecer no `git diff` | Mermaid                          |
| Comparar opções por critério                                     | Tabela                           |

Não use o desenho para repetir a navegação do site: o sumário já mostra os títulos, e o "Abrir mapa da nota", as ligações entre notas.

## Como gerar

1. Escreva o tópico em um arquivo temporário, fora do repositório, com um único item na raiz:

   ```markdown
   - **Agente de IA** decide e age
     - Modelo
       - Decide o próximo passo
     - Ferramentas
       - Funções com `@tool`
       - APIs e bancos de dados
     - Memória
       - Guarda a conversa
     - Middleware
       - Pede aprovação
   ```

2. Rode, a partir da raiz do repositório:

   ```powershell
   python .claude/skills/excalidraw-quartz/scripts/gerar_desenho.py conceitos topico.md "content/notas/Pasta/Mapa de Agentes.excalidraw.md"
   ```

   Troque `conceitos` por `arvore`, `bussola` ou `quadros` para os outros tipos.

3. Cole na nota a linha que o script mostra, com um parágrafo antes dizendo o que o desenho mostra (ajuda o aluno e quem usa leitor de tela):

   ```markdown
   ![[Mapa de Agentes.excalidraw|static]]
   ```

O nome do arquivo vira o título acima do desenho no site, então escolha um nome que faça sentido para o leitor e que não exista em outra pasta. Grave ao lado da nota, nunca em `private/` ou `gemini-scribe/` se for publicar.

O usuário gosta do zoom no celular, então não empilhe nem simplifique um desenho só para a letra ficar grande. O script já escolhe a linha certa:

- **`bussola` sai sem `|static`:** ela é larga, e os botões de zoom ficam no canto vazio. Em troca, arrastar o dedo ou girar a roda do mouse sobre o desenho mexe nele, e não na página.
- **`arvore`, `conceitos` e `quadros` saem com `|static`:** neles, os botões cobrem o último bloco. Tire se o leitor precisar do zoom.

## O tópico

| Tipo        | Níveis                    | Tamanho                                       |
| ----------- | ------------------------- | --------------------------------------------- |
| `arvore`    | Até 5                     | Até uns 15 itens; acima de 25 o script avisa  |
| `conceitos` | 3: centro, blocos, linhas | 4 a 6 blocos, com 1 a 3 linhas curtas em cada |
| `bussola`   | 3: ideia, lados, linhas   | Os 4 lados, com 1 a 3 linhas curtas em cada   |
| `quadros`   | 3: título, quadros, frase | 3 a 8 quadros, com uma frase em cada          |

### Bússola

Quatro itens com o nome do lado, em qualquer ordem. O script escreve as perguntas:

```markdown
- A aula expositiva funciona
  - Norte
    - Ensinar muito em pouco tempo
  - Oeste
    - Organiza conteúdo complexo
  - Leste
    - Pode limitar a participação
  - Sul
    - Expor em blocos curtos, com perguntas
```

| Lado  | Pergunta                 |
| ----- | ------------------------ |
| Norte | De onde vem?             |
| Sul   | Aonde leva?              |
| Oeste | O que apoia?             |
| Leste | O que contesta ou falta? |

- No centro vai uma **afirmação** ("a aula expositiva funciona"), não um tópico ("aula expositiva"): só afirmação tem contraponto.
- No leste cabem a objeção, a alternativa e o que deixaria a ideia muito melhor ("falta um momento de prática").
- Lado sem subitens sai em branco, para o aluno preencher.
- Assunto sem controvérsia não pede bússola. Use `arvore`.
- O conceito está na nota pública `content/notas/Obsidian/Organizacao/Bussola de ideias.md`.

### Quadros

Antes de desenhar, mostre o roteiro ao usuário em uma tabela (quadro, emoji, título, frase) e espere a aprovação: mudar uma linha da tabela é mais fácil que refazer o desenho.

```markdown
- Como o RAG responde
  - 📚 Preparar (antes)
    - O manual da escola é dividido em trechos e guardado.
  - 🙋 Perguntar
    - "Faltei à prova. Posso fazer outra?"
  - 🔎 Buscar
    - O sistema acha os trechos com sentido parecido.
```

- Conte **um caso** do começo ao fim, com alguém fazendo algo, em vez de definir cada etapa.
- O script numera os quadros e põe as setas. Não escreva o número no título.
- O emoji vem primeiro, separado por espaço. Use um simples, que já diga a etapa.
- `(antes)` no fim do título deixa o quadro cinza e tracejado: é a etapa que acontece uma vez só, antes da sequência.
- Título de uma ou duas palavras, e frase de até uns 60 caracteres.
- Processo com "se sim, se não" fica no fluxograma do Mermaid.

### Regras do texto

- Rótulos curtos, de 2 a 6 palavras. Explicação longa fica no texto da nota.
- Em `conceitos`, o trecho em `**negrito**` é o título, e o resto do item vira a linha menor.
- Crase, negrito e links perdem a marcação. Um wikilink vira só texto: ponha o link na nota.
- `%%` e `# Drawing` quebram o formato do arquivo, e o script recusa.
- Ordem dos blocos em `conceitos`: 1 e 2 em cima, 3 e 4 embaixo, 5 no pé, 6 no topo.

## Desenho que já existe

O script para se o arquivo existir, porque o usuário pode ter ajustado o desenho à mão no Obsidian, e o ajuste não volta. `--sobrescrever` só com o sim dele para aquele arquivo. Sem o sim, gere com outro nome.

### Editar sem gerar de novo

Para trocar texto ou cor em um desenho pronto, use `editar_desenho.py`. Ele fala com o Excalidraw pela CLI do plugin, então precisa do Obsidian aberto, e mantém o que o usuário ajustou à mão. Edite só o desenho que ele indicou.

1. Veja os textos, os ids e as caixas:

   ```powershell
   python .claude/skills/excalidraw-quartz/scripts/editar_desenho.py ler "content/notas/Pasta/Mapa de Agentes.excalidraw.md"
   ```

2. Escreva as operações em um arquivo JSON temporário. O texto usa o id de `texto=`; cor e tamanho usam o de `caixa=`:

   ```json
   [
     { "op": "update", "id": "e9db9641", "set": { "text": "Mapeamento" } },
     { "op": "update", "id": "d5b5ba57", "set": { "backgroundColor": "#ffc9c9" } }
   ]
   ```

3. Aplique. O último argumento é a pasta da cópia, fora do repositório:

   ```powershell
   python .claude/skills/excalidraw-quartz/scripts/editar_desenho.py editar "content/notas/Pasta/Mapa de Agentes.excalidraw.md" operacoes.json C:/caminho/temporario/copias
   ```

A CLI **não reorganiza o desenho**: texto maior faz a caixa crescer sobre a de baixo ou vaza dela. Por isso:

- Troque por texto de tamanho parecido. Se precisar de mais espaço, mude `width` e `height` da caixa no mesmo pedido, mantendo a altura; na árvore, alargar uma caixa com filhos inclina um pouco o tronco dela.
- Saída 2 quer dizer que salvou, mas algo ficou sobreposto, vazou ou sumiu. Ajuste ou volte o texto antes de entregar.
- Para mudar a estrutura (itens novos, ramos movidos), gere outro desenho ou peça para o usuário mexer no Obsidian.
- Saída 1 com "Drawing changed": ele mexeu no desenho nesse meio-tempo. Leia de novo.
- Diga ao usuário onde ficou a cópia.

## Conferir antes de entregar

Para uma olhada rápida, com o Obsidian aberto, gere uma imagem e veja (`--tema dark` mostra o modo escuro):

```powershell
python .claude/skills/excalidraw-quartz/scripts/editar_desenho.py imagem "content/notas/Pasta/Mapa de Agentes.excalidraw.md" C:/caminho/temporario/mapa.png
```

A imagem vem do Obsidian, e o site desenha um pouco diferente. Antes de publicar, confira no site:

1. Abra a nota no preview (skill `quartz-cli`, config `quartz-serve`).
2. Veja em tema claro, em tema escuro e a 375 px de largura.
3. Procure texto cortado e bloco com linhas demais. Se achar, encurte o tópico e gere de novo; não mexa no JSON.

Não faça commit nem push sem o sim do usuário: push na `v5` publica o site.

## Ao mudar o script

Rode os testes:

```powershell
python -m unittest discover -s .claude/skills/excalidraw-quartz/scripts
```

O que veio de teste no site e no Obsidian, e por isso não deve mudar sem repetir o teste:

- **Largura fixa: 480 em `arvore`, `conceitos` e `quadros`, 740 em `bussola`.** Com 480, a fonte 18 aparece com 11 px no celular, e dá para ler sem zoom. A bússola precisa de três colunas, então a letra encolhe e o leitor amplia.
- **Só cores da paleta do Excalidraw.** O plugin converte essas para o modo escuro; as outras ficam iguais.
- **Setas com 2 pontos.** Com 3 ou mais, o site desenha curva.
- **Largura das letras medida em três fontes.** O Obsidian usa a Virgil. O site também, com a cópia em `quartz/static/fonts/virgil.woff2` aplicada no `custom.scss`, porque o endereço que o plugin usa dá 404 (visto em 26/12/2026). Se a cópia não carregar, entra a fonte do sistema, e o texto precisa caber do mesmo jeito.
- **A CLI é chamada por `Obsidian.com`.** No Git Bash, o atalho `obsidian` devolveu vazio com parâmetros, sem erro (26/12/2026).
- **O Obsidian comprime ao salvar.** O bloco `json` vira `compressed-json`. É normal, e o site lê os dois.
