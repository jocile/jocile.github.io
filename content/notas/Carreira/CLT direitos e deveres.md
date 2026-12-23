---
title: "CLT: direitos e deveres de quem trabalha com carteira assinada"
date: 2021-05-13
draft: false
tags:
  - carreira/direitos
  - carreira/emprego
description: "O que a CLT garante e cobra, com a jornada de 42 horas que vale desde dezembro de 2026 e o cálculo da hora extra em Python."
migrado_de: aulas/_posts/2021-05-13-clt-consolidacao-das-leis-trabalhistas.md
---

> [!abstract] Resumo
> A **CLT** (Consolidação das Leis do Trabalho) reúne as regras do emprego com carteira assinada. Vamos conferir um contracheque com Python, ver os principais direitos e deveres e entender o que mudou na jornada em dezembro de 2026.

## A hora extra veio certa?

Ana é programadora, ganha **R$ 2.100,00** por mês e tem jornada de 42 horas semanais. Neste mês fez **10 horas extras**, e o contracheque mostra R$ 143,20 por elas. Está certo?

```python
SALARIO = 2100.00
HORAS_EXTRAS = 10
DIVISOR = 210          # jornada de 42 horas semanais

hora_normal = SALARIO / DIVISOR
hora_extra = hora_normal * 1.5
total = hora_extra * HORAS_EXTRAS

print(f"Hora normal: R$ {hora_normal:.2f}")
print(f"Hora extra:  R$ {hora_extra:.2f}")
print(f"Total:       R$ {total:.2f}")
```

> [!question] Preveja antes de rodar
> A empresa pagou a mais, a menos ou o valor certo?

> [!success]- Resposta
> ```text
> Hora normal: R$ 10.00
> Hora extra:  R$ 15.00
> Total:       R$ 150.00
> ```
>
> Pagou a menos. A empresa usou o divisor antigo, **220**, da jornada de 44 horas. Troque o valor no código e confira: a conta dá R$ 143,18, e o contracheque arredondou a hora extra para R$ 14,32.

> [!info] Divisor
> É o número que transforma o salário do mês em valor da hora. Ele acompanha a jornada: quanto menor a jornada, menor o divisor e maior o valor da hora.

## O que mudou na jornada

A **Emenda Constitucional 141**, de outubro de 2026, reduziu a jornada máxima e criou o segundo dia de descanso, **sem reduzir o salário**:

| Período | Máximo por semana | Descanso semanal | Divisor |
| --- | --- | --- | --- |
| até 15/12/2026 | 44 horas | 1 dia | 220 |
| 16/12/2026 a 15/12/2027 | 42 horas | 2 dias | 210 |
| a partir de 16/12/2027 | 40 horas | 2 dias | 200 |

O limite normal continua em **8 horas por dia**. Na fase de 42 horas, o Supremo Tribunal Federal (STF) admitiu dias de até 8h24 sem hora extra, para a semana caber em cinco dias.

> [!warning] Há uma exceção
> A própria emenda afasta as regras de jornada para quem tem **diploma de nível superior** e recebe pelo menos **2,5 vezes o teto do INSS**, a não ser que a empresa ou a convenção coletiva garanta o contrário. Em TI, isso pode alcançar cargos mais altos; confira antes de assinar o contrato.

## De onde vem a CLT

Getúlio Vargas assinou o Decreto-Lei nº 5.452 em 1º de maio de 1943, durante o Estado Novo. Ele **consolidou**, isto é, juntou em um só texto, as leis trabalhistas que estavam espalhadas.

| Palavra | O que significa |
| --- | --- |
| **Empregador** | a empresa que assume o risco do negócio, contrata, paga e dirige o trabalho |
| **Empregado** | a pessoa física que trabalha de forma não eventual, sob as ordens do empregador e com salário |
| **Tempo de serviço** | o período à disposição do empregador, trabalhando ou aguardando ordens |

## Direitos

### No dia a dia

| Direito | Regra geral |
| --- | --- |
| Carteira assinada | registro em até 5 dias úteis |
| Hora extra | até 2 por dia, com pelo menos 50% a mais |
| Trabalho noturno | das 22h às 5h na cidade, com pelo menos 20% a mais |
| Intervalo | de 1 a 2 horas quando o dia passa de 6 horas |
| Entre um dia e outro | 11 horas seguidas de descanso |
| Vale-transporte | adiantado pela empresa para ir e voltar do trabalho |
| Insalubridade | 10%, 20% ou 40% do salário mínimo, conforme o grau |
| Periculosidade | 30% sobre o salário |

### Durante o ano

- **Salário mínimo:** R$ 1.621,00 em 2026. O valor muda todo janeiro.
- **13º salário:** um salário a mais por ano, proporcional aos meses trabalhados.
- **Férias:** 30 dias a cada 12 meses, com **um terço a mais** no pagamento. Faltas sem justificativa, a partir da sexta, diminuem os dias.
- **FGTS:** a empresa deposita 8% da remuneração em uma conta no seu nome. Esse valor não é descontado do salário.

### Família e saúde

