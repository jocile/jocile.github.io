---
title: "Open WebUI: chat no navegador para modelos locais"
date: 2025-01-19
draft: false
tags:
  - inteligencia-artificial/ferramentas
  - inteligencia-artificial/ollama
  - docker
description: "Como instalar o Open WebUI com Python ou Docker, conectar ao Ollama, atualizar sem perder dados e resolver o erro de conexão."
migrado_de: 23-Inteligencia-Artificial/Ferramentas de IA/Openwebui.md
---

> [!abstract] Resumo
> O **Open WebUI** é uma página de chat, parecida com a do ChatGPT, que roda no seu computador e conversa com os modelos do [[Ollama local|Ollama]]. Nesta nota instalamos, conectamos, atualizamos e resolvemos o erro mais comum.

## Funcionando em dois comandos

Você precisa do **Python 3.11 ou 3.12** e do Ollama com pelo menos um modelo baixado. Dentro de um [[Ambientes virtuais com venv|ambiente virtual]]:

```shell
pip install open-webui
open-webui serve
```

Abra <http://localhost:8080> e crie a primeira conta. Ela é a do **administrador** e fica guardada no seu computador.

> [!question] Preveja
> Você desligou a internet depois de instalar e baixar o modelo. O chat continua respondendo?

> [!success]- Resposta
> Sim. A página e o modelo estão no seu computador. Só param os recursos que dependem da rede, como baixar modelos e pesquisar na web.

## O que conversa com o quê

```mermaid
flowchart LR
    N["Navegador"] --> W["Open WebUI"]
    W --> O["Ollama<br>porta 11434"]
    O --> M["Modelo<br>no seu disco"]
```

> [!info] Interface e motor
> O **Open WebUI** é a interface: telas, contas e histórico. O **Ollama** é o motor que executa o modelo. Se um deles estiver parado, o chat não responde.

## Instalação com Docker

O **Docker** isola o programa em um contêiner e é o caminho recomendado pelo projeto. Com o Ollama instalado no mesmo computador:

```shell
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

Agora o endereço é outro: <http://localhost:3000>.

| Parte do comando | Para que serve |
| --- | --- |
| `-d` | roda em segundo plano |
| `-p 3000:8080` | liga a porta 3000 do computador à 8080 do contêiner |
| `--add-host=...` | deixa o contêiner encontrar o Ollama do computador |
| `-v open-webui:/app/backend/data` | guarda contas e conversas em um volume, fora do contêiner |
| `--restart always` | sobe de novo quando o Docker reinicia |

Com placa **Nvidia** e o Nvidia Container Toolkit instalado, acrescente `--gpus all` e troque `:main` por `:cuda`.

## Erro de conexão com o Ollama

A página abre, mas nenhum modelo aparece? Siga na ordem:

1. **O Ollama está rodando?** Abra <http://localhost:11434>. Deve aparecer `Ollama is running`.
2. **Há modelo baixado?** Rode `ollama list`. Se a lista vier vazia, baixe um com `ollama pull`.
3. **O endereço está certo?** Em **Settings > Connections**, na seção de administrador, use o da sua instalação:

| Open WebUI instalado com | Endereço do Ollama |
| --- | --- |
| Python | `http://localhost:11434` |
| Docker | `http://host.docker.internal:11434` |

> [!question] Por que `localhost` não serve no Docker?
> Pense: para o contêiner, quem é "este computador"?

> [!success]- Resposta
> É o próprio contêiner. Lá dentro, `localhost` não chega ao Ollama, que está do lado de fora. O nome `host.docker.internal` aponta para o computador.

No Linux, o Ollama costuma aceitar só conexões do próprio computador, e o contêiner fica de fora. A saída mais simples é usar a rede do computador. A opção `-p` sai, e a página volta para a porta **8080**:

```shell
docker run -d --network=host -v open-webui:/app/backend/data -e OLLAMA_BASE_URL=http://127.0.0.1:11434 --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

## Atualize sem perder as conversas

Com Python:

```shell
pip install --upgrade open-webui
```

Com Docker, baixamos a imagem nova e recriamos o contêiner:

```shell
docker pull ghcr.io/open-webui/open-webui:main
docker stop open-webui
docker rm open-webui
```

Depois, repita o mesmo `docker run` da instalação.

> [!question] Preveja
> O `docker rm` apagou o contêiner. As conversas foram junto?

> [!success]- Resposta
> Não, porque estão no volume `open-webui`. Mas só voltam se o novo `docker run` tiver o mesmo `-v open-webui:/app/backend/data`.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Faça uma cópia dos dados antes de atualizar.** Uma versão nova pode mudar o banco de dados, e voltar atrás é difícil.
> - **Tutoriais antigos usam a imagem `:ollama`**, que traz os dois programas juntos. Ela foi descontinuada e deixará de receber versões.
> - **O Watchtower original** (`containrrr/watchtower`), indicado em muitos guias para atualizar sozinho, foi arquivado e falha no Docker 29 ou mais novo. Prefira atualizar à mão.
> - **A página aceita conexões da rede local por padrão.** Em rede compartilhada, como a da escola, use `open-webui serve --host 127.0.0.1` ou, no Docker, `-p 127.0.0.1:3000:8080`. Nunca abra a porta para a internet sem senha forte e HTTPS.
> - **Local não quer dizer leve.** O modelo usa a memória do seu computador; veja [[Modelo de IA Ideal para o seu Hardware]].
> - **Precisa mesmo dele?** Para um teste rápido, `ollama run` no terminal resolve. O Open WebUI compensa quando você quer histórico, documentos ou várias pessoas usando.

## Pratique

- [ ] Instale por um dos dois caminhos e crie a conta de administrador.
- [ ] Faça a mesma pergunta a dois modelos e compare as respostas.
- [ ] Pare o Ollama, recarregue a página e veja o que muda.

## Conexões

- **Antes desta:** [[Ollama local]]
- **Outras interfaces:** [[Modelos locais de IAs]]
- **Um chat feito por você:** [[Chatbot com IA local]]

## Referências

- [Documentação do Open WebUI](https://docs.openwebui.com/)
- [Conectar ao Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)
- [Código no GitHub](https://github.com/open-webui/open-webui)
- [Is Open WebUI The Ultimate Ollama Frontend Choice? (vídeo, em inglês)](https://www.youtube.com/watch?v=16fWf0VVeIo)
