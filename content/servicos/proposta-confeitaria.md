---
title: "🧁 Exemplo de proposta: confeitaria"
date: 2026-12-24
draft: false
description: "Exemplo de app para uma confeitaria de festas por encomenda, com uma conversa de WhatsApp que vira ficha, catálogo e painel de metas."
tags:
  - servicos
cssclasses:
  - venda
---

<header class="faixa abertura"><div class="miolo">
<h1>Tem uma encomenda escondida nesta conversa</h1>
<p>E em quantas outras do seu WhatsApp? O app para confeitarias guarda cada pedido em uma ficha, com data, cores e sinal.</p>
<input class="troca" type="checkbox" id="ver">
<div class="demo">
<ol class="chat" aria-label="Conversa fictícia entre a cliente Joana e a confeitaria">
<li>Oi! Vi teus doces na festa da Lari 😍</li>
<li class="eu">Oi, Joana! Que bom que gostou 💛</li>
<li>O Davi faz <mark style="--n:0">5 anos</mark> mês que vem, acredita?</li>
<li>Tu ainda faz aquela <mark style="--n:1">torre de suspiros</mark>?</li>
<li class="eu">Faço sim! É R$ 180</li>
<li class="audio"><span class="onda"></span> Áudio, 1:42</li>
<li>Pode ser <mark style="--n:4">azul e branco</mark>?</li>
<li class="eu">Pode! É pra que dia?</li>
<li><mark style="--n:5">Sábado, 23</mark>. Teu primo ainda conserta geladeira?</li>
<li class="eu">Conserta! Vou te passar o contato</li>
<li>Ah, e <mark style="--n:2">20 corações com laço</mark> e <mark style="--n:3">5 caixinhas de rosetas</mark></li>
<li class="eu">Fechado, dá R$ 340. O sinal é metade</li>
<li><mark style="--n:6">Fiz o Pix</mark> 🙏</li>
</ol>
<div class="lado">
<label class="botao" for="ver"><span class="b1">Mostrar a encomenda</span><span class="b2">Esconder de novo</span></label>
<section class="ficha">
<h2 style="font-size:1.5rem">Encomenda da Joana</h2>
<dl>
<div><dt>Festa</dt><dd style="--n:0"><span>5 anos do Davi</span></dd></div>
<div><dt>Torre de suspiros</dt><dd style="--n:1"><span>1</span></dd></div>
<div><dt>Corações com laço</dt><dd style="--n:2"><span>20</span></dd></div>
<div><dt>Caixinhas de rosetas</dt><dd style="--n:3"><span>5</span></dd></div>
<div><dt>Cores</dt><dd style="--n:4"><span>azul e branco</span></dd></div>
<div><dt>Entrega</dt><dd style="--n:5"><span>sábado, 23/01</span></dd></div>
<div><dt>Sinal pago</dt><dd style="--n:6"><span>R$ 170</span></dd></div>
<div><dt>Falta receber</dt><dd style="--n:7"><span>R$ 170</span></dd></div>
</dl>
</section>
<p class="nota">Você ou a funcionária registra o pedido, e ele não se perde mais entre as mensagens. Quer que ele venha do WhatsApp? Veja em <a href="#como-funciona-o-valor">como funciona o valor</a>.</p>
</div>
</div>
</div></header>
<section class="faixa"><div class="miolo percurso">

![[proposta-confeitaria-app.png|Tela da encomenda de R$ 340, em produção, com itens, cores da festa, sinal pago e o que falta receber]]

