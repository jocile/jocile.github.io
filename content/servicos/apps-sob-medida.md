---
title: 📱 Apps sob medida para pequenos negócios
date: 2026-12-20
draft: false
description: "Desenvolvo aplicativos simples, feitos para o celular, para pequenos negócios que ainda controlam encomendas, clientes e pagamentos pelo WhatsApp e pelo caderno."
tags:
  - servicos
  - projetos
---

## Seu negócio cabe num app simples

Muitos pequenos negócios funcionam assim: o pedido chega pelo WhatsApp, o valor fica anotado no caderno e o resto fica na memória. Funciona até o dia em que uma encomenda se perde na conversa, um sinal fica sem cobrar ou duas entregas são marcadas para o mesmo horário.

Eu desenvolvo **aplicativos sob medida** para esse tipo de rotina: simples, usados no celular e feitos em torno de como **você** já trabalha.

> [!tip] Para quem é
> Confeitarias, salões, oficinas, ateliês, pequenas lojas e prestadores de serviço que atendem por encomenda ou agendamento.

## Um exemplo real: o app da confeitaria

Uma confeitaria artesanal de biscoitos, suspiros e docinhos recebia quase todos os pedidos pelo WhatsApp. Junto com a confeiteira, estou transformando esse controle num app para o celular. É isto que ele foi planejado para resolver:

| Antes                                         | Com o app                                                           |
| --------------------------------------------- | ------------------------------------------------------------------- |
| Pedidos espalhados nas conversas              | Cada encomenda tem um status: orçamento, confirmada, pronta, entregue |
| Conta de cabeça para saber quem pagou o sinal | O app calcula o sinal e mostra quanto falta receber                 |
| Pedido aceito sem tempo de produzir           | Avisa quando o prazo é curto, mas quem decide é a dona              |
| Entregas demais no mesmo dia                  | Mostra quantas entregas já estão marcadas para cada data            |
| Funcionária e dona com o mesmo acesso         | Cada uma vê e faz só o que lhe cabe                                 |
| Medo de perder tudo se o celular quebrar      | Cópia de segurança diária e protegida                               |

> [!info] Situação do projeto
> O app está **em desenvolvimento**, num piloto com uma confeitaria real. As regras já foram combinadas e aprovadas com a confeiteira, e cada tela é mostrada a ela antes de ser considerada pronta.

Quer ver os detalhes técnicos? Estão em [[App para confeitaria|🧁 App para Confeitaria]].

## Como trabalho

Antes de escrever qualquer código, combinamos **por escrito** como o app deve funcionar. Cada regra do seu negócio vira uma frase numerada, que você aprova. Assim, mudar de ideia acontece no papel, quando ainda é barato.

O diagrama mostra as etapas, da primeira conversa ao app em uso:

```mermaid
flowchart LR
    accTitle: Etapas do desenvolvimento do app
    accDescr: Conversa sobre o negócio, regras escritas e aprovadas, primeiras telas, piloto no dia a dia e ajustes, voltando ao piloto até o app ficar pronto.
    A["Conversa<br>sobre o negócio"] --> B["Regras escritas<br>e aprovadas por você"]
    B --> C["Primeiras telas<br>no seu celular"]
    C --> D["Piloto<br>no dia a dia"]
    D --> E["Ajustes"]
    E --> D
    classDef destaque fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    class B destaque
```

- **Você fala a língua do seu negócio**, não a da tecnologia. As perguntas são do tipo "o sinal é sempre metade do valor?".
- **O app avisa, mas não manda.** Quem conhece o negócio é você: o app mostra o risco e a decisão continua sua.
- **Funciona no navegador do celular** e pode ser instalado na tela inicial, sem baixar nada da loja de aplicativos.
- **Seus dados ficam protegidos**, com senha, acesso separado por pessoa e cópia de segurança.

## Vamos conversar?

Conte como é o seu dia a dia e o que mais dá trabalho hoje. Eu respondo dizendo se um app faz sentido para o seu caso.

📧 **[contato@jocile.com](mailto:contato@jocile.com)**
