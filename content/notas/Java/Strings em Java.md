---
title: "Strings em Java: comparar, buscar e formatar"
date: '2021-05-11'
draft: false
tags:
  - java
  - programacao/strings
description: "Como comparar, buscar, transformar e formatar textos em Java, com exemplos testados e os erros mais comuns de quem está começando."
migrado_de: aulas/_posts/2021-05-11-Manipulacao-de-strings-java.md
---

> [!abstract] Resumo
> Nesta nota aprendemos a **comparar**, **buscar**, **transformar** e **formatar** textos em Java. No final, você consegue ler uma linha como `ana souza;1250.5` e imprimir um extrato alinhado do mini-banco.

## Por que o login não funciona?

O cliente digitou o nome certo, mas o sistema não reconheceu. **Preveja antes de rodar:** o que cada linha imprime?

```java
String digitado = "  Ana Souza ";
String cadastrado = "ana souza";

System.out.println(digitado.equals(cadastrado));
System.out.println(digitado.trim().equalsIgnoreCase(cadastrado));
```

> [!success]- Resposta
> ```text
> false
> true
> ```
> O `equals()` compara o conteúdo exato: espaços e maiúsculas contam. Na segunda linha, `trim()` tira os espaços das pontas e `equalsIgnoreCase()` ignora a diferença entre maiúsculas e minúsculas.

> [!info] Definição
> **String** é o tipo que guarda texto em Java. Ela é **imutável**: nenhum método altera a string original, todos devolvem uma nova.

## Comparar

| Método | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `equals()` | compara o conteúdo | `"Ana".equals("ana")` | `false` |
| `equalsIgnoreCase()` | ignora maiúsculas e minúsculas | `"Ana".equalsIgnoreCase("ana")` | `true` |
| `compareTo()` | compara a ordem dos caracteres (Unicode) | `"Ana".compareTo("Bia")` | negativo: "Ana" vem antes |
| `compareToIgnoreCase()` | igual, sem diferenciar maiúsculas | `"ana".compareToIgnoreCase("Bia")` | negativo |

## Verificar e buscar

Nos exemplos, `curso` vale `"Programador de Sistemas"`.

| Método | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `contains()` | contém o trecho? | `curso.contains("Sistemas")` | `true` |
| `startsWith()` | começa com? | `curso.startsWith("Prog")` | `true` |
| `endsWith()` | termina com? | `curso.endsWith("s")` | `true` |
| `indexOf()` | primeira posição do trecho | `curso.indexOf("de")` | `12` |
| `lastIndexOf()` | última posição do trecho | `curso.lastIndexOf("s")` | `22` |
| `length()` | quantidade de caracteres | `curso.length()` | `23` |
| `isEmpty()` | tem tamanho zero? | `curso.isEmpty()` | `false` |
| `charAt()` | caractere na posição | `curso.charAt(0)` | `P` |
| `substring()` | parte do texto (o fim não entra) | `curso.substring(0, 11)` | `Programador` |

As posições começam em **0**. Quando `indexOf()` não encontra o trecho, devolve `-1`.

## Transformar

| Método | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `concat()` | junta textos (o mesmo que `+`) | `"mini".concat("-banco")` | `mini-banco` |
| `replace()` | troca um trecho por outro | `"8,5".replace(",", ".")` | `8.5` |
| `toLowerCase()` | tudo em minúsculas | `"ANA".toLowerCase()` | `ana` |
| `toUpperCase()` | tudo em maiúsculas | `"ana".toUpperCase()` | `ANA` |
| `trim()` | remove espaços das pontas | `" ana ".trim()` | `ana` |
| `split()` | divide em um array | `"Ana;8.5".split(";")` | `["Ana", "8.5"]` |
| `String.valueOf()` | converte outro tipo em texto | `String.valueOf(10)` | `"10"` |

## Montar textos com StringBuilder

Como a string é imutável, juntar textos dentro de um laço com `+` cria um objeto novo a cada volta. O **`StringBuilder`** é um texto que pode ser alterado:

```java
StringBuilder sb = new StringBuilder();
for (int i = 1; i <= 3; i++) {
    sb.append("Aluno ").append(i).append("; ");   // acrescenta no fim
}
sb.insert(0, "Turma: ");                           // insere na posição 0
System.out.println(sb.toString());                 // Turma: Aluno 1; Aluno 2; Aluno 3;
```

