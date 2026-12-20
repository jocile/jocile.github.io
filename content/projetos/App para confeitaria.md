---
title: 🧁 App para Confeitaria
date: 2026-12-17
draft: false
description: "PWA para uma confeitaria artesanal gerenciar encomendas, sinal e prazos, feito com Spec-Driven Development, Flask, React e PostgreSQL."
tags:
  - projetos
  - flask
  - react
  - typescript
  - postgresql
  - spec-driven-development
  - tdd
quantidade: 1
---

## O problema

Uma confeitaria artesanal de biscoitos, suspiros e docinhos recebe quase todas as encomendas pelo WhatsApp. O controle fica espalhado entre conversas, caderno e memória: quem já pagou o sinal, quanto falta receber, se dá tempo de produzir até a data pedida e quantas entregas já estão marcadas para o mesmo dia.

O objetivo do projeto é um aplicativo profissional e fácil de usar no celular, que organize esse fluxo sem exigir que a confeiteira aprenda jargão de tecnologia.

> [!INFO] Situação atual
> A Fase 1 (gestão de encomendas) é um piloto de uso interno com uma confeiteira real. O código está em desenvolvimento, em repositório privado. As próximas fases são um **catálogo online**, em que os clientes fazem o pedido pelo link, e a **generalização do app para outras confeitarias**.

## O que o app faz

- **Clientes** com telefone de WhatsApp obrigatório, no formato internacional (E.164).
- **Encomendas** que passam por um ciclo de status: `orcamento` → `aguardando_sinal` → `confirmada` → `em_producao` → `pronta` → `entregue` (ou `cancelada`).
- **Sinal de 50%**, arredondado para cima, com o saldo absorvendo a diferença.
- **Prazo mínimo por categoria**: suspiros pedem 3 dias de antecedência; biscoitos e docinhos, 2. O app **avisa**, e a dona decide.
- **Limite diário** de encomendas por data de entrega, também como aviso, sem bloquear.
- **Papéis**: a dona tem acesso total; a funcionária registra e atualiza status, mas não confirma pedido sem sinal.

## Como foi construído: especificação antes do código

O projeto segue **Spec-Driven Development (SDD)**. Antes da primeira linha de código, escrevi:

| Documento | Conteúdo |
| --- | --- |
| Constituição | 24 princípios numerados que orientam as decisões |
| Regras de negócio | 28 regras (`RN-01` a `RN-28`) |
| Decisões | 9 decisões de produto fechadas com a confeiteira |
| Histórias de usuário | Cada uma com critérios de aceite (`CA-xx.y`) |
| Contrato da API | `openapi.yaml`, fonte única dos tipos do front-end |
| ADRs | Registros das decisões de arquitetura (hospedagem, backup, licença...) |

Cada critério de aceite tem pelo menos um teste marcado com o seu ID. Um script no CI confere essa ligação e **falha o build se algum critério ficar sem teste**. Assim, a especificação e o código não se afastam com o tempo.

> [!TIP] Por que SDD?
> Num projeto com uma usuária real e pouco tempo, mudar de ideia no papel custa muito menos que mudar no código. As regras ficaram escritas e numeradas, então cada teste e cada pull request diz exatamente qual regra está cumprindo.

### Desenvolvimento assistido por IA

O código é escrito com o **Claude Code**, o assistente de programação da Anthropic, trabalhando a partir da especificação: as regras numeradas, os critérios de aceite e o contrato OpenAPI. A IA acelera a escrita, a revisão e os testes, e a especificação mais o CI garantem que nada chega ao app sem cumprir uma regra aprovada e passar nos testes.

## Arquitetura

```mermaid
flowchart LR
    C[Celular da confeiteira<br/>PWA React] -->|HTTPS| Caddy
    Caddy --> F[API Flask]
    F --> S[Serviços e domínio<br/>regras de negócio]
    S --> DB[(PostgreSQL)]
    DB -. backup diário cifrado .-> B2[(Backblaze B2)]
```

### Back-end

- **Flask** com *application factory* e blueprints, organizado em camadas: `api/` só valida a entrada e chama `servicos/` e `dominio/`, onde ficam cálculos, prazos e transições de status.
- **SQLAlchemy 2**, **Alembic** para migrações e **Pydantic** para validação.
- **Multi-tenancy desde o início**: toda tabela de negócio tem `negocio_id`, e toda consulta filtra por ele. As regras específicas da confeitaria (percentual do sinal, prazos, limite diário, fuso horário `America/Fortaleza`) ficam em **configuração no banco**, não no código.

### Front-end

- **React + TypeScript + Vite**, com **Tailwind** e **TanStack Query**.
- Interface *mobile-first* e instalável como **PWA**.
- Os tipos da API são **gerados do `openapi.yaml`** com `openapi-typescript`, e o CI falha se estiverem desatualizados.

### Decisões que valem destacar

- **Dinheiro em centavos inteiros**, nunca `float`. O saldo é calculado, não gravado.
- A encomenda guarda um ***snapshot*** do preço, do frete e do percentual do sinal. Se a dona mudar o preço amanhã, as encomendas antigas não mudam.
- Os prazos contam em **dias corridos**, uma decisão tomada junto com a confeiteira.

## Segurança e privacidade

- Senhas com **Argon2id** e sessão em **cookie `httpOnly`** com `SameSite=Lax` e proteção **CSRF**. Nenhum token vai para o `localStorage`.
- **Limite de tentativas** de login por IP e por e-mail.
- **Isolamento entre negócios**, coberto por testes que tentam ler dados de outra confeitaria.
- **Nenhum dado pessoal real** no repositório, nos testes ou nos logs. Os logs saem em JSON e passam por um filtro antes de ir para o Sentry.
- Segredos só em variáveis de ambiente, com o `gitleaks` bloqueando commits suspeitos.

## Qualidade e CI

| Camada | Ferramentas |
| --- | --- |
| Back-end | `pytest`, `ruff`, `mypy`, Schemathesis (testes de contrato) |
| Front-end | Vitest, Testing Library, ESLint, `tsc` |
| Ponta a ponta | Playwright (planejado) |
| Documentação | `markdownlint` em todos os `.md` |
| Segurança | gitleaks, Bandit, pip-audit, npm audit, Trivy |

As ações do GitHub Actions ficam fixadas pelo hash do commit, e o Dependabot abre PRs semanais de atualização.

## Operação

- Deploy em uma **VPS** com **Docker Compose** e **Caddy**, que cuida do HTTPS automaticamente.
- **Backup diário** do PostgreSQL com `pg_dump`, **cifrado com `age`** e enviado ao **Backblaze B2** por um timer do systemd.
- **Teste de restauração mensal**: um backup só vale se já foi restaurado com sucesso.

## O que aprendi

- **Escrever a regra antes do código** deixou as conversas com a confeiteira mais objetivas: em vez de "como o app deve funcionar?", a pergunta passou a ser "a regra RN-07 está certa?".
- **O contrato OpenAPI como fonte da verdade** acabou com a divergência entre back-end e front-end.
- **Avisar em vez de bloquear** respeita quem conhece o negócio. O app mostra o risco, e a decisão continua sendo da dona.
- **Infraestrutura pequena também precisa de backup testado.** Um backup que nunca foi restaurado é só uma esperança.

## Próximos passos

- Concluir o "esqueleto andante": cadastro de clientes e encomendas, do banco à tela.
- Mostrar cada tela à confeiteira antes de considerar uma entrega pronta.
- Fase 2: catálogo online, com os produtos, os preços e o pedido feito pelo próprio cliente.
- Fase 3: preparar o app para outras confeitarias.
