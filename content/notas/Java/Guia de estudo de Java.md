---
title: "Guia de estudo de Java: por onde começar"
date: 2021-05-15
draft: false
tags:
  - java
  - estudos/roteiro
description: "Como instalar o Java, rodar o primeiro programa e escolher um curso ou livro gratuito, em português ou inglês, com links conferidos."
migrado_de: aulas/_posts/2021-05-15-guia-de-estudo-da-linguagem-java.md
Parent: "[[Conceito de logica de programacao]]"
Friend: "[[Roteiro de aprendizagem em Python]]"
Challenger: "[[Linguagem Python]]"
Child: "[[Strings em Java]]"
---

> [!abstract] Resumo
> Instalamos o Java, rodamos o primeiro programa e escolhemos **um** material para seguir até o fim. Todos os links foram conferidos em 28/12/2026.

## Seu primeiro programa

**1. Instale o JDK**, o kit que compila e roda programas em Java. No Windows, abra o terminal e digite:

```powershell
winget install EclipseAdoptium.Temurin.25.JDK
```

Em outros sistemas, baixe no [Adoptium](https://adoptium.net/). Feche o terminal, abra de novo e confira com `java -version`.

**2. Crie o arquivo `Conta.java`:**

```java
public class Conta {
    public static void main(String[] args) {
        double saldo = 100.0;
        saldo = saldo + 50;
        System.out.println("Saldo: " + saldo);
    }
}
```

**3. Rode**, na mesma pasta:

```powershell
java Conta.java
```

> [!question] Preveja antes de rodar
> O que aparece na tela? E se trocarmos `double` por `int` na terceira linha?

> [!success]- Resposta
> Aparece `Saldo: 150.0`. Com `int`, o programa **nem começa**: o Java avisa `incompatible types: possible lossy conversion from double to int`, porque um inteiro não guarda as casas decimais.

> [!info] Tipagem estática
> Em Java, dizemos o tipo de cada variável, e o compilador confere tudo **antes** de rodar. Dá mais trabalho no começo, mas muitos erros aparecem cedo.

## A ordem dos assuntos

```mermaid
timeline TD
    title Do primeiro programa ao aplicativo
    section Base
        1. Sintaxe : Variáveis, condicionais e laços
        2. Textos e métodos : Strings e código em partes pequenas
    section Objetos
        3. Classes : Conta, cliente e banco viram objetos
        4. Coleções : Listas e mapas guardam muitos objetos
    section Aplicação
        5. Banco de dados : Os dados ficam salvos
        6. Projeto : Tela com Swing ou web com Spring
```

## Escolha um material

| Se você quer | Use | Idioma |
| --- | --- | --- |
| Curso completo com exercícios corrigidos | [Java Programming, da Universidade de Helsinque](https://java-programming.mooc.fi/) | inglês |
| Consultar um comando rápido | [Java na W3Schools](https://www.w3schools.com/java/) | inglês |
| Livro gratuito, do zero | [Introduction to Programming Using Java](https://math.hws.edu/javanotes/) | inglês |
| Só exercícios, com mentoria | [Trilha de Java no Exercism](https://exercism.org/tracks/java) | inglês |
| Videoaulas de orientação a objetos | [POO com Java no VS Code](https://www.youtube.com/watch?v=kJBUCUsDU0c&list=PL0YuSuacUEWtnWE0zVGKw3qDcEJEpNeZb&index=13), do Ricardo Maroquio | português |
| Tirar dúvidas | [GUJ](https://www.guj.com.br/), fórum de programação | português |

Se o inglês atrapalhar, use a tradução do navegador e deixe o código no original.

> [!tip]- Preparar o VS Code
> Instale o [Extension Pack for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-pack) e siga o [tutorial oficial](https://code.visualstudio.com/docs/java/java-tutorial). Abra a **pasta** do projeto, e não só o arquivo: sem ela, a extensão pode não funcionar direito.

> [!tip]- Programas com janelas
> O **Swing** já vem no JDK e ainda serve para aprender eventos e telas:
> - [Tutorial de Swing da ZetCode](https://zetcode.com/javaswing/)
> - [Tutorial oficial de Swing](https://docs.oracle.com/javase/tutorial/uiswing/), escrito para o Java 8
> - [Primeira tela no NetBeans](https://netbeans.apache.org/tutorial/main/kb/docs/java/quickstart-gui/)

> [!tip]- Documentação oficial
> - [dev.java/learn](https://dev.java/learn/): os tutoriais atuais
> - [Documentação do Java 25](https://docs.oracle.com/en/java/javase/25/): a referência completa

## Armadilhas

> [!warning] Cuidado
> - **Versão errada.** Prefira uma versão **LTS**, com suporte longo. Em dezembro de 2026, a mais recente é a **25**. A 27 é mais nova, mas perde o suporte em março de 2027.
> - **Material antigo.** Se ele ensina *applets*, foi escrito para outro Java. O básico vale; a parte de telas e web, não.
> - **Colecionar links.** Escolha um curso e termine as primeiras partes antes de abrir outro.
> - **Java não é JavaScript.** São linguagens diferentes, apesar do nome.

## Pratique

- [ ] Faça o programa subtrair um saque de R$ 30,00 e mostrar o novo saldo.
- [ ] Apague um ponto e vírgula, rode e leia a mensagem: em que linha está o erro?
- [ ] Escolha um material da tabela e marque na agenda as três primeiras sessões.

> [!success]- Solução do saque
> Antes do `println`, acrescente `saldo = saldo - 30;`. O resultado é `Saldo: 120.0`.

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **para aprender Java, um material terminado vale mais que dez links guardados.**

- ⬆️ **De onde vem:** [[Conceito de logica de programacao|Conceito de lógica de programação]], a base que vale para qualquer linguagem
- ⬅️ **Parecido:** [[Roteiro de aprendizagem em Python]], o mesmo tipo de percurso em outra linguagem
- ➡️ **Contesta:** [[Linguagem Python]], que defende começar por uma sintaxe mais simples que a do Java
- ⬇️ **Leva a:** [[Strings em Java]], o segundo passo da linha do tempo
