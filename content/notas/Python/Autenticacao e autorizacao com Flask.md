---
title: "Autenticação e autorização com Flask"
date: 2026-12-22
draft: false
tags:
  - python/flask
  - seguranca/api
description: "Como proteger uma API Flask com login, token JWT e um decorador que confere o papel do usuário."
---

> [!abstract] Resumo
> Nesta nota protegemos uma API do mini-banco: a pessoa faz **login**, recebe um **token** e só acessa o que o seu **papel** permite. No caminho, criamos um decorador próprio.

## Crachá e porta

Em um prédio, a recepção confere o documento e entrega um crachá: isso é **autenticação** (quem é você?). Depois, cada porta decide se aquele crachá pode entrar: isso é **autorização** (o que você pode fazer?). Na nossa API, o crachá é um **token JWT**.

## A API funcionando

```powershell
pip install flask flask-jwt-extended
```

A chave que assina os tokens fica fora do código, em uma [[variaveis de ambiente|variável de ambiente]]. Gere uma e guarde-a no terminal atual:

```powershell
$env:JWT_SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
```

Crie `app.py`:

```python
import os
from functools import wraps

from flask import Flask, request
from flask_jwt_extended import JWTManager, create_access_token, get_jwt_identity, jwt_required
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.environ["JWT_SECRET_KEY"]
JWTManager(app)

# Em um projeto real, os usuários ficam no banco de dados.
USUARIOS = {
    "ana": {"senha": generate_password_hash("senha-da-ana"), "papel": "gerente"},
    "bia": {"senha": generate_password_hash("senha-da-bia"), "papel": "cliente"},
}


def exige_papel(papel):
    def decorador(funcao):
        @wraps(funcao)
        @jwt_required()
        def verificar(*args, **kwargs):
            usuario = USUARIOS.get(get_jwt_identity())
            if usuario is None or usuario["papel"] != papel:
                return {"erro": "Você não tem permissão."}, 403
            return funcao(*args, **kwargs)

        return verificar

    return decorador


@app.post("/login")
def login():
    dados = request.get_json()
    usuario = USUARIOS.get(dados.get("usuario"))
    if usuario is None or not check_password_hash(usuario["senha"], dados.get("senha", "")):
        return {"erro": "Usuário ou senha inválidos."}, 401
    return {"token": create_access_token(identity=dados["usuario"])}


@app.get("/perfil")
@jwt_required()
def perfil():
    return {"usuario": get_jwt_identity()}


@app.get("/clientes")
@exige_papel("gerente")
def clientes():
    return {"clientes": sorted(USUARIOS)}
```

Rode com `flask run`.

> [!question] Preveja antes de rodar
> A `ana` é gerente, e a `bia` é cliente. Qual código cada situação devolve?
>
> 1. `GET /perfil` sem token
> 2. `GET /clientes` com o token da `bia`
> 3. `GET /clientes` com o token da `ana`

> [!success]- Resposta
> 1. **401**: a API não sabe quem está pedindo.
> 2. **403**: a API sabe que é a `bia`, mas ela não pode.
> 3. **200**: é gerente, pode ver.

## Experimente no Insomnia

1. Faça `POST /login` com o JSON `{"usuario": "ana", "senha": "senha-da-ana"}`.
2. Copie o `token` da resposta.
3. Em `GET /clientes`, escolha **Bearer Token** na aba de autenticação e cole o token.

Se ainda não conhece a ferramenta, veja [[Insomnia]].

## Como o decorador funciona

Sem ele, cada rota restrita repetiria o mesmo `if`. Com `@exige_papel("gerente")`, a regra fica em um lugar só:

1. `exige_papel` recebe o papel e devolve o decorador.
2. `@jwt_required()` barra quem não tem token válido.
3. `verificar` procura o usuário e compara o papel.
4. Se estiver certo, chama a função original.

O `@wraps(funcao)` preserva o nome da função. Sem ele, duas rotas decoradas teriam o mesmo nome, `verificar`, e o Flask recusaria a segunda. Se decoradores ainda são novidade, comece por [[Decoradores]].

## Confira com testes

```python
import os

import pytest

os.environ.setdefault("JWT_SECRET_KEY", "chave-usada-somente-nos-testes-1234567890")

from app import app


@pytest.fixture
def cliente():
    return app.test_client()


def cabecalho(cliente, usuario):
    resposta = cliente.post("/login", json={"usuario": usuario, "senha": f"senha-da-{usuario}"})
    return {"Authorization": f"Bearer {resposta.json['token']}"}


def test_senha_errada_recebe_401(cliente):
    assert cliente.post("/login", json={"usuario": "ana", "senha": "errada"}).status_code == 401


def test_sem_token_recebe_401(cliente):
    assert cliente.get("/perfil").status_code == 401


def test_com_token_ve_o_perfil(cliente):
    assert cliente.get("/perfil", headers=cabecalho(cliente, "bia")).json == {"usuario": "bia"}


def test_cliente_nao_lista_clientes(cliente):
    assert cliente.get("/clientes", headers=cabecalho(cliente, "bia")).status_code == 403


def test_gerente_lista_clientes(cliente):
    assert cliente.get("/clientes", headers=cabecalho(cliente, "ana")).status_code == 200
```

## Armadilhas e contrapontos

> [!warning] Cuidado
> - **JWT é assinado, não criptografado.** Qualquer pessoa com o token lê o conteúdo. Nunca coloque senha ou dado pessoal nele.
> - **Chave no código é chave vazada.** Quem tem a chave fabrica tokens de gerente. Não a envie para o GitHub.
> - **O token vale até expirar.** No Flask-JWT-Extended, o padrão são 15 minutos. Trocar a senha não cancela os tokens já entregues.
> - **Por que o papel não vai no token?** Porque, consultando a cada pedido, um gerente rebaixado perde o acesso na hora. O preço é uma consulta a mais.
> - **Use HTTPS.** Em HTTP comum, quem estiver na mesma rede pode copiar o token.
> - **Site com páginas HTML?** Uma sessão com cookie costuma ser mais simples do que JWT, como em [[Login com Django]].

## Pratique

- [ ] Crie a rota `/saldo`, que qualquer usuário logado pode ver.
- [ ] Faça `exige_papel` aceitar vários papéis: `@exige_papel("gerente", "auditor")`.
- [ ] Escreva um teste em que um token inventado é recusado.

> [!success]- Dica para vários papéis
> Troque a assinatura para `def exige_papel(*papeis):` e a comparação para `usuario["papel"] not in papeis`.

## Conexões

- **Base:** [[WebApp com flask]] · [[Decoradores]] · [[variaveis de ambiente|Variáveis de ambiente]]
- **Testes sem depender do banco:** [[Testes com mock]]

## Referências

- [Flask-JWT-Extended](https://flask-jwt-extended.readthedocs.io/)
- Estudo inicial a partir das aulas de autenticação em Flask da [DIO](https://www.youtube.com/watch?v=p4nn6SOUSXQ)
