---
title: "Desafios de PHP: do terminal ao formulário"
date: 2025-09-07
draft: false
tags:
  - php/exercicios
  - programacao/desafios
description: "Seis desafios curtos de PHP, do terminal ao formulário, para treinar condicionais, funções, listas e contas com dinheiro, com solução testada."
Parent: "[[Formularios]]"
Friend: "[[Desafios de JavaScript]]"
Child: "[[Formacao em PHP Experience]]"
---

> [!abstract] Resumo
> Seis problemas para treinar **condicionais**, **funções** e **listas** em PHP. Os dois primeiros resolvemos juntos: a inscrição de uma competição de natação, no terminal e no navegador. Os outros quatro são seus, com casos de teste e solução escondida.

Para rodar, salve o código em um arquivo e use `php arquivo.php` no terminal.

## 1. Em qual categoria o nadador compete? (resolvido)

De 6 a 12 anos, infantil. De 13 a 18, adolescente. Acima de 18, adulto.

```php
<?php
function categoria(int $idade): string
{
    if ($idade < 6) {
        return 'idade mínima: 6 anos';
    } elseif ($idade <= 12) {
        return 'infantil';
    } elseif ($idade <= 18) {
        return 'adolescente';
    } else {
        return 'adulto';
    }
}

foreach ([5, 12, 13, 18, 19] as $idade) {
    echo "$idade anos: " . categoria($idade) . "\n";
}
```

> [!question] Preveja antes de rodar
> O que sai para cada idade da lista? E se a condição `< 6` não existisse, o que sairia para 5 anos?

> [!success]- Resposta
> ```text
> 5 anos: idade mínima: 6 anos
> 12 anos: infantil
> 13 anos: adolescente
> 18 anos: adolescente
> 19 anos: adulto
> ```
> Sem a primeira condição, uma criança de 5 anos entraria como `infantil`, fora da regra.

> [!info] if e return
> - **`if/elseif`** testa as condições de cima para baixo e usa só a **primeira** verdadeira. Por isso `<= 18` não precisa repetir "e maior que 12".
> - **`return`** devolve o resultado, e quem chamou decide o que fazer. Uma função que usa `echo` só serve para mostrar na tela.

## 2. A mesma regra no navegador (resolvido)

A função não muda. Só trocamos a lista de idades por um formulário. Salve como `inscricao.php`:

```php
<?php
function categoria(int $idade): string
{
    if ($idade < 6) {
        return 'idade mínima: 6 anos';
    } elseif ($idade <= 12) {
        return 'infantil';
    } elseif ($idade <= 18) {
        return 'adolescente';
    } else {
        return 'adulto';
    }
}

$mensagem = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $nome = trim($_POST['nome'] ?? '');
    $idade = filter_var($_POST['idade'] ?? '', FILTER_VALIDATE_INT);

    if ($nome === '') {
        $mensagem = 'Informe o nome.';
    } elseif ($idade === false) {
        $mensagem = 'A idade precisa ser um número inteiro.';
    } else {
        $mensagem = "$nome: " . categoria($idade);
    }
}
?>
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Inscrição na natação</title>
</head>
<body>
  <h1>Inscrição na natação</h1>
  <form method="post">
    <label for="nome">Nome</label>
    <input id="nome" name="nome" required>
    <label for="idade">Idade</label>
    <input id="idade" name="idade" type="number" required>
    <button>Inscrever</button>
  </form>
  <p><?= htmlspecialchars($mensagem) ?></p>
</body>
</html>
```

Na pasta do arquivo, rode `php -S localhost:8000` e abra `http://localhost:8000/inscricao.php`.

> [!warning] Nunca confie no que vem do formulário
> - **Confira no servidor.** O `required` do HTML pode ser contornado; por isso o PHP valida de novo.
> - **Use `htmlspecialchars` ao mostrar.** Sem ele, quem digitar uma tag `<script>` no nome roda código na página.

## 3. Calculadora do caixa

Escreva `calcular($operacao, $x, $y)`, que **devolve** o resultado. Operação desconhecida e divisão por zero geram erro.

| Chamada | Resultado |
| --- | --- |
| `calcular('somar', 120, 30)` | `150` |
| `calcular('dividir', 90, 4)` | `22.5` |
| `calcular('dividir', 10, 0)` | erro: `Não dá para dividir por zero` |
| `calcular('pix', 1, 1)` | erro: `Operação desconhecida: pix` |

> [!success]- Solução
> ```php
> <?php
> function calcular(string $operacao, float $x, float $y): float
> {
>     if ($operacao === 'dividir' && $y == 0) {
>         throw new InvalidArgumentException('Não dá para dividir por zero');
>     }
>
>     return match ($operacao) {
>         'somar' => $x + $y,
>         'subtrair' => $x - $y,
>         'multiplicar' => $x * $y,
>         'dividir' => $x / $y,
>         default => throw new InvalidArgumentException("Operação desconhecida: $operacao"),
>     };
> }
>
> echo calcular('somar', 120, 30), "\n"; // 150
> ```
> O `match`, do PHP 8.0 em diante, compara `$operacao` com cada opção e devolve o valor dela. Uma sequência de `if/elseif` também resolve.

