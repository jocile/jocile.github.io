# Bússola de ideias

Modelo pronto, com as cores do site. Troque só os textos entre aspas; as regras de conteúdo estão na skill `bussola-ideias`.

```mermaid
block-beta
    columns 3
    space norte["DE ONDE VEM?<br><br>Ensinar muito em pouco tempo"] space
    oeste["O QUE APOIA?<br><br>Organiza conteúdo complexo"] ideia(["A aula expositiva funciona"]) leste["O QUE CONTESTA OU FALTA?<br><br>Pode limitar a participação"]
    space sul["AONDE LEVA?<br><br>Expor em blocos curtos, com perguntas"] space
    norte --> ideia
    ideia --> sul
    classDef centro fill:#e9ecef,stroke:#495057,color:#212529,stroke-width:3px
    classDef origem fill:#dbe7f3,stroke:#2b5d8a,color:#0f2a40,stroke-width:2px
    classDef apoio fill:#dcefdc,stroke:#3d7a45,color:#14331a,stroke-width:2px
    classDef contra fill:#f9dcdc,stroke:#a33a3a,color:#3f1010,stroke-width:2px
    classDef destino fill:#f6ead2,stroke:#a8742a,color:#3d2a0c,stroke-width:2px
    class ideia centro
    class norte origem
    class oeste apoio
    class leste contra
    class sul destino
```

- Até 7 palavras por lado, depois da pergunta: a coluna é estreita, e frase longa vira uma pilha de palavras.
- `<br><br>` só depois da pergunta. Quebra dentro da frase piora o resultado.
- Lado vazio: troque o bloco por `space` e apague a seta e a linha `class` dele.
- Wikilink não funciona no bloco: ponha os links em "Conexões".
