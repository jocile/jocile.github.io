---
title: 📱 Apps profissionais sob medida para pequenos negócios
date: 2026-12-20
draft: false
description: "Desenvolvo aplicativos profissionais para o celular, com testes automatizados, segurança e backup, para pequenos negócios que ainda controlam encomendas, clientes e pagamentos pelo WhatsApp e pelo caderno."
tags:
  - servicos
  - projetos
---

## Seu negócio merece um app profissional

Muitos pequenos negócios funcionam assim: o pedido chega pelo WhatsApp, o valor fica anotado no caderno e o resto fica na memória. Funciona até o dia em que uma encomenda se perde na conversa, um sinal fica sem cobrar ou duas entregas são marcadas para o mesmo horário.

Eu desenvolvo **aplicativos profissionais sob medida** para essa rotina: fáceis de usar no celular, construídos com as mesmas práticas de engenharia de software das grandes empresas e feitos em torno de como **você** já trabalha.

> [!tip] Para quem é
> Confeitarias, salões, oficinas, ateliês, pequenas lojas e prestadores de serviço que atendem por encomenda ou agendamento.

## Um exemplo real: o app da confeitaria

Uma confeitaria artesanal de biscoitos, suspiros e docinhos recebia quase todos os pedidos pelo WhatsApp. Junto com a confeiteira, estou transformando esse controle num app para o celular. É isto que ele foi planejado para resolver:

| Antes                                         | Com o app                                                             |
| --------------------------------------------- | --------------------------------------------------------------------- |
| Pedidos espalhados nas conversas              | Cada encomenda tem um status: orçamento, confirmada, pronta, entregue |
| Conta de cabeça para saber quem pagou o sinal | O app calcula o sinal e mostra quanto falta receber                   |
| Pedido aceito sem tempo de produzir           | Avisa quando o prazo é curto, mas quem decide é a dona                |
| Entregas demais no mesmo dia                  | Mostra quantas entregas já estão marcadas para cada data              |
| Funcionária e dona com o mesmo acesso         | Cada uma vê e faz só o que lhe cabe                                   |
| Medo de perder tudo se o celular quebrar      | Backup diário, cifrado e guardado fora do servidor                    |

### As fases do projeto

O app cresce por fases. Cada uma só começa quando a anterior está em uso e aprovada pela confeiteira:

| Fase | O que entrega                                                                            | Situação                         |
| ---- | ---------------------------------------------------------------------------------------- | -------------------------------- |
| 1    | **Gestão de encomendas**: clientes, pedidos, sinal, prazos e entregas do dia             | 🚧 Em desenvolvimento, em piloto |
| 2    | **Catálogo online**: os clientes veem os produtos e os preços e fazem o pedido pelo link | 📋 Planejada                     |
| 3    | **Para outras confeitarias**: o mesmo app, com as regras de cada negócio configuráveis   | 📋 Planejada                     |

A fase 3 já está prevista na arquitetura: cada negócio tem os próprios dados isolados dos demais, e as regras (percentual do sinal, prazos, limite de entregas por dia) ficam em configuração, não no código.

### Como fica no celular

![[app-confeitaria-configuracoes.png|200]] ![[app-confeitaria-catalogo.png|200]] ![[app-confeitaria-pedido.png|200]]

Da esquerda para a direita: as **regras do negócio**, que a dona ajusta sem depender de programador (sinal, antecedência por categoria, limite de entregas e a assinatura); o **catálogo online** que o cliente abre pelo link; e o **pedido**, que confere o prazo de produção e cobra o sinal por Pix.

> [!note] Telas ilustrativas
> Os prints são amostras de design, com uma confeitaria e dados fictícios. O catálogo e o pagamento do sinal por Pix fazem parte da Fase 2, ainda planejada.

Quer ver os detalhes técnicos? Estão em [[App para confeitaria|🧁 App para Confeitaria]].

## Como trabalho

Antes de escrever qualquer código, combinamos **por escrito** como o app deve funcionar. Cada regra do seu negócio vira uma frase numerada, que você aprova. Assim, mudar de ideia acontece no papel, quando ainda é barato. Esse método se chama **Spec-Driven Development** (desenvolvimento guiado por especificação).

O diagrama mostra as etapas, da primeira conversa ao app em uso:

```mermaid
flowchart LR
    accTitle: Etapas do desenvolvimento do app
    accDescr: Conversa sobre o negócio, regras escritas e aprovadas, desenvolvimento com testes automatizados, piloto no dia a dia e ajustes, voltando ao piloto até a fase ficar pronta.
    A["Conversa<br>sobre o negócio"] --> B["Regras escritas<br>e aprovadas por você"]
    B --> C["Desenvolvimento<br>com testes automatizados"]
    C --> D["Piloto<br>no dia a dia"]
    D --> E["Ajustes"]
    E --> D
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class B,C destaque
```

- **Você fala a língua do seu negócio**, não a da tecnologia. As perguntas são do tipo "o sinal é sempre metade do valor?".
- **O app avisa, mas não manda.** Quem conhece o negócio é você: o app mostra o risco e a decisão continua sua.
- **Funciona no navegador do celular** e pode ser instalado na tela inicial, sem baixar nada da loja de aplicativos.

## Testes automatizados: cada regra é conferida a cada mudança