## 4. Há quanto tempo é cliente?

O mini-banco guarda o tempo de conta em dias. Mostre em anos, meses e dias, com ano de 365 dias e mês de 30.

| Dias | Resultado |
| ---: | --- |
| `500` | 1 ano, 4 meses e 15 dias |
| `45` | 0 ano, 1 mês e 15 dias |
| `730` | 2 anos, 0 mês e 0 dia |

> [!tip]- Dica
> `intdiv(500, 365)` dá os anos inteiros. `500 % 365` dá os dias que sobraram.

> [!success]- Solução
> ```php
> <?php
> function tempoDeConta(int $dias): string
> {
>     $anos = intdiv($dias, 365);
>     $resto = $dias % 365;
>     $meses = intdiv($resto, 30);
>     $dias = $resto % 30;
>
>     return "$anos ano(s), $meses mês(es) e $dias dia(s)";
> }
>
> echo tempoDeConta(500), "\n"; // 1 ano(s), 4 mês(es) e 15 dia(s)
> ```
> **Limite da regra:** com 364 dias, sai "12 meses e 4 dias". Para datas de verdade, use `DateTime`.

## 5. De onde é este telefone?

Receba o DDD e devolva a cidade: `85` Fortaleza, `88` Sobral, `86` Teresina, `98` São Luís. Outro número devolve `DDD não cadastrado`. **Não use `if`.**

> [!success]- Solução
> ```php
> <?php
> function cidadeDoDdd(string $ddd): string
> {
>     $cidades = [
>         '85' => 'Fortaleza',
>         '88' => 'Sobral',
>         '86' => 'Teresina',
>         '98' => 'São Luís',
>     ];
>
>     return $cidades[$ddd] ?? 'DDD não cadastrado';
> }
>
> echo cidadeDoDdd('88'), "\n"; // Sobral
> ```
> O `??` devolve o valor da direita quando a chave não existe. Cidade nova é uma linha na lista, não outro `if`. Cada DDD atende várias cidades; aqui ficou só a mais conhecida.

## 6. Menos cédulas e moedas

Separe um valor no **menor número** de cédulas e moedas: 100, 50, 20, 10, 5, 2, 1, 0,50, 0,25, 0,10, 0,05 e 0,01.

| Valor | Resultado |
| ---: | --- |
| `6.00` | 1 de 5 e 1 de 1 |
| `289.90` | 2 de 100, 1 de 50, 1 de 20, 1 de 10, 1 de 5, 2 de 2, 1 de 0,50, 1 de 0,25, 1 de 0,10 e 1 de 0,05 |

> [!question] Antes de programar
> Rode `var_dump((int) (289.90 * 100));`. O resultado é o que você esperava?

> [!success]- Solução
> Aparece `28989`: um centavo sumiu, porque o computador guarda `289.90` com uma pequena diferença e o `(int)` corta a sobra. O `round` corrige.
>
> ```php
> <?php
> function separar(float $valor): array
> {
>     $centavos = (int) round($valor * 100);
>     $quantidades = [];
>
>     foreach ([10000, 5000, 2000, 1000, 500, 200, 100, 50, 25, 10, 5, 1] as $peca) {
>         $quantidade = intdiv($centavos, $peca);
>
>         if ($quantidade > 0) {
>             $quantidades[number_format($peca / 100, 2, ',', '.')] = $quantidade;
>         }
>
>         $centavos %= $peca;
>     }
>
>     return $quantidades;
> }
>
> foreach (separar(289.90) as $peca => $quantidade) {
>     echo "$quantidade x R$ $peca\n";
> }
> ```

## Conexões

A ideia no centro da [[Bussola de ideias|bússola]]: **separe a regra da tela, e a mesma função serve ao terminal e ao formulário.**

- ⬆️ **De onde vem:** [[Formularios|Formulários HTML]], os campos que mandam os dados para o servidor
- ⬅️ **Parecido:** [[Desafios de JavaScript]], com o mesmo tipo de treino no navegador
- ⬇️ **Leva a:** [[Formacao em PHP Experience|Formação PHP Experience]], a trilha que segue para orientação a objetos e Laravel

## Referências

- [Expressão `match`](https://www.php.net/manual/pt_BR/control-structures.match.php), no manual do PHP
- [Função `filter_var`](https://www.php.net/manual/pt_BR/function.filter-var.php), no manual do PHP
- [Servidor web embutido](https://www.php.net/manual/pt_BR/features.commandline.webserver.php), só para desenvolvimento
- [Versões do PHP com suporte](https://www.php.net/supported-versions.php): confira antes de instalar
