---
title: "Login com Django"
date: 2026-12-22
draft: false
tags:
  - python/django
  - seguranca
description: "Como proteger páginas com login, logout e permissões usando a autenticação que já vem no Django."
---

> [!abstract] Resumo
> Hoje qualquer visitante vê os clientes do mini-banco. Nesta nota exigimos **login** para ver a lista e **permissão** para cadastrar, usando a autenticação pronta do Django, sem escrever a view de login.

## Duas perguntas diferentes

| | Pergunta | Se a resposta for não |
| --- | --- | --- |
| **Autenticação** | Quem é você? | vai para a página de login |
| **Autorização** | Você pode fazer isso? | recebe o erro **403** |

## 1. Ligue as páginas de login e logout

Em `config/urls.py`:

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("contas/", include("django.contrib.auth.urls")),
    path("clientes/", include("clientes.urls")),
]
```

Em `config/settings.py`, diga para onde ir:

```python
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "clientes:lista"
LOGOUT_REDIRECT_URL = "login"
```

## 2. Crie o formulário

O Django já tem a lógica, mas não o HTML. Crie `clientes/templates/registration/login.html` (o nome da pasta é obrigatório):

```html
{% extends "clientes/base.html" %}

{% block titulo %}Entrar{% endblock %}

{% block conteudo %}
  <h1>Entrar</h1>
  <form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <input type="hidden" name="next" value="{{ next }}">
    <button>Entrar</button>
  </form>
{% endblock %}
```

O campo `next` guarda a página que a pessoa tentou abrir, para voltar a ela depois do login.

## 3. Proteja as views

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import redirect, render

from .forms import ClienteForm
from .models import Cliente


@login_required
def lista(request):
    return render(request, "clientes/lista.html", {"clientes": Cliente.objects.all()})


@login_required
@permission_required("clientes.add_cliente", raise_exception=True)
def novo(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("clientes:lista")
    else:
        form = ClienteForm()
    return render(request, "clientes/novo.html", {"form": form})
```

## 4. Ajuste o menu

```html
<nav>
  {% if user.is_authenticated %}
    <a href="{% url 'clientes:lista' %}">Clientes</a>
    {% if perms.clientes.add_cliente %}
      <a href="{% url 'clientes:novo' %}">Novo cliente</a>
    {% endif %}
    <form method="post" action="{% url 'logout' %}">
      {% csrf_token %}
      <button>Sair ({{ user.username }})</button>
    </form>
  {% else %}
    <a href="{% url 'login' %}">Entrar</a>
  {% endif %}
</nav>
```

> [!question] Preveja antes de rodar
> A usuária `ana` fez login, mas não tem a permissão de cadastrar. O que acontece se ela digitar `/clientes/novo/` no navegador?

> [!success]- Resposta
> Recebe **403**. O link some do menu, mas quem protege a página é o decorador na view. Esconder o botão é conforto; a segurança fica no servidor.

## 5. Crie os usuários

Entre em `/admin/` com o superusuário, abra **Usuários** e crie a `ana`. Para liberar o cadastro, marque nela a permissão de adicionar cliente. Com muitos usuários, crie um **grupo** "Gerentes" com essa permissão e coloque as pessoas nele.

## Confira com testes

Estes testes substituem os do [[Sistema de Cadastro com Django|cadastro]], que agora esbarram no login:

```python
from django.contrib.auth.models import Permission, User
from django.test import TestCase


class LoginTest(TestCase):
    def setUp(self):
        self.ana = User.objects.create_user("ana", password="senha-de-teste")

    def entrar(self, **extra):
        dados = {"username": "ana", "password": "senha-de-teste", **extra}
        return self.client.post("/contas/login/", dados)

    def test_visitante_vai_para_o_login(self):
        resposta = self.client.get("/clientes/")
        self.assertRedirects(resposta, "/contas/login/?next=/clientes/")

    def test_login_abre_a_lista(self):
        self.assertRedirects(self.entrar(), "/clientes/")

    def test_senha_errada_nao_entra(self):
        self.client.post("/contas/login/", {"username": "ana", "password": "errada"})
        self.assertEqual(self.client.get("/clientes/").status_code, 302)

    def test_next_de_outro_site_e_ignorado(self):
        self.assertRedirects(self.entrar(next="https://site-falso.example/"), "/clientes/")

    def test_sem_permissao_recebe_403(self):
        self.entrar()
        self.assertEqual(self.client.get("/clientes/novo/").status_code, 403)

    def test_com_permissao_cadastra(self):
        self.ana.user_permissions.add(Permission.objects.get(codename="add_cliente"))
        self.entrar()
        self.assertEqual(self.client.get("/clientes/novo/").status_code, 200)

    def test_sair_so_por_post(self):
        self.entrar()
        self.assertEqual(self.client.get("/contas/logout/").status_code, 405)
        self.assertRedirects(self.client.post("/contas/logout/"), "/contas/login/")
```

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Logout por link não funciona mais.** Desde o Django 5, sair exige `POST`; um `<a href>` recebe o erro **405**. Por isso o menu usa um formulário.
> - **Esquecer o `LOGIN_URL`.** Sem ele, o Django envia o visitante para `/accounts/login/`, que não existe no nosso projeto.
> - **Escrever a própria view de login e usar `redirect(request.POST["next"])`.** Alguém pode mandar um link que leva a vítima para um site falso depois do login. A view pronta do Django recusa endereços de fora, como mostra o teste.
> - **Nunca grave senha em texto.** `create_user` guarda um *hash*. `User(password="...")` não faz isso, e o login falha.
> - **Usuário com campos próprios (CPF, telefone)?** Decida antes da primeira migração. A documentação recomenda criar um *custom user model* logo no início, porque trocar depois é trabalhoso.

## Pratique

- [ ] Crie o grupo "Gerentes" e teste com dois usuários.
- [ ] Mostre "Olá, ana" no alto da lista.
- [ ] Crie uma página de cadastro de usuário com `UserCreationForm`.

> [!success]- Dica para o cadastro de usuário
> ```python
> from django.contrib.auth.forms import UserCreationForm
>
> form = UserCreationForm(request.POST or None)
> if form.is_valid():
>     form.save()
>     return redirect("login")
> ```

## Conexões

- **Anterior:** [[Templates e arquivos estaticos no Django]] · **Próxima:** [[Votacao com Django]]
- **O mesmo assunto em uma API:** [[Autenticacao e autorizacao com Flask]]

## Referências

- [Autenticação de usuários no Django](https://docs.djangoproject.com/pt-br/stable/topics/auth/default/)