## Formatar

Agora juntamos tudo no extrato do mini-banco:

```java
import java.util.Locale;

public class Extrato {
    public static void main(String[] args) {
        Locale brasil = Locale.forLanguageTag("pt-BR");
        String linha = "  ana souza;1250.5 ";

        String[] partes = linha.trim().split(";");
        String nome = partes[0].toUpperCase();
        double saldo = Double.parseDouble(partes[1]);

        System.out.println(String.format(brasil, "%-12s R$ %,10.2f", nome, saldo));
    }
}
```

```text
ANA SOUZA    R$   1.250,50
```

- `%-12s`: texto em 12 espaços, alinhado à esquerda.
- `%,10.2f`: número em 10 espaços, com separador de milhar e 2 casas decimais.
- `String.format()` **devolve** o texto; `System.out.printf()` **imprime** direto.

### Especificadores

Os exemplos usam o inteiro `65`, menos os marcados.

| Especificador | Uso | Exemplo de saída |
| --- | --- | --- |
| `%d` | inteiro decimal (`%05d` completa com zeros) | `65` (`00065`) |
| `%s` | qualquer tipo, como texto | `65` |
| `%c` | caractere Unicode | `A` |
| `%x` | hexadecimal (`%#x` mostra o prefixo) | `41` (`0x41`) |
| `%o` | octal | `101` |
| `%f` | número real | `65,000000` para `65.0` em pt-BR |
| `%e` | notação científica | `6,500000e+01` para `65.0` em pt-BR |
| `%b` | o próprio valor, se for `boolean`; nos outros tipos, `true` se não for nulo | `true` |
| `%n` | quebra de linha | |

A lista completa (`%a`, `%g`, `%h`, `%t` para datas) está na [documentação do `Formatter`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Formatter.html).

## Armadilhas

> [!warning] Erros comuns
> - **Comparar com `==`**: ele verifica se é o mesmo objeto na memória, não o mesmo texto. Use `equals()`.
> - **Esquecer de guardar o resultado**: `nome.toUpperCase();` sozinho não muda nada. Escreva `nome = nome.toUpperCase();`.
> - **`split(".")` devolve um array vazio**: o `split()` recebe uma expressão regular, e o ponto significa "qualquer caractere". Use `split("\\.")`. Para vários espaços seguidos, `split("\\s+")`.
> - **`compareTo()` e maiúsculas**: `"ana"` vem **depois** de `"Bia"`, porque as minúsculas têm código maior. Para ordem alfabética, use `compareToIgnoreCase()`.
> - **`isEmpty()` com espaços**: `"   ".isEmpty()` é `false`. Desde o Java 11, `isBlank()` resolve.
>
> **Quando não usar `StringBuilder`:** para juntar dois ou três textos fora de um laço, o `+` é mais legível.

## Pratique

- [ ] Leia um e-mail e verifique se ele contém `@` e se termina com `.com` ou `.br`.
- [ ] Mostre só o primeiro nome de `"Maria Clara Lima"` usando `indexOf()` e `substring()`.
- [ ] Monte as iniciais de um nome completo (`maria clara lima` → `MCL`).

> [!success]- Solução das iniciais
> ```java
> String nome = "maria clara lima";
> StringBuilder iniciais = new StringBuilder();
> for (String parte : nome.trim().split("\\s+")) {
>     iniciais.append(parte.toUpperCase().charAt(0));
> }
> System.out.println(iniciais); // MCL
> ```

## Conexões

- [[Strings em Python]]: os mesmos problemas resolvidos em outra linguagem.
- [[Metodos de Strings em Python]]: compare os nomes dos métodos (`trim()` × `strip()`).
- [[Paradigmas-de-programacao]]: onde o Java entra entre as linguagens orientadas a objetos.

## Referências

- [Classe `String` na documentação da Oracle](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html)
- [Tutoriais de Java da Oracle](https://docs.oracle.com/javase/tutorial/)
- [Curso de Java do Ricardo Maroquio (YouTube)](https://www.youtube.com/watch?v=kJBUCUsDU0c&list=PL0YuSuacUEWtnWE0zVGKw3qDcEJEpNeZb&index=13)
