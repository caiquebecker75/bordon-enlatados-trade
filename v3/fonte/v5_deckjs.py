#!/usr/bin/env python3
# v5: deck.js ganha data-ir por nome de tela, data-aba-ir (botão que abre outra aba do grupo),
# miniaturas por painel e pilhas de KV que giram com a lista de receitas. Rodar uma vez: python3 fonte/v5_deckjs.py
import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'deck.js'
t = p.read_text()
if 'data-aba-ir' in t:
    raise SystemExit('já aplicado')
old = "  $$('[data-ir]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();ir(+b.dataset.ir);}));"
new = """  /* data-ir: número da tela ou o nome em data-tela */
  const alvo=v=>{const k=telas.findIndex(t=>t.dataset.tela===v);return k>=0?k:+v;};
  $$('[data-ir]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();ir(alvo(b.dataset.ir));}));
  /* data-aba-ir: um botão dentro de um painel abre outra aba do mesmo grupo */
  $$('[data-aba-ir]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const st=grupos.find(s=>s.g.contains(b));if(st){st.para();st.mostra(+b.dataset.abaIr);}}));"""
assert old in t
t = t.replace(old, new)
i = t.index('/* v2.2: miniaturas')
t = t[:i] + """/* v2.2/v5: miniaturas trocam a imagem principal do mesmo painel (ou da mesma tela) */
document.querySelectorAll('.p1-th').forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();
  var box=b.closest('.painel')||b.closest('.tela'); var main=box.querySelector('.p1-main');
  box.querySelectorAll('.p1-th').forEach(function(x){x.classList.toggle('on',x===b);}); main.src=b.dataset.src;});});

/* v5: pilhas de KV (um appeal por receita) giram enquanto a tela está ativa; a lista de nomes acompanha */
document.querySelectorAll('.kg-pilha').forEach(function(pi){
  var sec=pi.closest('.tela'), ims=pi.querySelectorAll('img'), nomes=sec.querySelectorAll('.kg-nomes li'), i=0, tm=0;
  if(document.documentElement.classList.contains('pdf'))return;
  function vai(k){ims[i].classList.toggle('on',false); if(nomes[i])nomes[i].classList.toggle('on',false); i=k; ims[i].classList.toggle('on',true); if(nomes[i])nomes[i].classList.toggle('on',true);}
  nomes.forEach(function(li,k){li.addEventListener('click',function(e){e.stopPropagation();vai(k);});});
  new MutationObserver(function(){if(sec.classList.contains('ativa')){if(!tm)tm=setInterval(function(){vai((i+1)%ims.length);},1600);}else{clearInterval(tm);tm=0;}}).observe(sec,{attributes:true,attributeFilter:['class']});
});
"""
p.write_text(t)
print('deck.js ok')
