---
title: "Projeto: sistema de votação com Django"
date: 2026-12-22
draft: false
tags:
  - python/django
  - atividade/projeto
description: "Projeto prático com Django: enquetes com opções, votos contados sem perda, página de resultado e testes."
---

> [!abstract] Resumo
> Neste projeto juntamos tudo o que vimos: dois models ligados, painel administrativo, formulário, redirecionamento e testes. O mini-banco ganha **enquetes** para ouvir os clientes.

## Planeje no papel

> [!todo] Em dupla, antes do código
> 1. Quais tabelas são necessárias? Onde fica o número de votos?
> 2. Quais páginas o usuário visita, do início ao resultado?
> 3. O que pode dar errado na hora de votar?

> [!success]- Uma resposta possível
> - **Tabelas:** `Enquete` (pergunta) e `Opcao` (texto, votos e a enquete a que pertence).
> - **Páginas:** lista → enquete → votar → resultado.
> - **Erros:** votar sem escolher, votar em uma enquete que não existe, enviar a opção de outra enquete, duas pessoas votando ao mesmo tempo.

## 1. App e models

```powershell
python manage.py startapp enquetes
```

Acrescente `"enquetes"` ao `INSTALLED_APPS` e escreva `enquetes/models.py`:

```python
from django.db import models


class Enquete(models.Model):
    pergunta = models.CharField(max_length=200)
    publicada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-publicada_em"]

    def __str__(self):
        return self.pergunta


class Opcao(models.Model):
    enquete = models.ForeignKey(Enquete, on_delete=models.CASCADE, related_name="opcoes")
    texto = models.CharField(max_length=100)
    votos = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "opção"
        verbose_name_plural = "opções"

    def __str__(self):
        return self.texto
```

A `ForeignKey` fica do lado "muitos": **uma** enquete tem **muitas** opções. Com `related_name="opcoes"`, escrevemos `enquete.opcoes.all()`. Já `on_delete=models.CASCADE` apaga as opções junto com a enquete.

```powershell
python manage.py makemigrations
python manage.py migrate
```

## 2. Cadastre as enquetes pelo painel

Em `enquetes/admin.py`, o `TabularInline` mostra as opções na mesma tela da pergunta:

```python
from django.contrib import admin

from .models import Enquete, Opcao


class OpcaoInline(admin.TabularInline):
    model = Opcao
    extra = 3
    readonly_fields = ["votos"]


@admin.register(Enquete)
class EnqueteAdmin(admin.ModelAdmin):
    inlines = [OpcaoInline]
    list_display = ["pergunta", "publicada_em"]
```

## 3. As views

```python
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Enquete


def lista(request):
    return render(request, "enquetes/lista.html", {"enquetes": Enquete.objects.all()[:5]})


def detalhe(request, enquete_id):
    enquete = get_object_or_404(Enquete, pk=enquete_id)
    return render(request, "enquetes/detalhe.html", {"enquete": enquete})


@require_POST
def votar(request, enquete_id):
    enquete = get_object_or_404(Enquete, pk=enquete_id)
    escolha = request.POST.get("opcao", "")
    votou = escolha.isdecimal() and enquete.opcoes.filter(pk=escolha).update(votos=F("votos") + 1)
    if not votou:
        contexto = {"enquete": enquete, "erro": "Escolha uma opção."}
        return render(request, "enquetes/detalhe.html", contexto)
    return redirect("enquetes:resultado", enquete_id=enquete.pk)


def resultado(request, enquete_id):
    enquete = get_object_or_404(Enquete, pk=enquete_id)
    return render(request, "enquetes/resultado.html", {"enquete": enquete})
```

> [!question] Preveja
> Por que não escrever `opcao.votos += 1` e depois `opcao.save()`, como aparece em muitos tutoriais?

> [!success]- Resposta
> Porque um voto pode sumir. Se duas pessoas votam juntas, as duas requisições leem `votos = 10`, as duas somam e as duas gravam `11`. Com `F("votos") + 1`, quem soma é o banco de dados, e o resultado é `12`.

O `filter` procura a opção **dentro** da enquete, então a opção de outra enquete não é aceita. O `update` devolve quantas linhas mudaram: zero significa que não houve voto.

## 4. Os endereços

`enquetes/urls.py`:

```python
from django.urls import path

from . import views

app_name = "enquetes"

urlpatterns = [
    path("", views.lista, name="lista"),
    path("<int:enquete_id>/", views.detalhe, name="detalhe"),
    path("<int:enquete_id>/votar/", views.votar, name="votar"),
    path("<int:enquete_id>/resultado/", views.resultado, name="resultado"),
]
```

E mais uma linha em `config/urls.py`:

```python
path("enquetes/", include("enquetes.urls")),
```

## 5. Os templates

Em `enquetes/templates/enquetes/`, os três herdam o layout que já existe.

`lista.html`:

