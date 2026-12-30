/* Contato MKT2027 — qualificador do WhatsApp, "Envie sua pergunta" e selo de avaliações. v1 */
(function () {
  'use strict';
  var NUM = '5511920882893';
  var HOST = location.hostname.replace(/^www\./, '');
  var REVIEW = 'https://g.page/r/CfG25XGuUYSnEBM/review';
  var REVIEWS = [{"n": "Jonathan Pires", "t": "Excelente profissional, suas inquestionáveis habilidades demonstram competência, responsabilidade e um alto nível de excelência."}, {"n": "Carlos Michel Borem de Souza", "t": "Excelente profissional, trabalho feito com muita ética e transparência, recomendo."}, {"n": "Alexandre Basto", "t": "Ótimo profissional! Muito técnico e também humano. Altamente capacitado e tem feito um excelente trabalho comigo e minha família. Recomendo seu trabalho."}, {"n": "Ricardo Andreas di Rocco", "t": "Profissional extremamente competente, faz muito mais do que o que cobra pra fazer. Realmente excelente, recomendo a todos."}, {"n": "Vanderson Borges", "t": "Excelente profissional! Superou todas as expectativas, com certeza vou procurar os serviços novamente."}, {"n": "Robson Leandro", "t": "Simplesmente o melhor! Excelente profissional comprometido com a verdade."}]; /* depoimentos reais do Google: [{n:'Nome', t:'texto', e:'escritório (opcional)'}] */

  var css = '.rsq-ov{position:fixed;inset:0;background:rgba(10,25,50,.72);z-index:99999;display:none;align-items:center;justify-content:center;padding:16px}' +
    '.rsq-ov.on{display:flex}.rsq-bx{background:#fff;color:#1b2430;max-width:460px;width:100%;border-radius:10px;padding:24px 22px;font:16px/1.45 Georgia,serif;box-shadow:0 12px 40px rgba(0,0,0,.35);max-height:92vh;overflow:auto;border-top:4px solid #b8963e}' +
    '.rsq-bx h3{margin:0 0 4px;font-size:20px;color:#0b2545}.rsq-bx p{margin:0 0 12px;font-size:14px;color:#55606e}' +
    '.rsq-bx label{display:block;font-weight:bold;font-size:14px;margin:12px 0 6px;color:#0b2545}' +
    '.rsq-op{display:flex;flex-wrap:wrap;gap:6px}.rsq-op button{border:1px solid #c9ced6;background:#fff;border-radius:18px;padding:7px 12px;font:14px Georgia,serif;cursor:pointer;color:#1b2430}' +
    '.rsq-op button.on{background:#0b2545;color:#fff;border-color:#0b2545}' +
    '.rsq-bx input[type=text],.rsq-bx textarea{width:100%;box-sizing:border-box;border:1px solid #c9ced6;border-radius:6px;padding:9px;font:15px Georgia,serif}' +
    '.rsq-go{display:block;width:100%;margin-top:16px;background:#b8963e;color:#fff;border:0;border-radius:6px;padding:12px;font:bold 16px Georgia,serif;cursor:pointer}' +
    '.rsq-sk{display:block;text-align:center;margin-top:10px;font-size:13px;color:#55606e;text-decoration:underline;cursor:pointer;background:none;border:0;width:100%}' +
    '.rsq-pg{max-width:880px;margin:36px auto;padding:22px;border:1px solid #d9dde3;border-top:4px solid #b8963e;border-radius:8px;background:#fafaf7;font-family:Georgia,serif;color:#1b2430;box-sizing:border-box}' +
    '.rsq-pg h2{margin:0 0 6px;font-size:21px;color:#0b2545}.rsq-pg p{margin:0 0 10px;font-size:15px;color:#55606e}' +
    '.rsq-pg textarea{width:100%;box-sizing:border-box;min-height:86px;border:1px solid #c9ced6;border-radius:6px;padding:10px;font:15px Georgia,serif}' +
    '.rsq-pg button{margin-top:10px;background:#0b2545;color:#fff;border:0;border-radius:6px;padding:11px 18px;font:bold 15px Georgia,serif;cursor:pointer}' +
    '.rsq-av{max-width:880px;margin:28px auto;padding:16px 22px;border:1px solid #e3d9bd;border-radius:8px;background:#fffdf5;font-family:Georgia,serif;color:#1b2430;text-align:center;box-sizing:border-box}' +
    '.rsq-av b{color:#0b2545;font-size:18px}.rsq-av .st{color:#b8963e;font-size:22px;letter-spacing:3px;display:block}.rsq-av a{color:#0b2545}' +
    '.rsq-dp{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin-top:14px;text-align:left}.rsq-dp blockquote{margin:0;padding:12px;background:#fff;border-left:3px solid #b8963e;font-size:14px}.rsq-dp cite{display:block;margin-top:6px;font-size:12px;color:#55606e;font-style:normal}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function wa(text) { return 'https://wa.me/' + NUM + '?text=' + encodeURIComponent(text); }
  function isWa(a) { return a && a.href && /wa\.me\/5511920882893/.test(a.href); }

  /* ---------- qualificador ---------- */
  var ov = document.createElement('div'); ov.className = 'rsq-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true');
  ov.innerHTML = '<div class="rsq-bx"><h3>Antes de abrir o WhatsApp</h3><p>Três respostas rápidas para eu já chegar na conversa com o contexto do seu caso.</p>' +
    '<label>Você é</label><div class="rsq-op" data-k="quem"><button type="button">Advogado(a)</button><button type="button">Parte do processo</button><button type="button">Outro</button></div>' +
    '<label>O processo envolve</label><div class="rsq-op" data-k="tipo"><button type="button">Estudo psicossocial</button><button type="button">Depoimento especial</button><button type="button">Revisão criminal</button><button type="button">Laudo ou parecer psicológico</button><button type="button">Outro assunto</button></div>' +
    '<label>Cidade/UF do processo</label><input type="text" id="rsq-cid" maxlength="60" placeholder="Ex.: Campinas/SP">' +
    '<button type="button" class="rsq-go">Continuar no WhatsApp</button><button type="button" class="rsq-sk">Pular e abrir direto</button></div>';
  document.body.appendChild(ov);
  var sel = {}, target = '';
  ov.addEventListener('click', function (e) {
    var b = e.target;
    if (b === ov) { ov.classList.remove('on'); return; }
    if (b.tagName === 'BUTTON' && b.parentNode.className === 'rsq-op') {
      var g = b.parentNode; [].forEach.call(g.children, function (x) { x.classList.remove('on'); });
      b.classList.add('on'); sel[g.getAttribute('data-k')] = b.textContent; return;
    }
    if (b.className === 'rsq-sk') { ov.classList.remove('on'); window.open(target, '_blank', 'noopener'); return; }
    if (b.className === 'rsq-go') {
      var cid = document.getElementById('rsq-cid').value.trim();
      var t = 'Olá! Vim pelo site ' + HOST + '.';
      if (sel.quem) t += ' Sou ' + (sel.quem === 'Advogado(a)' ? 'advogado(a)' : sel.quem === 'Parte do processo' ? 'parte do processo' : 'interessado(a)') + '.';
      if (sel.tipo) t += ' O processo envolve: ' + sel.tipo.toLowerCase() + '.';
      if (cid) t += ' Cidade/UF: ' + cid + '.';
      t += ' Gostaria de marcar uma consulta sobre o meu caso.';
      ov.classList.remove('on'); window.open(wa(t), '_blank', 'noopener');
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') ov.classList.remove('on'); });
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a') : null;
    if (!isWa(a)) return;
    if (a.closest('.rsq-pg')) return;
    if (/[?&]q=1/.test(a.href)) return; /* link que não quer qualificador */
    e.preventDefault(); target = a.href; ov.classList.add('on');
  }, true);

  /* ---------- Envie sua pergunta ---------- */
  var main = document.querySelector('main') || document.querySelector('article');
  var foot = document.querySelector('footer');
  if (main && !/^\/404/.test(location.pathname) && !document.querySelector('.rsq-pg')) {
    var pg = document.createElement('section'); pg.className = 'rsq-pg';
    pg.innerHTML = '<h2>Envie sua pergunta</h2><p>Tem uma dúvida sobre o seu processo, um laudo ou um prazo? Escreva abaixo: ela chega direto no meu WhatsApp, por mensagem.</p>' +
      '<textarea id="rsq-perg" maxlength="600" placeholder="Escreva aqui a sua pergunta"></textarea><button type="button">Enviar pelo WhatsApp</button>';
    pg.querySelector('button').addEventListener('click', function () {
      var q = document.getElementById('rsq-perg').value.trim();
      var t = 'Olá! Vim pelo site ' + HOST + ' (página: ' + (document.title || location.pathname).slice(0, 80) + ').' + (q ? ' Minha pergunta: ' + q : ' Gostaria de fazer uma pergunta.');
      window.open(wa(t), '_blank', 'noopener');
    });
    if (foot && foot.parentNode) foot.parentNode.insertBefore(pg, foot); else main.parentNode.insertBefore(pg, main.nextSibling);
  }

  /* ---------- selo de avaliações do Google (home e páginas de serviço) ---------- */
  var p = location.pathname.replace(/\/+$/, '') || '/';
  var home = p === '/' || p === '';
  var serv = /^\/(servicos|servico|atuacao|estudo-psicossocial|depoimento-especial|assistencia-tecnica|revisao-criminal|parecer)/.test(p) && p.split('/').length <= 3;
  if ((home || serv) && !document.querySelector('.rsq-av')) {
    var av = document.createElement('section'); av.className = 'rsq-av';
    var h = '<span class="st" aria-hidden="true">★★★★★</span><b>60 avaliações 5,0 no Google</b><br>Veja o que dizem advogados e clientes: <a href="' + REVIEW + '" target="_blank" rel="noopener">avaliar</a> · <a href="https://www.google.com/search?q=ROBISON+SOUZA+PSIC%C3%93LOGO+FORENSE" target="_blank" rel="noopener">ler todas no Google</a>';
    if (REVIEWS.length) {
      h += '<div class="rsq-dp">' + REVIEWS.map(function (r) { return '<blockquote>“' + esc(r.t) + '”<cite>' + esc(r.n) + (r.e ? ' · ' + esc(r.e) : '') + ' · 5★ no Google</cite></blockquote>'; }).join('') + '</div>';
    }
    av.innerHTML = h;
    var ref = document.querySelector('.rsq-pg') || foot;
    if (ref && ref.parentNode) ref.parentNode.insertBefore(av, ref); else if (main) main.parentNode.appendChild(av);
  }
})();

