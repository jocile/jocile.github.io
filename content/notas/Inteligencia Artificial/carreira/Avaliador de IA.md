---
title: "Avaliador de IA: alinhamento e julgamento humano"
date: '2026-06-07'
draft: false
tags:
- inteligencia-artificial/carreira
- inteligencia-artificial/alinhamento
- carreira/trabalho-remoto
description: "O avaliador de IA usa julgamento humano para alinhar modelos de linguagem a critérios de correção, segurança e utilidade, e entrega muitos dados pessoais às plataformas que o contratam."
migrado_de: 11-Analista-de-IA/Avaliador de IA.md
---

> [!abstract] Resumo
> O **alinhamento de IA** é o trabalho de ajustar um modelo para que ele siga instruções humanas de forma correta, segura e útil. Quem faz esse ajuste é o **avaliador de IA**. Nesta nota vemos uma tarefa de reescrita, por que a IA ainda depende de gente para aprender e quais dados você entrega ao trabalhar para essas plataformas.

## Uma tarefa de reescrita

Na nota [[Analista de IA]] vimos uma tarefa de classificação (escolher entre duas respostas). Aqui o avaliador recebe **uma** resposta e precisa reescrevê-la.

> **Prompt:** "Meu código dá erro: `print("Total: " + 10)`. Por quê?"
>
> **Resposta do modelo:** "Isso acontece porque Python é uma linguagem fortemente tipada. Você deve usar conversão de tipos. Python é uma linguagem muito popular e versátil, usada em ciência de dados, web e automação."

> [!question] Preveja antes de ler a resposta
> Liste o que você mudaria nessa resposta antes de abrir a versão reescrita.

> [!success]- Reescrita do avaliador
> "O erro é `TypeError`: o Python não junta texto (`str`) com número (`int`) usando `+`. Converta o número para texto:
>
> ```python
> print("Total: " + str(10))   # Total: 10
> print(f"Total: {10}")        # alternativa com f-string
> ```"
>
> **O que mudou e por quê:**
> - nomeia o erro que o aluno vai ver na tela;
> - mostra o código corrigido em vez de só dizer "use conversão de tipos";
> - corta a frase sobre popularidade do Python, que não responde à pergunta.

A versão reescrita vira um **exemplo de comportamento-alvo**: o modelo é treinado para imitar respostas assim. É o mesmo que um professor faz ao devolver uma redação corrigida com a versão melhorada ao lado.

## O que é alinhamento de IA

> [!info] Definição
> **Alinhamento de IA** (*AI alignment*) é o processo de calibrar o comportamento de um modelo para que as respostas sigam diretrizes éticas, raciocínio lógico e objetivos definidos por humanos.

O modelo processa texto muito rápido, mas não tem discernimento moral nem sabe o que é adequado para cada público. Sem gente avaliando, ele não distingue o que é **logicamente correto** do que é **aceitável**.

### Da rotulagem ao rotulamento cognitivo

O trabalho mudou bastante na última década:

| Critério | Anotação tradicional | Alinhamento (rotulamento cognitivo) |
| --- | --- | --- |
| Foco | identificar objetos e aplicar etiquetas | avaliar lógica, ética e precisão |
| Exigência | baixa, tarefas repetitivas | alta: especialistas e universitários |
| Objetivo | ensinar a IA a "ver" | ensinar a IA a "raciocinar" |
| Exemplo | marcar pedestres numa foto | reescrever uma explicação de código, como acima |

Esse modelo de trabalho tem nome: **human-in-the-loop** (HITL), o humano dentro do ciclo de treinamento.

### Os três tipos de tarefa

| Tarefa | O que o avaliador faz | O que o modelo aprende |
| --- | --- | --- |
| Classificação | escolhe a melhor entre duas respostas e justifica | quais respostas as pessoas preferem |
| Reescrita aberta | corrige e melhora uma resposta | um exemplo do comportamento desejado |
| Multimodal | transcreve, descreve ou resume áudio, imagem e vídeo | a relacionar texto com o mundo visual e sonoro |

### Habilidades que contam

- **Raciocínio lógico**: desmontar um argumento e achar o passo errado.
- **Leitura crítica**: seguir diretrizes longas sem pular detalhes.
- **Conhecimento de domínio**: Direito, Saúde, Educação ou programação, com destaque para **Python**.
- **Atenção aos detalhes**: um erro sutil pode passar despercebido para quem lê rápido.

## Dados que você entrega

Trabalhar nessas plataformas significa fornecer dados em duas frentes.

**Dados para treinar os modelos**: textos, áudios, imagens e vídeos que você produz ou anota. Algumas tarefas pedem fotos ou gravações suas, com um termo de consentimento específico.

**Dados pessoais no cadastro**:

| Tipo | Exemplos |
| --- | --- |
| Identificação | nome, endereço, e-mail, telefone, passaporte ou carteira de motorista |
| Biometria | fotos, vídeo e áudio gravados na entrevista com a Zara e na verificação da Persona |
| Perfil profissional | currículo, histórico acadêmico, resultados dos testes |
| Localização | endereço IP, para conferir o país de residência |

> [!warning] Leia os termos antes de gravar a entrevista
> - Ao fazer a entrevista em vídeo da [[Alignerr]], o candidato concede à empresa o direito **irrevogável** de usar a gravação para treinar tecnologias de IA.
> - Há relatos em fóruns de candidatos que fizeram testes longos sem pagamento e foram rejeitados. Eles desconfiam que as respostas serviram de dado de treino. São relatos, não fatos comprovados, mas o risco existe.
> - Já houve incidentes em que dados pessoais de clientes ficaram visíveis para revisores freelancers. Certificações como a ISO 27001 reduzem o risco, mas não o eliminam.
> - Para quem mora no Brasil, a LGPD garante o direito de pedir acesso e exclusão dos seus dados. Guarde cópia dos termos que aceitar.

## Armadilhas e contrapontos

> [!warning] O que a fonte original exagerava
> - **"A IA não pode se auto-ensinar"**: hoje parte da avaliação já é feita por outros modelos (*AI feedback*). O julgamento humano continua essencial nos casos difíceis, mas o volume de tarefas simples tende a cair.
> - **Remuneração de US$ 60 a US$ 150 por hora**: são valores anunciados para perfis raros. Veja os riscos de fila vazia e pagamento condicionado em [[Analista de IA]].
> - **"Professores da IA"**: a comparação ajuda a entender a tarefa, mas o vínculo é de autônomo por projeto, sem a estabilidade de um emprego.

## Pratique

- [ ] Peça a um chatbot que explique um erro comum da sua área e reescreva a resposta como na tarefa acima.
- [ ] Liste em 3 tópicos o que você mudou e por quê.
- [ ] Leia a política de privacidade de uma plataforma de avaliação e anote o que ela faz com as gravações.

## Conexões

- [[Analista de IA]]: visão geral da função, perfis e remuneração.
- [[Alignerr]]: passo a passo do cadastro, incluindo a entrevista com a Zara.
- [[Alignerr FAQ]]: dúvidas rápidas da candidatura.
- [[Inteligência Artificial]]: visão geral da área.
