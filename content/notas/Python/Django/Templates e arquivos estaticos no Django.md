---
title: "Templates e arquivos estáticos no Django"
date: 2026-12-22
draft: false
tags:
  - python/django
  - web/html
description: "Como mostrar dados no HTML, reaproveitar o layout com extends e include e servir CSS e imagens no Django."
---

> [!abstract] Resumo
> **Template** é um HTML com espaços para os dados. Nesta nota damos ao mini-banco um layout único, um menu reaproveitado, valores formatados em reais e um arquivo CSS.

## O problema: HTML repetido

As páginas `lista.html` e `novo.html` do [[Sistema de Cadastro com Django|cadastro]] não têm menu nem estilo. Copiar o mesmo cabeçalho em cada arquivo funciona com duas páginas; com vinte, qualquer mudança vira vinte edições. A solução é um **template base**.

## 1. O layout: `clientes/templates/clientes/base.html`

```html
{% load static %}
<!doctype html>
<html lang="pt-br">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{% block titulo %}Mini-banco{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'clientes/estilo.css' %}">
  </head>
  <body>
    {% include "clientes/_menu.html" %}
    <main>
      {% block conteudo %}{% endblock %}
    </main>
  </body>
</html>
```

Os `{% block %}` são os espaços que cada página preenche. O menu fica em um arquivo próprio, `_menu.html`:

```html
<nav>
  <a href="{% url 'clientes:lista' %}">Clientes</a>
  <a href="{% url 'clientes:novo' %}">Novo cliente</a>
</nav>
```

## 2. As páginas só com o que muda

`lista.html`:

```html
{% extends "clientes/base.html" %}

{% block titulo %}Clientes{% endblock %}

{% block conteudo %}
  <h1>Clientes ({{ clientes|length }})</h1>
  <ul>
    {% for cliente in clientes %}
      <li {% if cliente.saldo == 0 %}class="zerado"{% endif %}>
        {{ cliente.nome|title }}: R$ {{ cliente.saldo|floatformat:"2g" }}
        <small>desde {{ cliente.criado_em|date:"d/m/Y" }}</small>
      </li>
    {% empty %}
      <li>Nenhum cliente cadastrado.</li>
    {% endfor %}
  </ul>
{% endblock %}
```

`novo.html`:

```html
{% extends "clientes/base.html" %}

{% block titulo %}Novo cliente{% endblock %}

{% block conteudo %}
  <h1>Novo cliente</h1>
  <form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button>Salvar</button>
  </form>
{% endblock %}
```

> [!question] Preveja antes de rodar
> O cliente foi cadastrado como `ana souza`, com saldo `1250.5`. O que aparece na lista?

> [!success]- Resposta
> `Ana Souza: R$ 1.250,50`. O filtro `title` ajusta as maiúsculas, e `floatformat:"2g"` mostra duas casas com separador de milhar. A vírgula decimal vem do `LANGUAGE_CODE = "pt-br"`.

## 3. O estilo: `clientes/static/clientes/estilo.css`

```css
body { font-family: sans-serif; margin: 0 auto; max-width: 40rem; padding: 1rem; }
nav { background: #1f4e79; padding: 0.75rem; }
nav a { color: white; margin-right: 1rem; }
.zerado { color: #8a1c1c; }
```

Pare o servidor e rode de novo: o Django só percebe uma pasta `static` nova quando reinicia.

## Consulta rápida

| Para | Escreva |
| --- | --- |
| mostrar uma variável | `{{ cliente.nome }}` |
| formatar | `{{ cliente.criado_em\|date:"d/m/Y" }}` |
| decidir | `{% if cliente.saldo == 0 %}` … `{% else %}` … `{% endif %}` |
| repetir | `{% for cliente in clientes %}` … `{% empty %}` … `{% endfor %}` |
| criar um link | `{% url 'clientes:novo' %}` |
| herdar o layout | `{% extends "clientes/base.html" %}` |
| inserir um pedaço | `{% include "clientes/_menu.html" %}` |
| apontar para CSS ou imagem | `{% load static %}` e `{% static 'clientes/estilo.css' %}` |

> [!info] De onde vêm as variáveis?
> Do dicionário que a view passa para o `render`, chamado de **contexto**. Em `render(request, "clientes/lista.html", {"clientes": ...})`, o template enxerga `clientes`.

**`extends` ou `include`?** Use `extends` quando a página **é** uma versão do layout. Use `include` quando a página **contém** um pedaço que aparece em outros lugares.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **`{% extends %}` precisa ser a primeira tag do arquivo.**
> - **Variável com nome errado não dá erro**: aparece vazia. Se um valor sumiu, confira a chave do contexto.
> - **`{% load static %}` não é herdado.** Cada arquivo que usa `{% static %}` precisa do seu.
> - **Evite o filtro `safe` em texto digitado por usuários.** O Django troca `<` por `&lt;` para impedir que alguém injete código na página; `safe` desliga essa proteção.
> - **Dentro do CSS não existe `{% static %}`.** Use caminho relativo, como `url("imagens/fundo.png")`.
> - **Em produção, o Django não entrega CSS sozinho.** Defina `STATIC_ROOT`, rode `python manage.py collectstatic` e configure o servidor para usar essa pasta.

## Pratique

- [ ] Acrescente um rodapé ao `base.html` com `{% block rodape %}`.
- [ ] Coloque um logotipo em `clientes/static/clientes/imagens/` e mostre-o no menu.
- [ ] Mostre "cliente novo" ao lado de quem tem saldo zero.

## Conexões

- **Anterior:** [[Sistema de Cadastro com Django]] · **Próxima:** [[Login com Django]]
- **A mesma ideia em outro framework:** [[Templates no Bottle]]

## Referências

- [Linguagem de templates do Django](https://docs.djangoproject.com/pt-br/stable/ref/templates/language/)
- [Tags e filtros disponíveis](https://docs.djangoproject.com/pt-br/stable/ref/templates/builtins/)
- [Arquivos estáticos](https://docs.djangoproject.com/pt-br/stable/howto/static-files/)
