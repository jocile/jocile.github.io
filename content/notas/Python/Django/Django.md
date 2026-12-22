---
title: "Django: primeiros passos"
date: 2026-12-22
draft: false
tags:
  - python/django
  - web
description: "Como criar um projeto Django, entender o caminho de uma requisição e colocar a primeira página no ar."
---

> [!abstract] Resumo
> **Django** é um framework web em Python que já traz banco de dados, formulários, login e painel administrativo. Nesta nota criamos o projeto do **mini-banco**, colocamos duas páginas no ar e entendemos o caminho entre a URL e a resposta.

**A série completa**, uma etapa por nota:

1. Primeiros passos (esta nota)
2. [[Sistema de Cadastro com Django|Cadastro de clientes]]
3. [[Templates e arquivos estaticos no Django|Templates e estilo]]
4. [[Login com Django|Login e permissões]]
5. [[Votacao com Django|Projeto: votação]]

## Coloque a primeira página no ar

Abra o terminal em uma pasta vazia chamada `minibanco`:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install django
django-admin startproject config .
python manage.py startapp clientes
```

> [!info] O ponto no final importa
> Em `startproject config .`, o ponto cria o projeto **na pasta atual**. Sem ele, o Django cria uma pasta dentro da outra.

Escreva as funções que respondem às páginas em `clientes/views.py`:

```python
from django.http import HttpResponse


def inicio(request):
    return HttpResponse("Bem-vindo ao mini-banco!")


def rendimento(request, valor):
    total = valor * 1.01
    return HttpResponse(f"R$ {valor} viram R$ {total:.2f} em um mês a 1%.")
```

Ligue cada endereço à sua função em `config/urls.py`:

```python
from django.contrib import admin
from django.urls import path

from clientes import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.inicio, name="inicio"),
    path("rendimento/<int:valor>/", views.rendimento, name="rendimento"),
]
```

Rode o servidor e abra <http://127.0.0.1:8000/>:

```powershell
python manage.py runserver
```

O terminal avisa que há migrações pendentes. Não é erro: cuidamos delas na próxima nota. Para parar o servidor, use `CTRL + C`.

> [!question] Preveja antes de abrir
> O que aparece em cada endereço?
>
> 1. `/rendimento/100/`
> 2. `/rendimento/abc/`

> [!success]- Resposta
> 1. `R$ 100 viram R$ 101.00 em um mês a 1%.`
> 2. Página de erro **404**. O trecho `<int:valor>` só aceita números inteiros, então nenhuma rota combina com `abc` e a função nem chega a ser chamada.

## O que cada arquivo faz

| Arquivo | Papel |
| --- | --- |
| `manage.py` | executa os comandos do projeto (`runserver`, `migrate`, `test`) |
| `config/settings.py` | configurações: apps instalados, banco de dados, idioma |
| `config/urls.py` | lista de endereços do site |
| `clientes/views.py` | funções que recebem a requisição e devolvem a resposta |
| `clientes/models.py` | tabelas do banco de dados, escritas como classes |

**Projeto** é o site inteiro. **App** é uma parte dele com uma responsabilidade, como `clientes`. Um projeto pode ter vários apps.

Aproveite para deixar o projeto em português, em `config/settings.py`:

```python
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
```

## O caminho de uma requisição

> [!info] MVT
> O Django organiza o código em **Model** (dados), **View** (lógica) e **Template** (HTML). Quem conhece o padrão MVC pode estranhar o nome: a *view* do Django faz o papel do *controller*.

```mermaid
flowchart LR
    N[Navegador] -->|pede a URL| U[urls.py]
    U -->|escolhe a função| V[View]
    V <-->|busca e grava| M[(Model)]
    V <-->|monta o HTML| T[Template]
    V -->|resposta| N
```

Nossas duas páginas usam só `urls.py` e *view*. O *model* entra em [[Sistema de Cadastro com Django]], e o *template*, na mesma nota e em [[Templates e arquivos estaticos no Django]].

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **`ModuleNotFoundError: No module named 'django'`**: quase sempre o ambiente virtual não está ativo.
> - **`runserver` é só para desenvolvimento.** Ele não foi feito para receber visitantes de verdade.
> - **`DEBUG = True` mostra detalhes do código na página de erro.** Desligue antes de publicar.
> - **Nem todo projeto precisa de Django.** Para uma API pequena ou uma página só, [[WebApp com flask|Flask]] tem menos arquivos e menos regras. O Django compensa quando o projeto precisa de banco, login e painel.

## Pratique

- [ ] Crie a página `/sobre/` com uma frase sobre o mini-banco.
- [ ] Crie `/dobro/<int:numero>/`, que mostra o dobro do número.
- [ ] Mude `rendimento` para receber também a quantidade de meses: `/rendimento/100/12/`.

> [!success]- Uma solução para o rendimento com meses
> ```python
> # clientes/views.py
> def rendimento(request, valor, meses):
>     total = valor * 1.01**meses
>     return HttpResponse(f"R$ {valor} viram R$ {total:.2f} em {meses} meses.")
>
> # config/urls.py
> path("rendimento/<int:valor>/<int:meses>/", views.rendimento, name="rendimento"),
> ```
> Com 100 reais e 12 meses, o resultado é `R$ 112.68`.

## Conexões

- **Próxima nota:** [[Sistema de Cadastro com Django]]
- **Antes desta:** [[Ambientes virtuais com venv]] ou, se você usa Poetry, [[Ambientes virtuais com Poetry]] (troque o `pip install django` por `poetry add django`)
- **Alternativa menor:** [[WebApp com flask]]

## Referências

- [Tutorial oficial do Django](https://docs.djangoproject.com/pt-br/stable/intro/tutorial01/)
- [Django no MDN](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Extensions/Server-side/Django)
