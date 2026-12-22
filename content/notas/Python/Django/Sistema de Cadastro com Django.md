---
title: "Sistema de cadastro com Django"
date: 2026-12-22
draft: false
tags:
  - python/django
  - banco-de-dados
description: "Como criar um cadastro completo com Django: model, migrações, formulário validado, listagem e painel administrativo."
---

> [!abstract] Resumo
> Nesta nota o mini-banco passa a guardar clientes. Criamos a tabela com um **model**, um formulário que valida os dados, a página de listagem e o painel administrativo.

## O que vamos construir

O gerente abre `/clientes/novo/`, preenche nome, e-mail e saldo, clica em **Salvar** e volta para a lista com o cliente novo. Continue no projeto de [[Django|primeiros passos]].

Primeiro, registre o app em `config/settings.py`:

```python
INSTALLED_APPS = [
    "clientes",
    # ... os apps que já estavam aqui ...
]
```

## 1. A tabela: `clientes/models.py`

```python
from django.db import models


class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField("e-mail", unique=True)
    saldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome
```

Transforme a classe em tabela:

```powershell
python manage.py makemigrations
python manage.py migrate
```

> [!info] Migração
> `makemigrations` escreve um arquivo que descreve a mudança. `migrate` aplica a mudança no banco. Sempre que você alterar um model, repita os dois.

Para dinheiro usamos `DecimalField`, e não `FloatField`, porque `float` guarda aproximações: em Python, `0.1 + 0.2` resulta em `0.30000000000000004`.

## 2. O formulário: `clientes/forms.py`

```python
from django import forms

from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nome", "email", "saldo"]

    def clean_saldo(self):
        saldo = self.cleaned_data["saldo"]
        if saldo < 0:
            raise forms.ValidationError("O saldo inicial não pode ser negativo.")
        return saldo
```

O `ModelForm` lê o model e já valida o tamanho do nome, o formato do e-mail e se ele é repetido. Nós só acrescentamos a regra que é do banco: saldo inicial não pode ser negativo.

## 3. As páginas: `clientes/views.py`

```python
from django.shortcuts import redirect, render

from .forms import ClienteForm
from .models import Cliente


def lista(request):
    return render(request, "clientes/lista.html", {"clientes": Cliente.objects.all()})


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

> [!question] Preveja antes de rodar
> Se alguém digitar no navegador `/clientes/novo/?nome=Ana&email=ana@example.com&saldo=10`, um cliente é gravado?

> [!success]- Resposta
> Não. Digitar um endereço faz uma requisição **GET**, e a função só grava quando o método é **POST**. Essa separação evita que um simples link altere o banco.

## 4. Os endereços

Crie `clientes/urls.py`:

```python
from django.urls import path

from . import views

app_name = "clientes"

urlpatterns = [
    path("", views.lista, name="lista"),
    path("novo/", views.novo, name="novo"),
]
```

E inclua esse arquivo em `config/urls.py`, no lugar das rotas da nota anterior:

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("clientes/", include("clientes.urls")),
]
```

## 5. Os templates

Crie as pastas `clientes/templates/clientes/`. O nome do app se repete de propósito: evita confusão quando dois apps têm um `lista.html`.

`lista.html`:

```html
<h1>Clientes</h1>
<ul>
  {% for cliente in clientes %}
    <li>{{ cliente.nome }}: R$ {{ cliente.saldo }}</li>
  {% empty %}
    <li>Nenhum cliente cadastrado.</li>
  {% endfor %}
</ul>
<a href="{% url 'clientes:novo' %}">Novo cliente</a>
```

`novo.html`:

```html
<h1>Novo cliente</h1>
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button>Salvar</button>
</form>
```

Rode `python manage.py runserver` e abra <http://127.0.0.1:8000/clientes/>. Aqui o HTML é o mínimo para funcionar; ele ganha menu e estilo em [[Templates e arquivos estaticos no Django]].

## 6. O painel administrativo de graça

Em `clientes/admin.py`:

```python
from django.contrib import admin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ["nome", "email", "saldo", "criado_em"]
    search_fields = ["nome", "email"]
```

Crie o seu usuário e abra <http://127.0.0.1:8000/admin/>:

```powershell
python manage.py createsuperuser
```

Você já pode buscar, editar e excluir clientes sem escrever nenhuma página.

## Confira com testes

Coloque em `clientes/tests.py` e rode `python manage.py test`:

```python
from django.test import Client, TestCase

from .models import Cliente


class CadastroTest(TestCase):
    dados = {"nome": "Ana Souza", "email": "ana@example.com", "saldo": "1250.50"}

    def test_lista_vazia(self):
        self.assertContains(self.client.get("/clientes/"), "Nenhum cliente cadastrado.")

    def test_cadastra_e_redireciona(self):
        resposta = self.client.post("/clientes/novo/", self.dados)
        self.assertRedirects(resposta, "/clientes/")
        self.assertContains(self.client.get("/clientes/"), "Ana Souza")

    def test_get_nao_grava(self):
        self.client.get("/clientes/novo/", self.dados)
        self.assertEqual(Cliente.objects.count(), 0)

    def test_saldo_negativo_e_recusado(self):
        resposta = self.client.post("/clientes/novo/", {**self.dados, "saldo": "-1"})
        self.assertContains(resposta, "O saldo inicial não pode ser negativo.")
        self.assertEqual(Cliente.objects.count(), 0)

    def test_email_repetido_e_recusado(self):
        self.client.post("/clientes/novo/", self.dados)
        self.client.post("/clientes/novo/", self.dados)
        self.assertEqual(Cliente.objects.count(), 1)

```

O banco usado nos testes é temporário: seus clientes de verdade não são tocados.

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **Gravar sem conferir o método.** Uma view que salva sempre cria um registro vazio, ou dá erro, a cada visita.
> - **Usar `request.POST.get("saldo")` direto no model.** O valor chega como texto e sem validação. Deixe o formulário conferir e use `form.save()`.
> - **Esquecer o `{% csrf_token %}`.** O Django responde **403**. O token impede que outro site envie o formulário no lugar do usuário.
> - **Esquecer o `redirect` depois de salvar.** Se a pessoa atualizar a página, o navegador reenvia o formulário.
> - **O painel `/admin/` é para a equipe**, não para o cliente final. Para ele, crie páginas próprias.

## Pratique

- [ ] Acrescente o campo `telefone` ao model, gere a migração e mostre-o na lista.
- [ ] Recuse nomes com menos de 3 letras.
- [ ] Crie `/clientes/<int:cliente_id>/editar/`.

> [!success]- Dica para a edição
> A mesma `ClienteForm` serve para editar. Basta informar qual registro está sendo alterado:
> ```python
> cliente = get_object_or_404(Cliente, pk=cliente_id)
> form = ClienteForm(request.POST or None, instance=cliente)
> ```
> Importe `get_object_or_404` de `django.shortcuts`.

## Conexões

- **Anterior:** [[Django]] · **Próxima:** [[Templates e arquivos estaticos no Django]]
- **Por baixo do model:** [[Python com SQLite]] e [[Python SQLAlchemy com banco de dados]]
- **Testes:** [[Testes automatizados]]

## Referências

- [Trabalhando com formulários](https://docs.djangoproject.com/pt-br/stable/topics/forms/)
- [Tutorial oficial, parte 2: models e admin](https://docs.djangoproject.com/pt-br/stable/intro/tutorial02/)