<div>
<h2>Do Pix à festa, todo mundo sabe o que falta</h2>
<ol class="dias">
<li><b>No pedido</b><div><h3>O app confere o prazo</h3><p>Suspiro pede três dias; biscoito, dois. Se estiver em cima da hora, ele avisa, e a decisão é sua.</p></div></li>
<li><b>No sinal</b><div><h3>A conta já vem feita</h3><p>Metade de R$ 340 são R$ 170. O que falta fica à vista até a entrega.</p></div></li>
<li><b>Até quinta, 21</b><div><h3>A produção tem data</h3><p>A tela mostra o próximo passo de cada encomenda.</p></div></li>
<li><b>Sábado, 23</b><div><h3>Entrega sem surpresa</h3><p>Antes de sair, você vê os itens, as cores e o que cobrar.</p></div></li>
</ol>
</div>
</div></section>
<section class="faixa equipe"><div class="miolo">
<div><h2>A equipe ajuda. A palavra final é da dona.</h2><p>Cada pessoa entra com o próprio acesso.</p></div>
<table>
<thead><tr><td></td><th scope="col">Dona</th><th scope="col">Funcionária</th></tr></thead>
<tbody>
<tr><th scope="row">Registrar encomenda</th><td>sim</td><td>sim</td></tr>
<tr><th scope="row">Marcar como pronta</th><td>sim</td><td>sim</td></tr>
<tr><th scope="row">Aceitar prazo curto</th><td>sim</td><td>não</td></tr>
<tr><th scope="row">Confirmar sem sinal</th><td>sim</td><td>não</td></tr>
</tbody>
</table>
</div></section>
<section class="faixa"><div class="miolo par">
<div><h2>O cliente escolhe. Você acompanha o mês.</h2><p>Comece pelas encomendas. O catálogo e o painel entram depois, quando fizerem falta.</p><p class="nota">Conversa, nomes e números são fictícios. As fotos e as regras são de uma confeiteira cliente, com autorização dela.</p></div>
<figure>

![[proposta-confeitaria-vitrine.webp|Catálogo com biscoito, caixinha de rosetas, torre de suspiros e pão de leite, com preços]]

<figcaption><b>Catálogo</b> com preço e antecedência de cada doce.</figcaption></figure>
<figure>

![[proposta-confeitaria-painel.png|Painel de janeiro com R$ 5.400 da meta de R$ 6.000, entregas no prazo e valores a receber]]

<figcaption><b>Painel</b> com a meta, os prazos e quem falta pagar.</figcaption></figure>
</div></section>
<section class="faixa valor"><div class="miolo">
<h2>Como funciona o valor</h2>
<div class="contas">
<div><h3>Implantação, uma vez</h3><p>Configuro as suas regras, cadastro os produtos e treino a equipe.</p></div>
<div><h3>Mensalidade</h3><p>Hospedagem, backup, correções e suporte. O período mínimo é de 3 meses.</p></div>
</div>
<details><summary>Vale a pena para a minha confeitaria?</summary><p>Vale quando as encomendas já se perdem nas conversas, ou quando mais de uma pessoa precisa saber delas. Com poucas por semana, uma planilha bem feita dá conta, e eu digo isso na primeira conversa.</p></details>
<details><summary>Dá para ligar o app ao WhatsApp?</summary><p>Dá, como segunda etapa, pela integração oficial da Meta. O app sugere a ficha a partir da conversa, e você confere antes de salvar. O valor entra no orçamento.</p></details>
<details><summary>O que combinamos antes de começar?</summary><ul><li>Qual é o sinal, e o que acontece se o cliente cancelar</li><li>Quantos dias pede cada tipo de doce</li><li>Quantas entregas cabem em um dia</li><li>O que a funcionária pode fazer</li></ul></details>
</div></section>
<section class="convite">

![[confeitaria-torre-de-suspiros.webp|Torre de suspiros azuis e brancos]]

<div><h2>Qual encomenda quase escapou este mês?</h2><p>Conte essa história no e-mail. A primeira conversa não tem custo nem compromisso.</p><a class="botao" href="mailto:contato@jocile.com?subject=Proposta%20de%20app%3A%20confeitaria&body=Ol%C3%A1%2C%20Jocile%21%0D%0A%0D%0AMinha%20confeitaria%20faz%3A%0D%0AEncomendas%20por%20semana%3A%0D%0AComo%20controlo%20as%20encomendas%20hoje%3A%0D%0AO%20que%20mais%20d%C3%A1%20trabalho%3A%0D%0A">Quero uma proposta assim</a></div>
</section>

<nav class="faixa saida" aria-label="Continue no site">

Quer os detalhes? Leia [[apps-sob-medida|como trabalho]] e [[App para confeitaria|como o app é feito]]. Seu negócio é outro? Veja [[servicos/index|os serviços]].

</nav>
