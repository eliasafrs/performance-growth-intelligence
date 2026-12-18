/* PGI - desvia os links de WhatsApp do site para o coletor (wa.php), sem mexer no código do Lovable.
 * Incluir no <head> de cada página: <script src="/pgi-wa.js" defer></script>
 * 1. Na primeira página aberta, guarda gclid/gbraid/wbraid/fbclid/UTMs em sessionStorage.
 * 2. Em todo clique num link para wa.me/NUMERO (ou window.open para ele), troca o destino por
 *    /wa.php?o=site&<parâmetros guardados>&msg=<texto que o site já montou>.
 * Se algo falhar, o link original continua funcionando. Não lê nem envia nome, telefone ou endereço
 * além do texto que o próprio site já colocaria na mensagem do WhatsApp (que o wa.php não grava). */
(function () {
  'use strict';
  var NUMERO = '5511916262721';
  var CHAVES = ['gclid', 'gbraid', 'wbraid', 'fbclid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  var KEY = 'pgi_origem';
  try {
    var q = new URLSearchParams(location.search), achou = {}, tem = false;
    CHAVES.forEach(function (k) { var v = q.get(k); if (v) { achou[k] = v.slice(0, 500); tem = true; } });
    if (tem || !sessionStorage.getItem(KEY)) sessionStorage.setItem(KEY, JSON.stringify(achou));
  } catch (e) { /* sem sessionStorage: segue sem origem */ }

  function destino(href) {
    try {
      var u = new URL(href, location.href);
      var host = u.hostname.replace(/^www\./, '');
      var ehWa = (host === 'wa.me' && u.pathname.replace(/\D/g, '') === NUMERO) ||
                 (host === 'api.whatsapp.com' && (u.searchParams.get('phone') || '').replace(/\D/g, '') === NUMERO);
      if (!ehWa) return null;
      var p = new URLSearchParams();
      p.set('o', 'site');
      var salvo = {};
      try { salvo = JSON.parse(sessionStorage.getItem(KEY) || '{}'); } catch (e) {}
      CHAVES.forEach(function (k) { if (salvo[k]) p.set(k, salvo[k]); });
      var texto = u.searchParams.get('text');
      if (texto) p.set('msg', texto);
      return '/wa.php?' + p.toString();
    } catch (e) { return null; }
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var novo = destino(a.getAttribute('href'));
    if (!novo) return;
    ev.preventDefault();
    ev.stopPropagation();
    if (a.target === '_blank') window.open(novo, '_blank', 'noopener'); else location.href = novo;
  }, true);

  var abrir = window.open;
  window.open = function (url) {
    var novo = typeof url === 'string' ? destino(url) : null;
    var args = Array.prototype.slice.call(arguments);
    if (novo) args[0] = novo;
    return abrir.apply(window, args);
  };
})();