- **Licença-maternidade:** 120 dias, com estabilidade da confirmação da gravidez até 5 meses depois do parto.
- **Licença-paternidade:** 5 dias em 2026, 10 dias a partir de 1º de janeiro de 2027 e 15 dias em 2028. Os 20 dias, previstos para 2029, dependem das contas do governo.
- **Acidente de trabalho:** emprego garantido por pelo menos 12 meses depois do fim do auxílio por acidente.

### Faltas que não descontam

| Motivo | Tempo |
| --- | --- |
| Casamento | até 3 dias seguidos |
| Morte de cônjuge, pais, avós, filhos, netos ou irmãos | até 2 dias seguidos |
| Doação de sangue | 1 dia a cada 12 meses |
| Título de eleitor | até 2 dias |
| Vestibular | os dias de prova |
| Testemunha ou outra ida à Justiça | o tempo necessário |
| Consulta médica de filho de até 6 anos | 1 dia por ano |
| Exame preventivo de câncer | até 3 dias a cada 12 meses |

## Na saída do emprego

| Verba | Demissão sem justa causa | Acordo entre as partes |
| --- | --- | --- |
| Salário dos dias trabalhados, férias e 13º proporcionais | sim | sim |
| Aviso prévio | 30 dias, mais 3 por ano na empresa, até 90 | metade, se for indenizado |
| Multa sobre o FGTS | 40% | 20% |
| Saque do FGTS | sim | até 80% |
| Seguro-desemprego | sim, se cumprir os requisitos | não |

## Deveres

- Cumprir o horário e registrar o ponto corretamente.
- Fazer as tarefas do contrato com cuidado e honestidade.
- Avisar e justificar as faltas.
- Guardar os segredos da empresa. Em TI, isso inclui senhas, código e dados de clientes.
- Respeitar colegas, chefes e clientes.

O descumprimento grave pode virar **justa causa**. O artigo 482 da CLT lista os casos, entre eles desonestidade (*improbidade*), abandono de emprego, embriaguez em serviço e violação de segredo.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Nem todo trabalho é CLT.** Estágio tem lei própria, e quem presta serviço como pessoa jurídica (PJ) não recebe 13º, férias nem FGTS. O jovem aprendiz tem contrato CLT, com regras especiais.
> - **Compare o pacote, não só o salário.** Uma vaga PJ que paga um pouco mais pode render menos no fim do ano.
> - **A convenção coletiva pode mudar detalhes**, como adicionais maiores e outra forma de compensar horas. Procure a da sua categoria.
> - **O cálculo desta nota é simplificado.** Não inclui descontos nem o reflexo das horas extras no descanso semanal.

> [!warning] Conferir atualização
> Texto conferido em 23/12/2026 nas leis publicadas pelo Planalto. O novo salário mínimo, a licença-paternidade de 10 dias e a jornada de 40 horas têm datas próprias; confira antes de usar os números. Esta nota é material de estudo e não substitui um advogado, o sindicato ou o Ministério do Trabalho.

## Pratique

- [ ] Troque o divisor por 200 e descubra quanto Ana vai receber por 10 horas extras em 2028, com o mesmo salário.
- [ ] Acrescente ao código o FGTS: 8% sobre o salário somado às horas extras.
- [ ] Uma vaga CLT paga R$ 3.000,00, e uma PJ paga R$ 3.300,00. Some 13º, um terço de férias e FGTS e compare o ano.

> [!success]- Soluções
> **1.** A hora normal vai a R$ 10,50 e a extra, a R$ 15,75. Total: **R$ 157,50**.
>
> **2.** Acrescente ao final do código:
>
> ```python
> fgts = (SALARIO + total) * 0.08
> print(f"FGTS:        R$ {fgts:.2f}")
> ```
>
> Com o divisor 210, o resultado é **R$ 180,00**.
>
> **3.** Sem contar os descontos dos dois lados:
>
> ```python
> clt = 3000 * 12 + 3000 + 3000 / 3
> clt += (3000 * 12 + 3000 + 3000 / 3) * 0.08
> pj = 3300 * 12
> print(f"CLT: R$ {clt:.2f}")
> print(f"PJ:  R$ {pj:.2f}")
> ```
>
> A vaga CLT rende **R$ 43.200,00** no ano, e a PJ, **R$ 39.600,00**. Além disso, o PJ que tira férias costuma ficar sem receber.

## Conexões

- **Contas em Python:** [[Linguagem Python]]
- **Decisões no código:** [[Condicionais com Python]]
- **Trabalho por projeto com IA:** [[Analista de IA]]

## Referências

- [CLT, Decreto-Lei nº 5.452/1943 (Planalto)](https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm)
- [Emenda Constitucional nº 141/2026](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc141.htm) e [Decreto nº 13.173/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D13173.htm), sobre a jornada e o divisor
- [Lei nº 15.371/2026, da licença-paternidade](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/L15371.htm)
- [Lei nº 12.506/2011, do aviso prévio](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12506.htm)
- [Escala 5x2: o que muda (Agência Brasil)](https://agenciabrasil.ebc.com.br/economia/noticia/2026-12/escala-5x2-veja-o-que-muda-partir-desta-quarta-feira) e [decisão do STF](https://agenciabrasil.ebc.com.br/justica/noticia/2026-12/stf-conclui-julgamento-sobre-escala-5x2-com-flexibilizacao-de-regra)
