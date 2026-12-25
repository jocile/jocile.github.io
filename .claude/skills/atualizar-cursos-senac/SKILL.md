---
name: atualizar-cursos-senac
description: Atualiza a nota pública dos cursos do Senac em Sobral (content/cursos_senac_sobral.md), com os gratuitos do PSG e os pagos, buscando os dados nos sites oficiais. Use quando o usuário pedir "atualizar os cursos", "atualizar os cursos do Senac", "capturar os cursos", "ver turmas novas", "os cursos gratuitos mudaram?", incluir uma unidade nova de Sobral ou quando a coleta der erro. Não use para notas de aula nem para as vagas de emprego (app_vagas.py).
---

# Atualizar os cursos do Senac em Sobral

O script busca os dados e gera a nota inteira. Seu papel é rodar, conferir, explicar o que
mudou e cuidar dos casos que pedem decisão. **Nunca escreva preço, data ou curso à mão na
nota:** corrija o script ou relate o problema.

## Rotina

1. Na raiz do repositório, rode `python scripts/cursos_senac/atualizar.py`.
2. Leia os avisos da saída (tabela abaixo) e `git diff content/cursos_senac_sobral.md`.
3. Abra 1 curso gratuito e 1 pago no site oficial e compare data, horário e preço com a nota.
4. Rode `npx quartz build` e veja se não há erro.
5. Conte ao usuário, em poucas linhas: o que entrou, o que saiu, o que mudou e os avisos.
6. Faça o commit só destes arquivos: `content/cursos_senac_sobral.md` e
   `scripts/cursos_senac/estado.json`. Push publica o site: peça o sim antes de
   `git push origin v5`. Nunca use `npx quartz sync`.

## O que cada aviso pede

| Saída | O que fazer |
| --- | --- |
| `! unidade nova ... (incluída)` | Contar ao usuário. Entrou porque tem "Sobral" no nome |
| `! unidade nova ... fica em Sobral?` | Perguntar ao usuário. Se ficar, incluir o nome na regra de `coletar` e criar um teste |
| `! o site diverge no início` | O próprio site se contradiz. Avisar; a nota mostra a data oficial de início |
| `? curso novo sem sugestão` | Propor ao usuário uma ligação com outro curso e só gravar em `sugestoes.json` depois do sim |
| `? a turma é sua?` | Perguntar ao usuário e gravar a resposta em `minhas_turmas.json` |
| `x fora da nota, prazo encerrado` | Nada. O curso já não aceita inscrição |
| `ERRO: a nota foi editada à mão` | Mostrar o `git diff` e perguntar antes de usar `--sobrescrever` |
| `ERRO: Nenhum curso ... encontrado` | Abrir o site. Se não houver mesmo turmas, usar `--aceitar-vazio`; senão, o HTML mudou |
| Outro `ERRO` | A nota não foi alterada. Ver a seção seguinte |

## Quando o site muda

1. Rode com `--simular`, que mostra o resultado sem gravar.
2. Baixe a página do erro e compare com os seletores de `atualizar.py` (funções `ler_*`).
3. Corrija o seletor, inclua o caso em `test_atualizar.py` e rode
   `python -m unittest discover -s scripts/cursos_senac`.

O filtro do PSG é uma consulta interna do site (`_theme_filter_units`), não uma API oficial.

## Sugestões entre cursos

`scripts/cursos_senac/sugestoes.json` liga um curso (`de`) a outro (`para`), com o nome como
aparece no card, sem o turno. Cada card mostra só
uma linha 💡: a primeira regra cujo curso está aberto. A ordem no arquivo é a prioridade. Não diga
que um curso substitui outro sem comparar as Unidades Curriculares; na dúvida, use "Mesma área:".

## Turmas do professor

Há outros instrutores com os mesmos cursos, e o site do Senac não diz de quem é a turma.
`scripts/cursos_senac/minhas_turmas.json` guarda a resposta do usuário por turma, com o final do
endereço: `{"informatica-basica-sobral-noite-2027-12-4": true}`. `true` põe o selo no card;
`false` só encerra a pergunta. Nunca deduza pelo horário nem por turmas anteriores.

## Trilha

`scripts/cursos_senac/trilha.json` define os caminhos e a ordem, que são decisão do usuário. O
script só marca o que está aberto, procurando o texto de `busca` no nome dos cursos coletados.
O desenho (linha numerada e botões) fica em `quartz/styles/custom.scss`, no bloco "Trilha de cursos".
O texto diz "já ministrei", nunca "ministro": o site do Senac não informa o instrutor da turma.

## Imagens

`scripts/cursos_senac/imagens.json` liga o endereço de uma turma a uma imagem de
`content/assets/images/`. Use o final exato do endereço, entre barras: o cartaz traz datas e
horários, e não serve para a turma seguinte. Compare o cartaz com o card e avise se divergirem.
