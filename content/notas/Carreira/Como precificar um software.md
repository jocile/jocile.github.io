---
title: "Como precificar um software"
date: 2026-12-28
draft: false
tags:
  - carreira/freelancer
  - carreira/precos
description: "Do custo da sua hora às três opções da proposta: um método para dar preço fechado a um software, com calculadora em Python."
Friend: "[[Product Requirement Document]]"
Challenger: "[[CLT direitos e deveres]]"
Child: "[[App para confeitaria]]"
---

> [!abstract] Resumo
> O preço de um software fica entre dois números: o **mínimo**, que paga as suas contas, e o **máximo**, que faz sentido para o cliente. Vamos calcular os dois e montar uma proposta com três opções.

## Quanto cobrar de uma barbearia?

Uma barbearia perde cerca de 25 horários por semana, a R$ 45 cada, porque ninguém responde a tempo. Ela pede agenda online, cadastro de clientes e aviso automático. **Anote um preço antes de rodar.**

```python
from math import ceil

def centena(valor):              # arredonda sempre para cima
    return ceil(round(valor, 2) / 100) * 100

# 1. Hora mínima
ganho, gastos = 3000, 300        # por mês
imposto, folga = 0.10, 0.20
horas_pagas = 40 * 11            # 40 h por mês, 11 meses
hora = (ganho + gastos) * 12 / (1 - imposto) / horas_pagas * (1 + folga)

# 2. Horas do projeto: tudo certo, normal, deu ruim
partes = {"agenda": (8, 12, 24), "cadastro": (4, 6, 10), "aviso": (4, 8, 20)}
horas = sum((a + 4 * b + c) / 6 for a, b, c in partes.values()) * 1.25
minimo = centena(horas * hora)

# 3. Quanto vale para o cliente
perda_anual = 25 * 45 * 52
maximo = perda_anual * 0.10

print(f"Hora mínima: R$ {hora:.0f}")
print(f"Horas:       {horas:.1f}")
print(f"Mínimo:      R$ {minimo}")
print(f"Máximo:      R$ {maximo:.0f}")
print(f"Recomendada: R$ {centena(minimo * 1.25)}")
```

> [!success]- Resposta
> ```text
> Hora mínima: R$ 120
> Horas:       36.2
> Mínimo:      R$ 4400
> Máximo:      R$ 5850
> Recomendada: R$ 5500
> ```
> O preço de R$ 5.500 paga o seu trabalho e custa menos de 10% do que a barbearia perde em um ano.

## O caminho do preço

```mermaid
flowchart TD
    accTitle: Caminho do preço de um software
    accDescr: A hora mínima e a estimativa de horas dão o mínimo. A conversa com o cliente dá o máximo. Entre os dois ficam as três opções da proposta, depois o contrato e a mensalidade.
    A["Hora mínima"] --> C["Mínimo<br>horas × hora"]
    B["Horas do projeto"] --> C
    D["Conversa:<br>quanto custa o problema?"] --> E["Máximo<br>10% do ganho anual"]
    C --> F["Três opções"]
    E --> F
    F --> G["Contrato<br>e entrada"]
    G --> H["Mensalidade<br>de manutenção"]
```

| Etapa | Regra | Erro comum |
| --- | --- | --- |
| **Hora mínima** | dividir por (1 − imposto) e só contar horas pagas | somar 10% em vez de dividir por 0,9 |
| **Estimativa** | três tempos por parte, mais 25% de folga | imaginar que tudo dará certo |
| **Conversa** | descobrir o custo do problema antes do preço | dar preço na primeira mensagem |
| **Proposta** | três opções que mudam na entrega | dar desconto sem tirar nada |
| **Contrato** | entrada de 30% a 50% e o que **não** entra | combinar tudo pelo WhatsApp |
| **Mensalidade** | preço próprio, com período mínimo | consertar de graça |

> [!info] A hora mínima é o chão, não o preço
> O cliente não vê esse número. Se a IA reduzir o seu tempo pela metade, o problema resolvido continua valendo o mesmo, e o preço também.

> [!example]- As três opções da barbearia
> | Opção | O que entra | Conta | Preço |
> | --- | --- | --- | ---: |
> | **Completa** | tudo, mais 3 meses de manutenção | máximo + 20% | R$ 7.100 |
> | **Recomendada** | agenda, cadastro e aviso | mínimo + 25% | R$ 5.500 |
> | **Essencial** | agenda e cadastro | mínimo dela (R$ 3.000) + 25% | R$ 3.800 |
>
> Apresente da mais cara para a mais barata. A pergunta do cliente muda de "fecho ou não?" para "qual das três?".

> [!example]- Cinco perguntas para a conversa
> 1. Por que resolver isso agora?
> 2. O que acontece se nada mudar?
> 3. Quanto o problema custa hoje, em horas, vendas perdidas ou erros?
> 4. Quem decide, e quanto pensa em investir?
> 5. Por que me procurou?
>
> Se o projeto for grande ou confuso, venda antes um **diagnóstico pago**: um documento com o que entra, o que fica fora e o prazo.

## Limites do método

> [!warning] Antes de usar
> - **Os 10% e os 25% são convenções** do curso, não leis do mercado.
> - **O ganho é uma estimativa.** Use os números que o cliente disser, não os seus.
> - **Em negócio pequeno, o máximo pode ficar abaixo do mínimo.** Corte partes ou recuse.
> - **Não resolve o preço por assinatura,** em que o mesmo sistema atende vários clientes.
> - **Imposto muda por caso:** confirme com um contador.

## Pratique

- [ ] Calcular a sua hora mínima, trocando os valores do código ou na [calculadora do curso](https://calculadora-precificacao-tawny.vercel.app/).
- [ ] Refazer a conta do seu último projeto: ficou acima do mínimo?
- [ ] Escrever o que **não** entra na próxima proposta.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **o preço vem do valor para o cliente; a hora só mostra o limite.**

- ⬅️ **Parecido:** [[Product Requirement Document|PRD]], que também escreve o que entra e o que fica de fora antes de começar
- ➡️ **Contesta:** [[CLT direitos e deveres|CLT]], em que o trabalho é pago pela jornada, e não pelo resultado
- ⬇️ **Leva a:** [[App para confeitaria]], um projeto com escopo escrito antes do código

## Referências

- [Como Precificar um Software](https://hub.asimov.academy/curso/como-precificar-um-software/), curso de Mykael Lima na Asimov Academy, base deste resumo. O exemplo da barbearia é nosso, com números inventados.
- [Calculadora de Precificação](https://calculadora-precificacao-tawny.vercel.app/), indicada nas aulas: faz a mesma conta em quatro passos, da hora mínima às três opções.