/* aviso de cookies */
(function(){
  try{ if(localStorage.getItem('rs_ck')) return; }catch(e){}
  function mk(){
    var b=document.createElement('div'); b.setAttribute('role','dialog'); b.setAttribute('aria-label','Aviso de cookies');
    b.style.cssText='position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;max-width:560px;margin:0 auto;background:#0b1f3a;color:#fff;padding:14px 16px;border-radius:10px;font:14px/1.45 system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.35)';
    b.innerHTML='Este site usa cookies essenciais e de medição de audiência para funcionar e melhorar a experiência. Saiba mais na <a href="/politica-de-privacidade/" style="color:#d4af37;text-decoration:underline">Política de Privacidade</a>. <button type="button" style="margin-left:8px;background:#d4af37;color:#0b1f3a;border:0;border-radius:6px;padding:6px 14px;font-weight:600;cursor:pointer">Entendi</button>';
    b.querySelector('button').onclick=function(){ try{localStorage.setItem('rs_ck','1');}catch(e){} b.remove(); sobe(); };
    document.body.appendChild(b);
    /* no celular o aviso cobria o botão do WhatsApp: sobe o botão enquanto o aviso está aberto */
    function sobe(){ var z=document.querySelectorAll('.zap,.zap-flutuante'),i; for(i=0;i<z.length;i++) z[i].style.bottom=(b.isConnected&&window.innerWidth<1100)?(b.offsetHeight+24)+'px':''; }
    sobe(); window.addEventListener('resize',sobe); window.addEventListener('load',sobe);
  }
  if(document.body) mk(); else document.addEventListener('DOMContentLoaded',mk);
})();