Cada regra que você aprovou vira **critérios de aceite**, e cada critério tem pelo menos um **teste automatizado** marcado com o seu número. A cada alteração no código, os testes rodam sozinhos, e uma verificação automática **impede a publicação** se alguma regra ficar sem teste ou se algum teste falhar.

Na prática: uma correção feita hoje não pode quebrar, sem ninguém perceber, a regra do sinal que funcionava ontem.

| O que é testado               | Como                                                                             |
| ----------------------------- | -------------------------------------------------------------------------------- |
| Regras do negócio             | Testes de unidade e de integração no servidor (`pytest`)                         |
| Telas                         | Testes dos componentes da interface (Vitest e Testing Library)                   |
| Contrato entre app e servidor | Testes gerados a partir da especificação da API (Schemathesis)                   |
| Qualidade do código           | Verificação de tipos e de estilo em cada mudança (`mypy`, `ruff`, ESLint, `tsc`) |

## Segurança e backup

| Proteção                         | O que significa para você                                                                          |
| -------------------------------- | -------------------------------------------------------------------------------------------------- |
| Senhas com Argon2id              | Mesmo que alguém copie o banco de dados, não consegue ler as senhas                                |
| Sessão protegida                 | Cookie seguro e proteção contra envio de formulário falsificado (CSRF)                             |
| Limite de tentativas de login    | Dificulta quem tenta adivinhar senhas                                                              |
| Acesso por papel                 | A funcionária não faz o que é só da dona, como confirmar pedido sem sinal                          |
| Dados isolados por negócio       | Testes automatizados tentam ler dados de outro negócio, e precisam falhar                          |
| Nenhum dado real em testes       | Os testes usam dados fictícios, e os registros do sistema passam por filtro de dados pessoais      |
| Verificação de segurança         | Ferramentas automáticas procuram senhas esquecidas no código e bibliotecas vulneráveis             |
| **Backup diário cifrado**        | Uma cópia do banco por dia, criptografada e guardada em outro provedor                             |
| **Restauração testada todo mês** | O backup é restaurado de verdade todo mês, porque um backup que nunca foi testado não garante nada |

## Tecnologias de ponta

- **Claude Code**, da Anthropic: assistente de programação com inteligência artificial que uso para escrever, revisar e testar o código com mais rapidez. Ele trabalha **a partir das regras que você aprovou**, e todo o código passa pelos testes automatizados e pela minha revisão antes de ir para o ar.
- **Python e Flask** no servidor, **React e TypeScript** nas telas, **PostgreSQL** como banco de dados.
- **PWA** (aplicativo web progressivo): instala no celular direto do navegador.
- **Docker** e **HTTPS automático** na hospedagem, com atualizações de segurança acompanhadas semanalmente.

## Vamos conversar?

Conte como é o seu dia a dia e o que mais dá trabalho hoje. Eu respondo dizendo como um app pode ajudar no seu caso e por qual fase começar.

📧 **[contato@jocile.com](mailto:contato@jocile.com)**

## Planos e preços

O app é oferecido por **assinatura mensal**: você não paga pelo desenvolvimento do sistema, só pelo uso, e recebe as melhorias de cada nova fase sem custo extra.

|                                                           | Essencial     | Profissional ⭐   | Completo       |
| --------------------------------------------------------- | ------------- | ----------------- | -------------- |
| **Mensal**                                                | **R$&nbsp;59/mês** | **R$&nbsp;99/mês**     | **R$&nbsp;149/mês** |
| **Anual** (paga 10 meses, usa 12)                         | R$&nbsp;590/ano    | R$&nbsp;990/ano        | R$&nbsp;1.490/ano   |
| Usuários                                                  | 1 (a dona)    | Até 3             | Ilimitados     |
| Encomendas, clientes, sinal, prazos e entregas do dia     | ✅            | ✅                | ✅             |
| Backup diário cifrado e restauração testada todo mês      | ✅            | ✅                | ✅             |
| Acesso por papel (dona e funcionárias)                    | —             | ✅                | ✅             |
| Catálogo online com pedido pelo link e sinal por Pix      | —             | ✅ _em breve_     | ✅ _em breve_  |
| Relatórios de vendas por produto e por mês                | —             | ✅ _em breve_     | ✅ _em breve_  |
| Catálogo com a sua marca (logo, cores e endereço próprio) | —             | —                 | ✅ _em breve_  |
| Suporte                                                   | E-mail        | E-mail e WhatsApp | Prioritário    |

Os itens marcados _em breve_ fazem parte da Fase 2 e entram na sua assinatura sem custo extra assim que forem lançados.

> [!tip] Condições
>
> - **14 dias grátis** para testar, sem cadastrar cartão.
> - **Sem fidelidade:** cancele quando quiser.
> - **Sem taxa de implantação:** a importação dos seus clientes de uma planilha e o treinamento inicial estão incluídos.
> - **Seus dados são seus:** exporte tudo em planilha a qualquer momento, como garante a LGPD.
> - **Preço de fundador:** os primeiros assinantes mantêm o valor contratado enquanto a assinatura estiver ativa.

**Formas de pagamento:** Pix Automático, cartão de crédito ou boleto, com cobrança recorrente. Você recebe um lembrete antes de cada vencimento.

**Precisa de algo que os planos não têm?** Funções exclusivas para o seu negócio são desenvolvidas sob orçamento, somadas à mensalidade do plano Completo.

📧 Para assinar ou tirar dúvidas: **[contato@jocile.com](mailto:contato@jocile.com)**