```html
{% extends "clientes/base.html" %}

{% block conteudo %}
  <h1>Enquetes</h1>
  <ul>
    {% for enquete in enquetes %}
      <li><a href="{% url 'enquetes:detalhe' enquete.id %}">{{ enquete.pergunta }}</a></li>
    {% empty %}
      <li>Nenhuma enquete publicada.</li>
    {% endfor %}
  </ul>
{% endblock %}
```

`detalhe.html`:

```html
{% extends "clientes/base.html" %}

{% block conteudo %}
  <h1>{{ enquete.pergunta }}</h1>
  {% if erro %}<p role="alert">{{ erro }}</p>{% endif %}
  <form method="post" action="{% url 'enquetes:votar' enquete.id %}">
    {% csrf_token %}
    {% for opcao in enquete.opcoes.all %}
      <p>
        <label>
          <input type="radio" name="opcao" value="{{ opcao.id }}"> {{ opcao.texto }}
        </label>
      </p>
    {% endfor %}
    <button>Votar</button>
  </form>
{% endblock %}
```

`resultado.html`:

```html
{% extends "clientes/base.html" %}

{% block conteudo %}
  <h1>{{ enquete.pergunta }}</h1>
  <ul>
    {% for opcao in enquete.opcoes.all %}
      <li>{{ opcao.texto }}: {{ opcao.votos }} voto{{ opcao.votos|pluralize }}</li>
    {% endfor %}
  </ul>
  <a href="{% url 'enquetes:lista' %}">Voltar para as enquetes</a>
{% endblock %}
```

## 6. Prove que funciona

Cada erro previsto no papel vira um teste em `enquetes/tests.py`:

```python
from django.test import TestCase

from .models import Enquete


class VotacaoTest(TestCase):
    def setUp(self):
        self.enquete = Enquete.objects.create(pergunta="Qual linguagem estudar?")
        self.python = self.enquete.opcoes.create(texto="Python")
        self.java = self.enquete.opcoes.create(texto="Java")
        self.url = f"/enquetes/{self.enquete.id}/votar/"

    def test_voto_soma_e_redireciona(self):
        resposta = self.client.post(self.url, {"opcao": self.python.id})
        self.assertRedirects(resposta, f"/enquetes/{self.enquete.id}/resultado/")
        self.python.refresh_from_db()
        self.assertEqual(self.python.votos, 1)

    def test_sem_escolha_mostra_erro(self):
        self.assertContains(self.client.post(self.url), "Escolha uma opção.")

    def test_opcao_de_outra_enquete_nao_conta(self):
        outra = Enquete.objects.create(pergunta="Outra")
        intrusa = outra.opcoes.create(texto="Intrusa")
        self.assertContains(self.client.post(self.url, {"opcao": intrusa.id}), "Escolha uma opção.")
        intrusa.refresh_from_db()
        self.assertEqual(intrusa.votos, 0)

    def test_votar_por_get_nao_funciona(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)

    def test_enquete_inexistente(self):
        self.assertEqual(self.client.get("/enquetes/999/").status_code, 404)

    def test_paginas_abrem(self):
        self.assertContains(self.client.get("/enquetes/"), "Qual linguagem estudar?")
        self.assertContains(self.client.get(f"/enquetes/{self.enquete.id}/resultado/"), "Python: 0 votos")
```

```powershell
python manage.py test enquetes
```

## Armadilhas e contrapontos

> [!warning] Limites deste projeto
> - **A mesma pessoa pode votar várias vezes.** Guardar o voto no navegador não resolve, porque basta limpar os dados. Para valer, exija login e grave quem já votou.
> - **O resultado é público.** Em uma votação séria, mostrar a parcial pode influenciar quem ainda não votou.
> - **Não use em eleição de verdade.** Sigilo e auditoria exigem muito mais do que um contador.

## Metas

- [ ] **Básico:** os seis testes passam no seu computador.
- [ ] **Intermediário:** o resultado mostra a porcentagem de cada opção.
- [ ] **Avançado:** só quem fez [[Login com Django|login]] vota, e uma vez por enquete.

> [!success]- Dica para o voto único
> Crie um model `Voto` com `usuario` e `enquete` e deixe o banco impedir a repetição:
> ```python
> class Meta:
>     constraints = [
>         models.UniqueConstraint(fields=["usuario", "enquete"], name="um_voto_por_usuario")
>     ]
> ```

## Conexões

- **Anterior:** [[Login com Django]] · **Início da série:** [[Django]]
- **Relacionamento entre tabelas:** [[Conceitos de banco de dados relacionais com Python]]
- **Mais sobre testes:** [[Testes com mock]]

## Referências

- [Tutorial oficial do Django](https://docs.djangoproject.com/pt-br/stable/intro/tutorial01/), que inspirou este projeto
- [Expressões F](https://docs.djangoproject.com/pt-br/stable/ref/models/expressions/#f-expressions)
