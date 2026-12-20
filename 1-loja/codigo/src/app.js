/* Lojão · prévia — tudo dentro de um bloco (o build envolve em { }) */
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const DADOS = JSON.parse($('#dados').textContent);
const REDUZ = matchMedia('(prefers-reduced-motion: reduce)').matches;
const PROD = Object.fromEntries(DADOS.produtos.map(p => [p.id, p]));
const CANTO = Object.fromEntries(DADOS.cantos.map(c => [c.id, c]));
const num = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
const pesos = n => '$' + num(n);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const normal = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const le = (k, d) => { try { const v = localStorage.getItem('lojao-' + k); return v == null ? d : JSON.parse(v); } catch (_) { return d; } };
const guarda = (k, v) => { try { localStorage.setItem('lojao-' + k, JSON.stringify(v)); } catch (_) { } };
const seguro = (nome, fn) => { try { fn(); } catch (e) { console.error('[lojão] ' + nome, e); } };
const wh = src => { const d = (DADOS.dim || {})[src]; return d && d[0] ? ` width="${d[0]}" height="${d[1]}"` : ''; };
const svg = d => `<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const IC = {
  carro: svg('<path d="M3 4h2.2l2.3 11h10.8l2-8H6.4"/><circle cx="9.5" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/>'),
  mano: svg('<path d="M3 13.5h3.5l3.5 2.2h4.5a1.6 1.6 0 0 0 0-3.2H11"/><path d="M6.5 13.5V20H3"/><path d="M14.5 15.7l4.6-2.6a1.6 1.6 0 0 1 2 2.4L15 20H9"/><rect x="10" y="3.5" width="8" height="6" rx="1.2"/>'),
  mas: svg('<path d="M12 5v14M5 12h14"/>'), menos: svg('<path d="M5 12h14"/>'), x: svg('<path d="M6 6l12 12M18 6L6 18"/>'),
  flecha: svg('<path d="M5 12h14M13 6l6 6-6 6"/>'), busca: svg('<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>'),
  caja: svg('<path d="M3.5 7.5L12 3.5l8.5 4v9L12 20.5l-8.5-4z"/><path d="M3.5 7.5L12 11.5l8.5-4M12 11.5v9"/>'),
  camion: svg('<path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>'),
  play: svg('<path d="M8 5.5v13l10-6.5z"/>'), pausa: svg('<path d="M8 5.5v13M16 5.5v13"/>'),
  sonido: svg('<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 7a7 7 0 0 1 0 10"/>'),
  mudo: svg('<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="M16 9.5l5 5M21 9.5l-5 5"/>')
};
let toastT = null;
function toast(msg) {
  const t = $('[data-toast]');
  t.textContent = msg; t.classList.add('vis');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('vis'), 2600);
}
function rolaPara(el, extra = 0) {
  if (!el) return;
  const cab = $('.cab'), alto = cab && getComputedStyle(cab).position === 'sticky' ? Math.max(0, cab.getBoundingClientRect().bottom) : 0;
  const y = el.getBoundingClientRect().top + scrollY - alto - 12 - extra;
  scrollTo({ top: Math.max(0, y), behavior: REDUZ ? 'auto' : 'smooth' });
}

/* ---------------------------------------------------------------- fontes e logotipos */
/* os logotipos são desenho fixo em SVG (letras em curvas): nada a medir depois que a fonte carrega */
function revela() {
  if (!document.documentElement.classList.contains('carregando')) return;
  document.documentElement.classList.remove('carregando');
  seguro('gaveta todero', gavetaAbre);
}
(function fontes() {
  const fams = ['900 40px "Big Shoulders Display"', '400 15px Chivo', '700 15px Chivo', '800 40px Unbounded', '400 15px "Hanken Grotesk"', '800 40px Anybody', '400 15px "Instrument Sans"', '600 12px "IBM Plex Mono"'];
  const limite = setTimeout(revela, 3500);
  if (!document.fonts || !document.fonts.load) { clearTimeout(limite); revela(); return; }
  Promise.all(fams.map(f => document.fonts.load(f).catch(() => null))).then(() => document.fonts.ready).then(() => { clearTimeout(limite); revela(); }).catch(() => { clearTimeout(limite); revela(); });
})();
function gavetaAbre() {
  if (REDUZ || document.documentElement.dataset.marca !== 'todero') return;
  let visto = false; try { visto = sessionStorage.getItem('lojao-gaveta') === '1'; sessionStorage.setItem('lojao-gaveta', '1'); } catch (_) { }
  if (visto) return;
  const g = $$('.cab .simb-todero .gav-tr');
  g.forEach(e => e.classList.add('fecha'));
  requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => g.forEach(e => { e.classList.add('anda'); e.classList.remove('fecha'); }), 350)));
}
function gavetaTranco() {
  if (REDUZ) return;
  $$('.cab .simb-todero .gav-tr').forEach(e => { e.classList.add('anda', 'fecha'); setTimeout(() => e.classList.remove('fecha'), 260); });
}

/* celular: o cabeçalho rola até sobrar só a busca */
function medeCab() {
  const cab = $('.cab'), b = $('.busca');
  if (!cab || !b) return;
  const esconde = innerWidth < 680 ? Math.round(b.offsetTop - parseFloat(getComputedStyle(cab).paddingTop) + 2) : 0;
  cab.style.setProperty('--cab-esconde', Math.max(0, b.getBoundingClientRect().top - cab.getBoundingClientRect().top - 6) + 'px');
  document.documentElement.style.setProperty('--cab-h', cab.offsetHeight + 'px');
}
addEventListener('resize', medeCab);
document.fonts && document.fonts.ready.then(medeCab);
medeCab();

/* ---------------------------------------------------------------- marca */
function tituloAba() {
  const h = document.body.dataset.rota || 'inicio', m = DADOS.marcas[document.documentElement.dataset.marca] || {};
  const nome = h.startsWith('p-') && PROD[h.slice(2)] ? PROD[h.slice(2)].nome : h.startsWith('canto-') && CANTO[h.slice(6)] ? CANTO[h.slice(6)].nome : h === 'marca' ? 'Estudo de marca' : '';
  document.title = (nome ? nome + ' · ' : '') + (m.nome || 'Lojão') + ' · prévia';
}
function poeMarca(mid, avisa) {
  if (!DADOS.marcas[mid]) return;
  document.documentElement.dataset.marca = mid;
  $$('[data-marca]').forEach(b => { if (b.tagName === 'BUTTON') { const on = b.dataset.marca === mid; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); } });
  $$('[data-mk]').forEach(e => { const v = DADOS.marcas[mid][e.dataset.mk]; if (v) e.textContent = v; });
  guarda('marca', mid);
  tituloAba();
  if (avisa) toast('Marca: ' + DADOS.marcas[mid].nome);
}
$$('button[data-marca]').forEach(b => b.addEventListener('click', () => poeMarca(b.dataset.marca, true)));
$$('[data-ver-marca]').forEach(b => b.addEventListener('click', () => { poeMarca(b.dataset.verMarca, true); location.hash = 'inicio'; }));
poeMarca(le('marca', 'todero'), false);

/* ---------------------------------------------------------------- cartões */
function card(p) {
  const o = p.ofs[0];
  const cada = o.unidades > 1 ? `<span class="card-cada">${o.unidades} unidades · ${pesos(o.cada)} c/u</span>` : '';
  const i2 = p.img2 ? `<img class="i2" src="${p.img2}"${wh(p.img2)} alt="" loading="lazy">` : '';
  return `<article class="card" data-ref="${p.ref ? 1 : 0}">
<a class="card-img" href="#p-${p.id}" tabindex="-1" aria-hidden="true"><img src="${p.img}"${wh(p.img)} alt="" loading="lazy">${i2}</a>
<button type="button" class="card-add" data-add="${p.id}" aria-label="Agregar ${esc(p.nome)} al carrito">${IC.carro}</button>
<div class="card-tx"><span class="card-canto">${esc(p.cantoNome)}</span><span class="card-preco">${pesos(o.preco)}</span>${cada}
<a class="card-nome" href="#p-${p.id}">${esc(p.nome)}</a><span class="card-pago">${IC.mano}Pagas al recibir</span></div></article>`;
}
const mini = p => `<a class="mini" href="#p-${p.id}"><img src="${p.img}"${wh(p.img)} alt="" loading="lazy"><span><small>${esc(p.problema)}</small><b>${esc(p.nome)}</b><span class="mini-p">${pesos(p.preco)}</span></span></a>`;
function pintaListas(raiz = document) {
  $$('[data-lista]', raiz).forEach(el => { el.innerHTML = el.dataset.lista.split(',').filter(i => PROD[i]).map(i => card(PROD[i])).join(''); });
  $$('[data-lista-preco]', raiz).forEach(el => { const lim = +el.dataset.listaPreco; el.innerHTML = DADOS.produtos.filter(p => p.preco <= lim).sort((a, b) => a.preco - b.preco).map(card).join(''); });
  $$('[data-lista-mini]', raiz).forEach(el => { el.innerHTML = el.dataset.listaMini.split(',').filter(i => PROD[i]).map(i => mini(PROD[i])).join(''); });
}
seguro('listas', () => pintaListas());

/* abas «Para la casa» */
function aparaCasa() {
  const g = $('[data-casa-grade]'); if (!g) return;
  const todo = $('[data-aba-casa].on') === $('[data-aba-casa]');
  const cs = $$('.card', g), cols = getComputedStyle(g).gridTemplateColumns.split(' ').length || 1;
  const fica = todo && cs.length > cols ? Math.floor(cs.length / cols) * cols : cs.length;
  cs.forEach((c, i) => { c.hidden = i >= fica; });
}
$$('[data-aba-casa]').forEach(b => b.addEventListener('click', () => {
  $$('[data-aba-casa]').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-selected', x === b); });
  const g = $('[data-casa-grade]'); g.dataset.lista = b.dataset.abaCasa; pintaListas(g.parentNode); aparaCasa();
}));
addEventListener('resize', aparaCasa);
seguro('casa', aparaCasa);

/* passarelas */
function ligaPassarela(p) {
  const tr = $('.pass-trilho', p), ant = $('.pass-seta.ant', p), prox = $('.pass-seta.prox', p);
  if (!tr) return;
  const atualiza = () => {
    if (!ant) return;
    ant.disabled = tr.scrollLeft < 8;
    prox.disabled = tr.scrollLeft + tr.clientWidth >= tr.scrollWidth - 8;
  };
  ant && ant.addEventListener('click', () => tr.scrollBy({ left: -tr.clientWidth * .9 }));
  prox && prox.addEventListener('click', () => tr.scrollBy({ left: tr.clientWidth * .9 }));
  tr.addEventListener('scroll', atualiza, { passive: true });
  addEventListener('resize', atualiza);
  setTimeout(atualiza, 50);
  p._atualiza = atualiza;
}
$$('[data-passarela]').forEach(p => seguro('passarela', () => ligaPassarela(p)));

/* ---------------------------------------------------------------- carrossel (sem autoplay) */
seguro('carrossel', () => {
  const c = $('[data-carrossel]'); if (!c) return;
  const tr = $('.car-trilho', c), n = $$('.slide', c).length, pontos = $$('.ponto', c);
  let i = 0;
  const vai = k => {
    i = (k + n) % n;
    tr.style.transform = `translateX(${-i * 100}%)`;
    pontos.forEach((p, j) => { p.classList.toggle('on', j === i); p.setAttribute('aria-current', j === i ? 'true' : 'false'); });
    $$('.slide', c).forEach((s, j) => { s.setAttribute('aria-hidden', j !== i); $$('a', s).forEach(a => a.tabIndex = j === i ? 0 : -1); });
  };
  $$('[data-car]', c).forEach(b => b.addEventListener('click', () => vai(i + +b.dataset.car)));
  pontos.forEach(p => p.addEventListener('click', () => vai(+p.dataset.irSlide)));
  c.addEventListener('keydown', e => { if (e.key === 'ArrowRight') vai(i + 1); if (e.key === 'ArrowLeft') vai(i - 1); });
  let d = null;
  c.addEventListener('pointerdown', e => { if (e.button > 0 || e.target.closest('button,a')) return; d = { x: e.clientX, y: e.clientY, w: c.clientWidth, mov: false }; });
  c.addEventListener('pointermove', e => {
    if (!d) return;
    const dx = e.clientX - d.x;
    if (!d.mov && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(e.clientY - d.y)) { d.mov = true; c.classList.add('arrasta'); try { c.setPointerCapture(e.pointerId); } catch (_) { } }
    if (d.mov) tr.style.transform = `translateX(calc(${-i * 100}% + ${dx}px))`;
  });
  const solta = e => {
    if (!d) return;
    c.classList.remove('arrasta');
    const dx = (e.clientX || d.x) - d.x;
    if (d.mov && Math.abs(dx) > d.w * .15) vai(i + (dx < 0 ? 1 : -1)); else vai(i);
    d = null;
  };
  c.addEventListener('pointerup', solta); c.addEventListener('pointercancel', solta);
  vai(0);
});

/* ---------------------------------------------------------------- megamenu */
seguro('megamenu', () => {
  const b = $('[data-abre-cats]'), m = $('#megamenu');
  const fecha = () => { m.hidden = true; b.setAttribute('aria-expanded', 'false'); };
  b.addEventListener('click', e => { e.stopPropagation(); const ab = m.hidden; m.hidden = !ab; b.setAttribute('aria-expanded', ab); });
  document.addEventListener('click', e => { if (!m.hidden && !m.contains(e.target)) fecha(); });
  $$('a', m).forEach(a => a.addEventListener('click', fecha));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !m.hidden) { fecha(); b.focus(); } });
});

/* ---------------------------------------------------------------- busca */
const indice = DADOS.produtos.map(p => ({ p, txt: normal([p.nome, p.largo, p.kw, p.cantoNome, p.problema].join(' ')) }));
function busca(q) {
  const termos = normal(q).split(/\s+/).filter(t => t.length > 1);
  if (!termos.length) return [];
  return indice.map(({ p, txt }) => {
    let s = 0;
    termos.forEach(t => { const raiz = t.length > 4 ? t.slice(0, -1) : t; if (normal(p.nome).includes(raiz)) s += 3; else if (txt.includes(raiz)) s += 1; else s -= 2; });
    return { p, s };
  }).filter(x => x.s > 0).sort((a, b) => b.s - a.s).map(x => x.p);
}
seguro('busca', () => {
  const f = $('[data-busca]'), inp = $('#q'), sug = $('#sug');
  let sel = -1;
  const fecha = () => { sug.hidden = true; inp.setAttribute('aria-expanded', 'false'); sel = -1; };
  const pinta = () => {
    const q = inp.value.trim();
    if (!q) { fecha(); return; }
    const r = busca(q).slice(0, 6);
    const cs = DADOS.cantos.filter(c => c.vis && normal(c.nome + ' ' + c.frase).includes(normal(q).slice(0, 4)));
    let h = '';
    if (r.length) h += `<p class="sug-t">Productos</p>` + r.map((p, i) => `<a class="sug-i" role="option" id="sug-${i}" href="#p-${p.id}" aria-selected="false"><img src="${p.img}" alt=""><span><small>${esc(p.cantoNome)}</small><b>${esc(p.nome)}</b></span><span class="sug-p">${pesos(p.preco)}</span></a>`).join('');
    if (cs.length) h += `<p class="sug-t">Rincones</p><div class="sug-chips">` + cs.map(c => `<a href="#canto-${c.id}">${esc(c.nome)}</a>`).join('') + '</div>';
    if (!h) h = `<p class="sug-vazio">Nada con «${esc(q)}» todavía. Prueba con «perro», «cocina», «viaje» o «jardín».</p>`;
    sug.innerHTML = h; sug.hidden = false; inp.setAttribute('aria-expanded', 'true'); sel = -1;
    $$('a', sug).forEach(a => a.addEventListener('click', () => { fecha(); inp.blur(); }));
  };
  inp.addEventListener('input', pinta);
  inp.addEventListener('focus', () => { if (inp.value.trim()) pinta(); });
  inp.addEventListener('keydown', e => {
    const itens = $$('.sug-i', sug);
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      if (!itens.length) return;
      e.preventDefault();
      sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + itens.length) % itens.length;
      itens.forEach((it, j) => it.setAttribute('aria-selected', j === sel));
      inp.setAttribute('aria-activedescendant', itens[sel].id);
    } else if (e.key === 'Escape') fecha();
    else if (e.key === 'Enter' && sel >= 0 && itens[sel]) { e.preventDefault(); location.hash = itens[sel].getAttribute('href').slice(1); fecha(); inp.blur(); }
  });
  document.addEventListener('click', e => { if (!f.contains(e.target)) fecha(); });
  f.addEventListener('submit', e => { e.preventDefault(); fecha(); mostraResultados(inp.value.trim()); inp.blur(); });
  $('[data-res-limpa]').addEventListener('click', () => { $('[data-resultados]').hidden = true; inp.value = ''; scrollTo({ top: 0 }); });
});
function mostraResultados(q) {
  if (!q) return;
  const r = busca(q), box = $('[data-resultados]');
  $('[data-res-tit]', box).textContent = `Resultados para «${q}»`;
  $('[data-res-sub]', box).textContent = r.length ? `${r.length} ${r.length === 1 ? 'producto' : 'productos'}` : '';
  $('[data-res-grade]', box).innerHTML = r.length ? r.map(card).join('') : `<p class="res-vazio">No encontramos «${esc(q)}». Mira los rincones de la casa o prueba otra palabra.</p>`;
  box.hidden = false;
  if (rotaAtual !== 'inicio') { pendente = () => rolaPara(box); location.hash = 'inicio'; } else rolaPara(box);
}

/* ---------------------------------------------------------------- rotas */
const ROTAS = new Set($$('[data-rota]').filter(e => e.tagName !== 'BODY').map(e => e.dataset.rota));
const ALIAS = { tabla: 'p-tabla', cubos: 'p-cubos', soporte: 'p-soporte' };
let rotaAtual = null, pendente = null;
function rota() {
  let h = decodeURIComponent(location.hash.slice(1)) || 'inicio';
  if (ALIAS[h]) h = ALIAS[h];
  if (!ROTAS.has(h)) h = 'inicio';
  const mudou = h !== rotaAtual;
  rotaAtual = h;
  $$('section[data-rota]').forEach(s => { s.hidden = s.dataset.rota !== h; });
  document.body.dataset.rota = h;
  $$('.pv-pags a').forEach(a => a.setAttribute('aria-current', a.getAttribute('href') === '#' + h ? 'page' : 'false'));
  pintaNotas();
  tituloAba();
  document.dispatchEvent(new CustomEvent('lojao:rota', { detail: h }));
  if (h.startsWith('p-')) { vistos(h.slice(2)); }
  barraCompra(h);
  if (pendente) { const f = pendente; pendente = null; requestAnimationFrame(() => setTimeout(f, 30)); }
  else if (mudou) scrollTo({ top: 0, behavior: 'instant' });
  $$(`section[data-rota="${h}"] [data-passarela]`).forEach(p => p._atualiza && p._atualiza());
}
addEventListener('hashchange', rota);
document.addEventListener('click', e => {
  const a = e.target.closest('[data-ir]');
  if (!a) return;
  e.preventDefault();
  const alvo = $(`[data-ancora="${a.dataset.ir}"]`);
  if (rotaAtual === 'inicio') rolaPara(alvo);
  else { pendente = () => rolaPara(alvo); location.hash = 'inicio'; }
});
$$('[data-pv-ir]').forEach(s => s.addEventListener('change', () => { if (s.value) location.hash = s.value; s.value = ''; }));

/* vistos nesta visita */
let VISTOS = le('vistos', []);
function vistos(id) {
  if (!PROD[id]) return;
  VISTOS = [id].concat(VISTOS.filter(x => x !== id)).slice(0, 10);
  guarda('vistos', VISTOS);
  pintaVistos();
}
function pintaVistos() {
  const box = $('[data-vistos]'); if (!box) return;
  const ids = VISTOS.filter(i => PROD[i]);
  box.hidden = !ids.length;
  $('[data-vistos-lista]', box).innerHTML = ids.map(i => card(PROD[i])).join('');
}
pintaVistos();

/* ---------------------------------------------------------------- notas */
let notasOn = false;
function pintaNotas() {
  const c = $('[data-notas-corpo]');
  c.innerHTML = DADOS.notas[rotaAtual] || DADOS.notas.inicio;
}
$('[data-notas]').addEventListener('click', e => {
  notasOn = !notasOn;
  e.currentTarget.setAttribute('aria-expanded', notasOn);
  $('#pv-notas').hidden = !notasOn;
  document.body.classList.toggle('notas-on', notasOn);
});

/* ---------------------------------------------------------------- galeria e caixa de compra */
$$('[data-galeria]').forEach(g => seguro('galeria', () => {
  const vis = $('.gal-vis', g), tr = $('.gal-trilho', g), sls = $$('.gal-sl', g), ths = $$('[data-gal-ir]', g), cont = $('[data-gal-cont]', g);
  let i = 0;
  const vai = k => {
    i = Math.max(0, Math.min(sls.length - 1, k));
    tr.style.transform = `translateX(${-i * 100}%)`;
    ths.forEach((t, j) => t.classList.toggle('on', j === i));
    sls.forEach((s, j) => s.classList.toggle('atual', j === i));
    if (cont) cont.textContent = `${i + 1} / ${sls.length}`;
    document.dispatchEvent(new Event('lojao:gal'));
  };
  $$('[data-gal]', g).forEach(b => b.addEventListener('click', () => vai(i + +b.dataset.gal)));
  ths.forEach(t => t.addEventListener('click', () => vai(+t.dataset.galIr)));
  let d = null;
  vis.addEventListener('pointerdown', e => { if (e.button > 0 || e.target.closest('button')) return; d = { x: e.clientX, y: e.clientY, w: vis.clientWidth, mov: false }; });
  vis.addEventListener('pointermove', e => {
    if (!d) return;
    const dx = e.clientX - d.x;
    if (!d.mov && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(e.clientY - d.y)) { d.mov = true; vis.classList.add('arrasta'); try { vis.setPointerCapture(e.pointerId); } catch (_) { } }
    if (d.mov) tr.style.transform = `translateX(calc(${-i * 100}% + ${dx}px))`;
  });
  const solta = e => { if (!d) return; vis.classList.remove('arrasta'); const dx = e.clientX - d.x; if (d.mov && Math.abs(dx) > d.w * .15) vai(i + (dx < 0 ? 1 : -1)); else vai(i); d = null; };
  vis.addEventListener('pointerup', solta); vis.addEventListener('pointercancel', solta);
  vai(0);
}));
document.addEventListener('click', e => {
  const r = e.target.closest('[data-rola]');
  if (r) { rolaPara(document.getElementById(r.dataset.rola)); return; }
  const rc = e.target.closest('[data-rola-compra]');
  if (rc) { const c = $(`[data-compra="${rc.dataset.rolaCompra}"]`); rolaPara(c); setTimeout(() => { const i = $('input:checked', c); i && i.focus({ preventScroll: true }); }, 500); return; }
  const or = e.target.closest('[data-or]');
  if (or) {
    escolheOferta(or.dataset.or, +or.dataset.q);
    if (!('fica' in or.dataset)) rolaPara($(`[data-compra="${or.dataset.or}"]`));
  }
});
function escolheOferta(pid, q) {
  const inp = $(`input[name="of-${pid}"][value="${q}"]`);
  if (inp) { inp.checked = true; inp.dispatchEvent(new Event('change', { bubbles: true })); }
}
const ofertaSel = pid => { const i = $(`input[name="of-${pid}"]:checked`); return i ? +i.value : PROD[pid].pre; };
function pintaCompra(pid) {
  const c = $(`[data-compra="${pid}"]`); if (!c) return;
  const o = PROD[pid].ofs[ofertaSel(pid) - 1];
  $('[data-cp-preco]', c).textContent = pesos(o.preco);
  $('[data-cp-cada]', c).textContent = o.unidades > 1 ? pesos(o.cada) + ' c/u' : '';
  $$(`[data-or="${pid}"]`).forEach(b => { const on = +b.dataset.q === o.q; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  $$(`[data-ob-preco="${pid}"]`).forEach(e => { e.textContent = pesos(o.preco); });
  if (bcAtual === pid) { $('[data-bc-preco]').textContent = pesos(o.preco); $('[data-bc-q]').textContent = `${o.curto} · Pagas al recibir`; }
}
$$('[data-ofertas]').forEach(fs => fs.addEventListener('change', () => pintaCompra(fs.dataset.ofertas)));

/* barra de compra: embaixo no celular; no desktop (900+) colada sob o cabeçalho quando a caixa de compra sai da tela */
let bcAtual = null;
const bar = $('[data-barra-compra]');
/* revisão 4 (M4): a regra é calculada na hora, pela posição do botão «Pedir» da caixa de compra (o IntersectionObserver só avisa que mudou) */
function pedirNaTela(pid) {
  const b = $(`[data-pedir="${pid}"]`); if (!b) return true;
  const r = b.getBoundingClientRect();
  if (!r.width && !r.height) return true;
  const vis = r.bottom > 0 && r.top < innerHeight;
  return innerWidth < 900 ? vis : (vis || r.top > innerHeight);
}
const ioPedir = new IntersectionObserver(() => atualizaBarra());
$$('[data-pedir]').forEach(b => ioPedir.observe(b));
function barraCompra(h) {
  bcAtual = h.startsWith('p-') ? h.slice(2) : null;
  bar.hidden = !bcAtual;
  if (bcAtual) { $('[data-bc-nome]').textContent = PROD[bcAtual].nome; pintaCompra(bcAtual); }
  atualizaBarra();
  requestAnimationFrame(atualizaBarra);
}
let jogoNaTela = false;
const ioJogo = new IntersectionObserver(es => { es.forEach(e => { jogoNaTela = e.isIntersecting; }); atualizaBarra(); }, { threshold: .25 });
$$('[data-jogo]').forEach(j => ioJogo.observe(j));
/* no celular, a barra sai da frente enquanto o jogo dos cubos está na tela (a campainha não fica embaixo dela) */
function atualizaBarra() { bar.classList.toggle('vis', !!bcAtual && !pedirNaTela(bcAtual) && !(jogoNaTela && innerWidth < 900)); }
addEventListener('resize', () => atualizaBarra());
$('[data-bc-btn]').addEventListener('click', () => { if (bcAtual) $(`[data-pedir="${bcAtual}"]`).click(); });

/* ---------------------------------------------------------------- carrinho */
let CARRO = le('carro', []).filter(l => PROD[l.id] && PROD[l.id].ofs[l.q - 1]);
const precoLinha = l => PROD[l.id].ofs[l.q - 1].preco * l.n;
function salvaCarro() { guarda('carro', CARRO); contador(); }
function contador() {
  const n = CARRO.reduce((a, l) => a + l.n, 0), el = $('[data-cc-n]');
  el.textContent = n;
  el.classList.remove('pulsa'); void el.offsetWidth; if (n) el.classList.add('pulsa');
}
/* revisão 4 (I5): «+» sobe um degrau da escada (Un set → Dos sets, pelo preço da oferta de 2); no último degrau soma outra oferta igual */
function sobe(k) {
  const l = CARRO[k], ofs = PROD[l.id].ofs;
  if (l.q < ofs.length && l.n === 1) {
    const ja = CARRO.findIndex((x, i) => i !== k && x.id === l.id && x.q === l.q + 1);
    if (ja >= 0) { CARRO[ja].n++; CARRO.splice(k, 1); } else l.q++;
  } else l.n++;
}
function desce(k) {
  const l = CARRO[k];
  if (l.n > 1) l.n--;
  else if (l.q > 1) l.q--;
  else CARRO.splice(k, 1);
}
function adiciona(id, q, origem) {
  const k = CARRO.findIndex(x => x.id === id && x.q === q);
  if (k >= 0) sobe(k); else CARRO.push({ id, q, n: 1 });
  salvaCarro();
  voa(origem, PROD[id]);
  gavetaTranco();
  pintaCarro();
}
function voa(origem, p) {
  if (REDUZ || !origem) return;
  const alvo = $('.cab-carro').getBoundingClientRect(), o = origem.getBoundingClientRect();
  if (alvo.bottom < 0) return;
  const mid = document.documentElement.dataset.marca;
  let el;
  if (mid === 'todero') { el = document.createElement('img'); el.src = p.img; el.className = 'voa'; el.style.width = el.style.height = '56px'; }
  else { el = document.createElement('span'); el.className = 'voa-ponto'; if (mid === 'sirve') el.style.background = 'var(--marca)'; }
  const sz = mid === 'todero' ? 56 : 16;
  const x0 = o.left + o.width / 2 - sz / 2, y0 = o.top + o.height / 2 - sz / 2, x1 = alvo.left + 14 - sz / 2, y1 = alvo.top + 12 - sz / 2;
  el.style.left = x0 + 'px'; el.style.top = y0 + 'px';
  document.body.appendChild(el);
  const meio = mid === 'atino' ? { transform: `translate(${(x1 - x0) * .5}px,${(y1 - y0) * .5 - 120}px) scale(1.1)` } : { transform: `translate(${(x1 - x0) * .5}px,${(y1 - y0) * .5 - 40}px) scale(.8)` };
  el.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, meio, { transform: `translate(${x1 - x0}px,${y1 - y0}px) scale(${mid === 'todero' ? .3 : .6})`, opacity: .6 }], { duration: 650, easing: 'cubic-bezier(.4,.1,.3,1)' }).onfinish = () => el.remove();
}
function pintaCarro() {
  const corpo = $('[data-gv-corpo]'), pe = $('[data-gv-pe]');
  if (!CARRO.length) {
    corpo.innerHTML = `<div class="gv-vazio">${IC.caja}<p>Tu carrito está vacío.</p><a class="btn btn-acao" href="#inicio" data-fecha-carro>Ver la tienda</a></div>`;
    pe.innerHTML = '';
    return;
  }
  const pacs = {};
  CARRO.forEach((l, k) => { const pac = PROD[l.id].pac; (pacs[pac] = pacs[pac] || []).push([l, k]); });
  const chaves = Object.keys(pacs);
  let h = '';
  chaves.forEach((pac, j) => {
    const itens = pacs[pac], sub = itens.reduce((a, [l]) => a + precoLinha(l), 0);
    h += `<section class="gv-pac"><div class="gv-pac-cab"><span>Paquete ${j + 1}${chaves.length > 1 ? ` de ${chaves.length}` : ''}</span><span>${chaves.length > 1 ? 'Se paga al recibirlo' : 'Un solo envío'}</span></div>`;
    itens.forEach(([l, k]) => {
      const p = PROD[l.id], o = p.ofs[l.q - 1], prox = p.ofs[l.q];
      h += `<div class="gv-item"><img src="${p.img}" alt=""><div><b>${esc(p.nome)}</b><small>${esc(o.rotulo)}${o.unidades > 1 ? ` · ${pesos(o.cada)} c/u` : ''}</small>
<div class="gv-linha"><span class="gv-qtd"><button type="button" data-gv-menos="${k}" aria-label="Uno menos">${IC.menos}</button><span>${l.n}</span><button type="button" data-gv-mas="${k}" aria-label="${prox && l.n === 1 ? `Cambiar a ${esc(prox.curto)}` : 'Agregar otro igual'}">${IC.mas}</button></span><span class="gv-preco">${pesos(precoLinha(l))}</span></div>
<button type="button" class="gv-tira" data-gv-tira="${k}">Quitar</button></div></div>`;
      if (prox) h += `<div class="gv-sug"><span>Con «${esc(prox.curto)}» pagas ${pesos(prox.preco)}${prox.unidades > 1 ? ` (${pesos(prox.cada)} c/u)` : ''}.</span><button type="button" data-gv-sobe="${k}">Cambiar</button></div>`;
    });
    h += `<div class="gv-pac-pe"><span>Pagas en la puerta</span><b>${pesos(sub)}</b></div></section>`;
  });
  const noCarro = new Set(CARRO.map(l => l.id));
  const canto1 = PROD[CARRO[0].id].canto;
  const sm = DADOS.produtos.filter(p => !noCarro.has(p.id)).sort((a, b) => (b.canto === canto1) - (a.canto === canto1)).slice(0, 3);
  if (sm.length) h += `<div class="gv-sumale"><h3>Súmale algo</h3>${sm.map(p => `<div class="gv-sm"><img src="${p.img}" alt=""><span><b>${esc(p.nome)}</b><small>${pesos(p.preco)} · ${pacs[p.pac] ? 'mismo paquete' : 'llega en otro paquete'}</small></span><button type="button" data-gv-add="${p.id}" aria-label="Agregar ${esc(p.nome)}">${IC.mas}</button></div>`).join('')}</div>`;
  corpo.innerHTML = h;
  const tot = CARRO.reduce((a, l) => a + precoLinha(l), 0);
  pe.innerHTML = `<div class="gv-tot"><span>Total</span><b>${pesos(tot)}</b></div><p>${chaves.length > 1 ? `Llega en ${chaves.length} paquetes; pagas cada uno al recibirlo.` : 'Pagas al recibir, en la puerta.'} ${esc(DADOS.envio.cliente)}.<span class="so-notas"> Envío gratis a ciudades principales <span class="conf m">por confirmar</span></span></p><button type="button" class="btn btn-acao btn-g" data-gv-segue>Continuar · pago al recibir${IC.flecha}</button>`;
}
function abreCarro() {
  const g = $('[data-gaveta]');
  pintaCarro();
  $('[data-veu]').hidden = false;
  g.classList.add('aberta'); g.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
  setTimeout(() => g.focus(), 50);
}
function fechaCarro() {
  const g = $('[data-gaveta]');
  if (!g.classList.contains('aberta')) return;
  g.classList.remove('aberta'); g.setAttribute('aria-hidden', 'true');
  $('[data-veu]').hidden = true;
  document.body.style.overflow = '';
  $('.cab-carro').focus({ preventScroll: true });
}
$('[data-abre-carro]').addEventListener('click', abreCarro);
$('[data-veu]').addEventListener('click', () => { fechaCarro(); fechaPedido(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') { fechaCarro(); fechaPedido(); } });
document.addEventListener('click', e => {
  const t = e.target.closest('[data-fecha-carro],[data-gv-menos],[data-gv-mas],[data-gv-tira],[data-gv-sobe],[data-gv-add],[data-gv-segue],[data-gv-volta],[data-add],[data-pedir],[data-carrinho],[data-abre-pedido]');
  if (!t) return;
  const d = t.dataset;
  if ('fechaCarro' in d) { fechaCarro(); return; }
  if ('add' in d) { const p = PROD[d.add]; adiciona(p.id, p.pre, t.closest('.card,.ps-linha') ? $('img', t.closest('.card,.ps-linha')) : t); toast(`${p.nome}: en tu carrito`); return; }
  if ('pedir' in d) { abrePedido(d.pedir); return; }
  if ('abrePedido' in d) { if (d.q) escolheOferta(d.abrePedido, +d.q); abrePedido(d.abrePedido); return; }
  if ('carrinho' in d) { const pid = d.carrinho; adiciona(pid, ofertaSel(pid), $(`section[data-rota="p-${pid}"] .gal-sl img`) || t); setTimeout(abreCarro, REDUZ ? 0 : 520); return; }
  if ('gvMenos' in d) desce(+d.gvMenos);
  else if ('gvMas' in d) sobe(+d.gvMas);
  else if ('gvTira' in d) CARRO.splice(+d.gvTira, 1);
  else if ('gvSobe' in d) { const l = CARRO[+d.gvSobe]; const ja = CARRO.find(x => x.id === l.id && x.q === l.q + 1); if (ja) { ja.n++; CARRO.splice(+d.gvSobe, 1); } else l.q++; }
  else if ('gvAdd' in d) { const p = PROD[d.gvAdd]; CARRO.push({ id: p.id, q: p.pre, n: 1 }); }
  else if ('gvSegue' in d) { abrePedidoCarro(); return; }
  else if ('gvVolta' in d) { pintaCarro(); return; }
  salvaCarro(); pintaCarro();
});
/* síntese 4: no celular a ficha técnica dentro de «¿Te sirve?» começa fechada (economiza altura; o resumo fica à vista) */
if (innerWidth < 680) $$('[data-ficha]').forEach(d => { d.open = false; });
/* ---------------------------------------------------------------- gaveta de pedido (estilo Releasit, nada é enviado) */
let pdAtual = null;
/* revisão 2 (I4): o mesmo formulário no pedido do produto e no do carrinho; nada vazio passa e o celular é colombiano de 10 dígitos */
const MSG_CAMPO = { nome: 'Escribe tu nombre y apellido.', cel: 'Escribe tu celular de 10 dígitos.', dep: 'Elige tu departamento.', cidade: 'Escribe tu ciudad o municipio.', dir: 'Escribe tu dirección.' };
/* síntese 4 (item 5): os 8 formulários Releasit/EasySell observados pedem Departamento como obrigatório; 32 departamentos + Bogotá D.C. */
const DEPTOS = ['Amazonas', 'Antioquia', 'Arauca', 'Atlántico', 'Bogotá D.C.', 'Bolívar', 'Boyacá', 'Caldas', 'Caquetá', 'Casanare', 'Cauca', 'Cesar', 'Chocó', 'Córdoba', 'Cundinamarca', 'Guainía', 'Guaviare', 'Huila', 'La Guajira', 'Magdalena', 'Meta', 'Nariño', 'Norte de Santander', 'Putumayo', 'Quindío', 'Risaralda', 'San Andrés y Providencia', 'Santander', 'Sucre', 'Tolima', 'Valle del Cauca', 'Vaupés', 'Vichada'];
function camposPedido(pre) {
  const campo = (id, rot, tipo = 'text', extra = '', ac = 'off') => `<label class="gv-campo" for="${pre}-${id}"><span>${rot}</span><input id="${pre}-${id}" name="${id}" type="${tipo}" autocomplete="${ac}" ${extra}></label>`;
  const dep = `<label class="gv-campo" for="${pre}-dep"><span>Departamento</span><select id="${pre}-dep" name="dep" required autocomplete="address-level1"><option value="">Elige tu departamento</option>${DEPTOS.map(d => `<option>${d}</option>`).join('')}</select></label>`;
  return campo('nome', 'Nombre y apellido', 'text', 'required minlength="3"', 'name')
    + campo('cel', 'Celular (WhatsApp)', 'tel', 'required inputmode="numeric" pattern="3[0-9]{9}" placeholder="3001234567"', 'tel-national')
    + dep
    + campo('cidade', 'Ciudad o municipio', 'text', 'required minlength="3"', 'address-level2')
    + campo('dir', 'Dirección', 'text', 'required minlength="5"', 'street-address')
    + campo('ref', 'Barrio o referencia (opcional)');
}
const envioLinha = () => `<p class="pd-env pd-env-ok">${IC.camion}<span>${esc(DADOS.envio.cliente)}. ${esc(DADOS.envio.plazo)}</span></p>`;
/* o que o cliente digitou, de volta na tela de confirmação (nada é enviado) */
function dadosForm(form) {
  const v = n => esc((form.elements[n].value || '').trim());
  const dir = v('dir') + (v('ref') ? ` · ${v('ref')}` : '');
  return [['Nombre', v('nome')], ['Celular', v('cel')], ['Dirección', dir], ['Ciudad y departamento', `${v('cidade')}, ${v('dep')}`]];
}
function ligaForm(form, aoConfirmar) {
  const cel = form.elements.cel;
  cel.addEventListener('input', () => { let v = cel.value.replace(/\D/g, ''); if (v.length > 10 && v.startsWith('57')) v = v.slice(2); v = v.slice(0, 10); if (v !== cel.value) cel.value = v; });
  const obrig = $$('input[required],select[required]', form);
  obrig.forEach(inp => ['input', 'change'].forEach(ev => inp.addEventListener(ev, () => { inp.setCustomValidity(''); inp.classList.remove('erro'); })));
  form.addEventListener('submit', ev => {
    ev.preventDefault();
    obrig.forEach(inp => { inp.setCustomValidity(''); if (!inp.value.trim()) inp.value = ''; });
    let ok = true;
    obrig.forEach(inp => { const v = inp.checkValidity(); inp.classList.toggle('erro', !v); if (!v) { ok = false; inp.setCustomValidity(MSG_CAMPO[inp.name] || 'Completa este campo.'); } });
    if (!ok) { form.reportValidity(); return; }
    aoConfirmar(dadosForm(form));
  });
}
const okPedido = (volta, pedido, dados) => `<div class="pd-ok">${IC.mano}<h3>Así se vería la confirmación</h3><p class="gv-aviso">Vista previa: no se envía ningún dato.</p>
<dl class="pd-dados">${[...pedido, ...dados].map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>
<p>En la tienda real, te escribimos por WhatsApp para confirmar el pedido y la dirección antes de despachar. En esta vista previa no se guardó ni se envió nada.</p><button type="button" class="btn btn-sec btn-g" data-fecha-pedido>${volta}</button></div>`;
function pintaPedido(pid) {
  const p = PROD[pid], q = ofertaSel(pid), o = p.ofs[q - 1];
  const ofs = p.ofs.length > 1 ? `<fieldset class="pd-ofs"><legend>Elige cuántos</legend>${p.ofs.map(x => `<label class="pd-of${x.q === q ? ' on' : ''}"><input type="radio" name="pd-of" value="${x.q}"${x.q === q ? ' checked' : ''}><span><b>${esc(x.rotulo)}</b>${x.q > 1 ? `<small>Ahorras ${pesos(x.ahorro)}</small>` : ''}</span><strong>${pesos(x.preco)}</strong></label>`).join('')}</fieldset>` : '';
  $('[data-pd-corpo]').innerHTML = `<div class="pd-res"><img src="${p.img}" alt=""><div><b>${esc(p.nome)}</b><small>${esc(o.rotulo)}</small></div></div>
${ofs}${p.napa ? `<p class="pd-napa">${IC.caja}<span><b>Ñapa:</b> ${esc(p.napa)}</span></p>` : ''}
<form class="gv-form pd-form" data-pd-form novalidate><h3>Tus datos para el envío</h3>
<p class="gv-aviso">Vista previa: no se envía ningún dato.</p>
${camposPedido('pd')}
<dl class="pd-resumo"><div><dt>Pides</dt><dd>${esc(o.rotulo)}</dd></div>${o.unidades > 1 ? `<div><dt>Precio c/u</dt><dd>${pesos(o.cada)}</dd></div>` : ''}${o.ahorro > 0 ? `<div><dt>Ahorras</dt><dd>${pesos(o.ahorro)}</dd></div>` : ''}</dl>
${envioLinha()}
<div class="pd-tot"><span>Pagas al recibir</span><b>${pesos(o.preco)}</b></div>
<p class="pd-env so-notas">Envío gratis a ciudades principales <span class="conf m">por confirmar</span></p>
<button type="submit" class="btn btn-acao btn-g">Confirmar pedido · pago al recibir${IC.flecha}</button>
<ol class="gv-passos"><li>Te escribimos por WhatsApp para confirmar el pedido y la dirección antes de despachar.</li><li>Recibes y pagas en la puerta, en efectivo.</li></ol></form>`;
  $$('input[name="pd-of"]').forEach(r => r.addEventListener('change', () => { escolheOferta(pid, +r.value); pintaPedido(pid); }));
  ligaForm($('[data-pd-form]'), dados => { $('[data-pd-corpo]').innerHTML = okPedido('Volver al producto', [['Pedido', `${esc(p.nome)} · ${esc(o.rotulo)}`], ['Pagas al recibir', pesos(o.preco)]], dados); });
}
/* carrinho → mesma gaveta de pedido: resumo por paquete, total a pagar no recebimento e os mesmos campos */
function pintaPedidoCarro() {
  const pacs = {};
  CARRO.forEach(l => { const pac = PROD[l.id].pac; (pacs[pac] = pacs[pac] || []).push(l); });
  const chaves = Object.keys(pacs), n = chaves.length;
  const tot = CARRO.reduce((a, l) => a + precoLinha(l), 0);
  const res = chaves.map((pac, j) => {
    const itens = pacs[pac], sub = itens.reduce((a, l) => a + precoLinha(l), 0);
    return `<section class="gv-pac pd-pac"><div class="gv-pac-cab"><span>Paquete ${j + 1}${n > 1 ? ` de ${n}` : ''}</span><span>${n > 1 ? 'Se paga al recibirlo' : 'Un solo envío'}</span></div>`
      + itens.map(l => { const p = PROD[l.id], o = p.ofs[l.q - 1]; return `<div class="pd-res pd-res-l"><img src="${p.img}" alt=""><div><b>${esc(p.nome)}</b><small>${esc(o.rotulo)}${l.n > 1 ? ` × ${l.n}` : ''}</small></div><span class="pd-res-p">${pesos(precoLinha(l))}</span></div>`; }).join('')
      + `<div class="gv-pac-pe"><span>Pagas en la puerta</span><b>${pesos(sub)}</b></div></section>`;
  }).join('');
  $('[data-pd-corpo]').innerHTML = `<h3 class="pd-res-tit">Tu pedido</h3>${res}
<form class="gv-form pd-form" data-pd-form novalidate><h3>Tus datos para el envío</h3>
<p class="gv-aviso">Vista previa: no se envía ningún dato.</p>
${camposPedido('pc')}
${envioLinha()}
<div class="pd-tot"><span>${n > 1 ? `Pagas al recibir · ${n} paquetes` : 'Pagas al recibir'}</span><b>${pesos(tot)}</b></div>
${n > 1 ? `<p class="pd-env">Llega en ${n} paquetes; pagas cada uno al recibirlo.</p>` : ''}
<button type="submit" class="btn btn-acao btn-g">Confirmar pedido · pago al recibir${IC.flecha}</button>
<button type="button" class="link-btn pd-volta" data-pd-volta-carro>Volver al carrito</button>
<ol class="gv-passos"><li>Te escribimos por WhatsApp para confirmar el pedido y la dirección antes de despachar.</li><li>Recibes y pagas en la puerta, en efectivo. Si son varios paquetes, pagas cada uno al recibirlo.</li></ol></form>`;
  ligaForm($('[data-pd-form]'), dados => {
    const linhas = CARRO.map(l => { const p = PROD[l.id], o = p.ofs[l.q - 1]; return ['Pedido', `${esc(p.nome)} · ${esc(o.rotulo)}${l.n > 1 ? ` × ${l.n}` : ''} · ${pesos(precoLinha(l))}`]; });
    const porPac = n > 1 ? chaves.map((pac, j) => [`Paquete ${j + 1}`, `${pesos(pacs[pac].reduce((a, l) => a + precoLinha(l), 0))} al recibirlo`]) : [];
    $('[data-pd-corpo]').innerHTML = okPedido('Volver a la tienda', [...linhas, ...porPac, [n > 1 ? `Total · ${n} paquetes` : 'Pagas al recibir', pesos(tot)]], dados);
    CARRO = []; salvaCarro(); pintaCarro();  // revisão 4 (M5): pedido confirmado, carrinho vazio
  });
}
function abrePedidoCarro() {
  if (!CARRO.length) return;
  fechaCarro();
  pdAtual = null; pintaPedidoCarro();
  const g = $('[data-pedido]');
  $('[data-veu]').hidden = false;
  g.classList.add('aberta'); g.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
  setTimeout(() => g.focus(), 50);
}
document.addEventListener('click', e => { if (e.target.closest('[data-pd-volta-carro]')) { fechaPedido(); abreCarro(); } });
function abrePedido(pid) {
  if (!PROD[pid]) return;
  fechaCarro();
  pdAtual = pid; pintaPedido(pid);
  const g = $('[data-pedido]');
  $('[data-veu]').hidden = false;
  g.classList.add('aberta'); g.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
  setTimeout(() => g.focus(), 50);
}
function fechaPedido() {
  const g = $('[data-pedido]');
  if (!g || !g.classList.contains('aberta')) return;
  g.classList.remove('aberta'); g.setAttribute('aria-hidden', 'true');
  $('[data-veu]').hidden = true;
  document.body.style.overflow = '';
}
document.addEventListener('click', e => { if (e.target.closest('[data-fecha-pedido]')) fechaPedido(); });

/* ---------------------------------------------------------------- slots de vídeo (20/12): tocam ao entrar na tela e pausam ao sair */
seguro('vslots', () => {
  const slots = $$('[data-vslot]');
  if (!slots.length) return;
  const naTela = new Map();
  const roda = s => {
    const sl = s.closest('.gal-sl');
    const ok = !document.hidden && naTela.get(s) && !s._pausa && (!sl || sl.classList.contains('atual'));
    s.classList.toggle('toca', !!ok);
    const v = $('video', s);
    if (v) { if (ok) { const pr = v.play(); if (pr && pr.catch) pr.catch(() => { }); } else if (!v.paused) v.pause(); }
    const b = $('[data-vs-play]', s);
    if (b) { b.innerHTML = ok ? IC.pausa : IC.play; b.setAttribute('aria-label', ok ? 'Pausar' : 'Reproducir'); }
  };
  const io = new IntersectionObserver(es => es.forEach(e => { naTela.set(e.target, e.isIntersecting); roda(e.target); }), { threshold: .5 });
  slots.forEach(s => {
    const real = !!$('video', s);
    s._pausa = REDUZ;
    if (REDUZ && !real) { const b = $('[data-vs-play]', s); if (b) b.hidden = true; }
    io.observe(s);
  });
  const todos = () => slots.forEach(roda);
  document.addEventListener('lojao:gal', todos);
  document.addEventListener('lojao:rota', todos);
  document.addEventListener('visibilitychange', todos);
  document.addEventListener('click', e => {
    const p = e.target.closest('[data-vs-play]');
    if (p) { const s = p.closest('[data-vslot]'); s._pausa = s.classList.contains('toca'); if (!s._pausa) naTela.set(s, true); roda(s); return; }
    const m = e.target.closest('[data-vs-som]');
    if (m) {
      const v = $('video', m.closest('[data-vslot]')); if (!v) return;
      v.muted = !v.muted;
      m.innerHTML = v.muted ? IC.mudo : IC.sonido;
      m.setAttribute('aria-pressed', String(!v.muted));
      m.setAttribute('aria-label', v.muted ? 'Activar sonido' : 'Silenciar');
    }
  });
});

/* ---------------------------------------------------------------- banners: revelação e parallax leve */
seguro('revela', () => {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('viu'); io.unobserve(e.target); } }), { threshold: .18, rootMargin: '0px 0px -6% 0px' });
  $$('[data-revela]').forEach(el => { if (REDUZ) el.classList.add('viu'); else io.observe(el); });
  if (REDUZ) return;
  let pedido = false;
  const move = () => {
    pedido = false;
    const h = innerHeight;
    $$(`section[data-rota="${rotaAtual}"] [data-parallax]`).forEach(img => {
      const r = img.parentNode.getBoundingClientRect();
      if (r.bottom < 0 || r.top > h) return;
      const t = ((r.top + r.height / 2) - h / 2) / h;
      img.style.transform = `translate3d(0,${(t * -7).toFixed(2)}%,0) scale(1.14)`;
    });
  };
  addEventListener('scroll', () => { if (!pedido) { pedido = true; requestAnimationFrame(move); } }, { passive: true });
  document.addEventListener('lojao:rota', () => requestAnimationFrame(move));
  move();
});

contador();

/* ---------------------------------------------------------------- tábua: elige la zona */
const ZONAS = {
  rojo: { nome: 'Pecho', cor: '#E5342B', c: [110, 118], a: -28, ex: [['Flexión con mangos en rojo', '3 × 10 · descanso 45 s'], ['Flexión lenta (3 s al bajar)', '3 × 8'], ['Flexión con pausa abajo', '2 × 8']] },
  azul: { nome: 'Hombros', cor: '#1E6BFF', c: [205, 132], a: 50, ex: [['Flexión pica (cadera arriba)', '3 × 8 · descanso 45 s'], ['Flexión con mangos en azul', '3 × 10'], ['Plancha con toque de hombro', '3 × 20 s']] },
  amarillo: { nome: 'Espalda', cor: '#FFD22E', c: [150, 200], a: 35, ex: [['Nadador boca abajo, brazos en W', '3 × 12 · descanso 45 s'], ['Flexión con mangos en amarillo', '3 × 10'], ['Superman en el piso', '3 × 20 s']] },
  verde: { nome: 'Tríceps', cor: '#19A85B', c: [225, 200], a: -42, ex: [['Flexión cerrada en verde', '3 × 10 · descanso 45 s'], ['Fondos en una silla', '3 × 10'], ['Flexión diamante con rodillas apoyadas', '3 × 8']] }
};
const pontas = (z, espelho) => {
  const r = Math.PI / 180 * z.a, dx = Math.cos(r) * 62, dy = Math.sin(r) * 62;
  let p = [[z.c[0] - dx, z.c[1] - dy], [z.c[0] + dx, z.c[1] + dy]];
  if (espelho) p = p.map(([x, y]) => [320 - x, y]);
  return p;
};
function svgMeia(espelho) {
  const borda = espelho
    ? '<path d="M4 10H300Q316 10 316 26V274Q316 290 300 290H4Z" fill="#1B1B1E" stroke="#050505" stroke-width="4"/>'
    : '<path d="M316 10H20Q4 10 4 26V274Q4 290 20 290H316Z" fill="#1B1B1E" stroke="#050505" stroke-width="4"/>';
  let bandas = '', furos = '';
  Object.entries(ZONAS).forEach(([k, z]) => {
    const [a, b] = pontas(z, espelho);
    bandas += `<path class="banda" data-banda="${k}" d="M${a[0].toFixed(1)} ${a[1].toFixed(1)}L${b[0].toFixed(1)} ${b[1].toFixed(1)}" stroke="${z.cor}" stroke-width="32" stroke-linecap="round"/>`;
    [a, b].forEach(p => { furos += `<g class="banda" data-banda="${k}"><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="12" fill="#0B0B0B" stroke="${z.cor}" stroke-width="4"/><circle class="furo" data-furo="${k}" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="19" fill="none" stroke="#fff" stroke-width="3" opacity="0"/></g>`; });
  });
  const dob = espelho ? '<path d="M8 40V260" stroke="#3A3A3E" stroke-width="3" stroke-dasharray="6 8"/>' : '';
  const manija = '<g class="manija" style="transform:translate(160px,44px)"><rect x="-78" y="-15" width="156" height="30" rx="13" fill="#0E0E0E" stroke="#333" stroke-width="2"/><circle cx="-63" cy="0" r="11" fill="#262626"/><circle cx="63" cy="0" r="11" fill="#262626"/><rect x="-42" y="-11" width="84" height="22" rx="11" fill="#FF4A1C"/><path d="M-28 -4H28M-28 4H28" stroke="#B8300F" stroke-width="2"/></g>';
  return `<svg viewBox="0 0 320 300" aria-hidden="true">${borda}${dob}${bandas}${furos}${manija}</svg>`;
}
function svgCorpo() {
  const figura = (x0, costas) => {
    const cx = x0 + 80;
    let s = `<g><circle class="silh" cx="${cx}" cy="34" r="20"/><path class="silh" d="M${cx - 44} 70Q${cx} 52 ${cx + 44} 70L${cx + 40} 190Q${cx} 200 ${cx - 40} 190Z"/>
<path class="silh" d="M${cx - 46} 72L${cx - 64} 170L${cx - 52} 174L${cx - 34} 92Z"/><path class="silh" d="M${cx + 46} 72L${cx + 64} 170L${cx + 52} 174L${cx + 34} 92Z"/>
<path class="silh" d="M${cx - 38} 192L${cx - 34} 310L${cx - 12} 310L${cx - 4} 200Z"/><path class="silh" d="M${cx + 38} 192L${cx + 34} 310L${cx + 12} 310L${cx + 4} 200Z"/>`;
    if (!costas) {
      s += `<ellipse class="musc" data-musc="rojo" style="--z:${ZONAS.rojo.cor}" cx="${cx - 18}" cy="92" rx="19" ry="14"/><ellipse class="musc" data-musc="rojo" style="--z:${ZONAS.rojo.cor}" cx="${cx + 18}" cy="92" rx="19" ry="14"/>`;
      s += `<ellipse class="musc" data-musc="azul" style="--z:${ZONAS.azul.cor}" cx="${cx - 46}" cy="78" rx="11" ry="13"/><ellipse class="musc" data-musc="azul" style="--z:${ZONAS.azul.cor}" cx="${cx + 46}" cy="78" rx="11" ry="13"/>`;
    } else {
      s += `<path class="musc" data-musc="amarillo" style="--z:${ZONAS.amarillo.cor}" d="M${cx - 34} 76Q${cx} 66 ${cx + 34} 76L${cx + 26} 150Q${cx} 160 ${cx - 26} 150Z"/>`;
      s += `<ellipse class="musc" data-musc="azul" style="--z:${ZONAS.azul.cor}" cx="${cx - 46}" cy="78" rx="11" ry="13"/><ellipse class="musc" data-musc="azul" style="--z:${ZONAS.azul.cor}" cx="${cx + 46}" cy="78" rx="11" ry="13"/>`;
      s += `<ellipse class="musc" data-musc="verde" style="--z:${ZONAS.verde.cor}" cx="${cx - 54}" cy="112" rx="8" ry="20" transform="rotate(12 ${cx - 54} 112)"/><ellipse class="musc" data-musc="verde" style="--z:${ZONAS.verde.cor}" cx="${cx + 54}" cy="112" rx="8" ry="20" transform="rotate(-12 ${cx + 54} 112)"/>`;
    }
    return s + `<text x="${cx}" y="326" text-anchor="middle">${costas ? 'espalda' : 'frente'}</text></g>`;
  };
  return figura(0, false) + figura(180, true);
}
$$('[data-tabla-demo]').forEach(raiz => seguro('tabla', () => {
  const tb = $('[data-tb]', raiz), msg = $('[data-tb-msg]', raiz), palco = $('[data-tb-palco]', raiz), corpo = $('[data-corpo]', raiz), rut = $('[data-zd-rutina]', raiz);
  const [esq, dir] = $$('[data-meia]', raiz);
  corpo.innerHTML = svgCorpo();
  esq.innerHTML = `<div class="frente">${svgMeia(false)}</div>`;
  dir.innerHTML = `<div class="frente">${svgMeia(true)}</div><div class="verso"></div>`;
  let g = null;
  palco.addEventListener('pointerdown', e => { if (e.button > 0) return; g = { x: e.clientX, y: e.clientY, rx: +(tb.dataset.rx || 22), ry: +(tb.dataset.ry || 0), mov: false }; });
  palco.addEventListener('pointermove', e => {
    if (!g) return;
    const dx = e.clientX - g.x, dy = e.clientY - g.y;
    if (!g.mov && Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(dy)) { g.mov = true; tb.classList.add('arrasta'); try { palco.setPointerCapture(e.pointerId); } catch (_) { } }
    if (!g.mov) return;
    const rx = Math.max(4, Math.min(58, g.rx - dy * .25)), ry = Math.max(-40, Math.min(40, g.ry + dx * .25));
    tb.dataset.rx = rx; tb.dataset.ry = ry;
    tb.style.setProperty('--rx', rx + 'deg'); tb.style.setProperty('--ry', ry + 'deg');
  });
  const solta = () => { g = null; tb.classList.remove('arrasta'); };
  palco.addEventListener('pointerup', solta); palco.addEventListener('pointercancel', solta);
  const plural = { amarillo: 'amarillos', verde: 'verdes', azul: 'azules', rojo: 'rojos' };
  function escolhe(k) {
    const z = ZONAS[k];
    tb.classList.add('foco');
    $$('.banda', tb).forEach(b => b.classList.toggle('on', b.dataset.banda === k));
    $$('.furo', tb).forEach(f => { const on = f.dataset.furo === k; f.setAttribute('opacity', on ? '1' : '0'); f.classList.toggle('furo-on', on); });
    [false, true].forEach((espelho, i) => {
      const [a, b] = pontas(z, espelho);
      const cx = (a[0] + b[0]) / 2, cy = (a[1] + b[1]) / 2, ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
      $('.manija', [esq, dir][i]).style.transform = `translate(${cx.toFixed(1)}px,${cy.toFixed(1)}px) rotate(${ang.toFixed(1)}deg)`;
    });
    $$('.musc', corpo).forEach(m => m.classList.toggle('on', m.dataset.musc === k));
    $$('[data-zona]', raiz).forEach(b => b.setAttribute('aria-pressed', b.dataset.zona === k));
    if (tb.classList.contains('dobrada')) { tb.classList.remove('dobrada'); $('[data-dobra]', raiz).setAttribute('aria-pressed', 'false'); }
    msg.textContent = `${z.nome}: mangos en los huecos ${plural[k]}.`;
    rut.innerHTML = `<h3>Rutina · ${z.nome}</h3>` + z.ex.map(([n, s], i) => `<div class="zd-ex" style="--z:${z.cor}"><span>${i + 1}</span><div>${esc(n)}<small>${esc(s)}</small></div></div>`).join('');
  }
  $$('[data-zona]', raiz).forEach(b => b.addEventListener('click', () => escolhe(b.dataset.zona)));
  $('[data-dobra]', raiz).addEventListener('click', e => {
    const on = !tb.classList.contains('dobrada');
    tb.classList.toggle('dobrada', on); e.currentTarget.setAttribute('aria-pressed', on);
    msg.textContent = on ? 'Doblada, ocupa menos espacio.' : 'Abierta. Toca una zona.';
  });
}));

/* tu rutina de 10 minutos */
$$('[data-rutina10]').forEach(raiz => seguro('rutina10', () => {
  const slots = $$('[data-r10-slots] li', raiz), play = $('[data-r10-play]', raiz), arco = $('[data-r10-arco]', raiz);
  const fase = $('[data-r10-fase]', raiz), seg = $('[data-r10-seg]', raiz), exTx = $('[data-r10-ex]', raiz), lista = $('[data-r10-lista]', raiz);
  const NIV = ['rodillas apoyadas', 'clásica', 'con pausa abajo'];
  let sel = [], nivel = 0, t = 0, tick = null, rodando = false;
  const TOTAL = 600;
  const blocos = () => Array.from({ length: 10 }, (_, i) => { const k = sel[i % 3], z = ZONAS[k]; return { k, nome: z.ex[Math.floor(i / 3) % 3][0], cor: z.cor }; });
  const fmt = s => Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  function pinta() {
    slots.forEach((li, i) => { const k = sel[i]; li.textContent = k ? ZONAS[k].nome : ''; li.classList.toggle('cheio', !!k); if (k) li.style.setProperty('--z', ZONAS[k].cor); });
    play.disabled = sel.length < 3;
    const bs = sel.length === 3 ? blocos() : [];
    const b = Math.min(9, Math.floor(t / 60)), dentro = t % 60;
    lista.innerHTML = bs.map((x, i) => `<li class="${i === b && t > 0 ? 'agora' : ''}"><span>${i + 1}. ${esc(x.nome)}</span><span>${ZONAS[x.k].nome}</span></li>`).join('');
    arco.setAttribute('stroke-dasharray', `${(t / TOTAL * 100).toFixed(2)} 100`);
    if (sel.length < 3) { fase.textContent = 'Listo'; seg.textContent = '10:00'; exTx.textContent = `Arma tus 3 zonas (${sel.length}/3)`; return; }
    if (t >= TOTAL) { fase.textContent = 'Terminaste'; seg.textContent = '0:00'; exTx.textContent = '10 minutos. Mañana, otra vez.'; return; }
    const trab = dentro < 40;
    fase.textContent = t === 0 && !rodando ? 'Listo' : trab ? 'Trabajo' : 'Descanso';
    seg.textContent = fmt(trab ? 40 - dentro : 60 - dentro);
    exTx.textContent = `${bs[b].nome} · ${NIV[nivel]}`;
  }
  $$('[data-r10-add]', raiz).forEach(b => b.addEventListener('click', () => { if (sel.length < 3) { sel.push(b.dataset.r10Add); pinta(); } }));
  $('[data-r10-limpa]', raiz).addEventListener('click', () => { sel = []; para(); t = 0; pinta(); });
  $$('[data-nivel]', raiz).forEach(b => b.addEventListener('click', () => { nivel = +b.dataset.nivel; $$('[data-nivel]', raiz).forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-checked', x === b); }); pinta(); }));
  function para() { rodando = false; clearInterval(tick); play.innerHTML = IC.play + '<span>Seguir</span>'; }
  play.addEventListener('click', () => {
    if (rodando) { para(); pinta(); return; }
    if (t >= TOTAL) t = 0;
    rodando = true; play.innerHTML = IC.pausa + '<span>Pausa</span>';
    tick = setInterval(() => { t++; if (t >= TOTAL) { para(); play.innerHTML = IC.play + '<span>Otra vez</span>'; } pinta(); }, 1000);
    pinta();
  });
  $('[data-r10-reset]', raiz).addEventListener('click', () => { para(); t = 0; play.innerHTML = IC.play + '<span>Empezar</span>'; pinta(); });
  pinta();
}));

/* peças da caixa */
const PECAS = {
  tabla: '<rect x="8" y="18" width="50" height="54" rx="6" fill="#1B1B1E"/><rect x="62" y="18" width="50" height="54" rx="6" fill="#1B1B1E"/><path d="M16 30l30 10M20 56l26-8M74 40l30-10M74 48l26 8" stroke-width="7" stroke-linecap="round" stroke="#E5342B"/><path d="M60 22v46" stroke="#555" stroke-dasharray="3 4"/>',
  mango: '<rect x="14" y="36" width="92" height="20" rx="9" fill="#111"/><rect x="38" y="38" width="44" height="16" rx="8" fill="#FF4A1C"/><circle cx="22" cy="46" r="7" fill="#333"/><circle cx="98" cy="46" r="7" fill="#333"/>',
  banda: '<path d="M14 46C14 20 50 20 60 46S106 72 106 46" fill="none" stroke="#19A85B" stroke-width="6" stroke-linecap="round"/><rect x="6" y="38" width="16" height="18" rx="4" fill="#111"/><rect x="98" y="38" width="16" height="18" rx="4" fill="#111"/>',
  pad: '<ellipse cx="38" cy="56" rx="20" ry="8" fill="#333"/><ellipse cx="82" cy="56" rx="20" ry="8" fill="#333"/><ellipse cx="38" cy="52" rx="20" ry="8" fill="#555"/><ellipse cx="82" cy="52" rx="20" ry="8" fill="#555"/>'
};
$$('[data-peca]').forEach(s => { s.innerHTML = PECAS[s.dataset.peca] || ''; });
const ioPecas = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('viu'); ioPecas.unobserve(e.target); } }), { threshold: .2 });
$$('[data-pecas]').forEach(p => REDUZ ? p.classList.add('viu') : ioPecas.observe(p));

/* ---------------------------------------------------------------- cubos: jogo CSS 3D */
const COR_CUBO = { amarillo: '#FFD21E', azul: '#2E8BE6', verde: '#45C23B', rojo: '#EE3A33' };
const EMO = ['feliz', 'bravo', 'sorprendido', 'picaro'];
const EMO_NOME = { feliz: 'Feliz', bravo: 'Bravo', sorprendido: 'Sorprendido', picaro: 'Pícaro' };
const TR = 'stroke="#141414" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"';
const ROSTO = {
  feliz: `<g ${TR}><path d="M30 24l-6-10M50 20V8M70 24l6-10M130 24l-6-10M150 20V8M170 24l6-10" fill="none"/><ellipse cx="50" cy="58" rx="25" ry="29" fill="#fff"/><ellipse cx="150" cy="58" rx="25" ry="29" fill="#fff"/></g><circle cx="55" cy="64" r="10" fill="#141414"/><circle cx="155" cy="64" r="10" fill="#141414"/><g ${TR}><path d="M28 126Q100 150 172 126Q100 200 28 126Z" fill="#fff"/><path d="M64 135v18M100 138v24M136 135v18" fill="none" stroke-width="4"/></g>`,
  bravo: `<g ${TR}><circle cx="52" cy="66" r="23" fill="#fff"/><circle cx="148" cy="66" r="23" fill="#fff"/><path d="M18 26l66 24M182 26l-66 24" stroke-width="10" fill="none"/></g><circle cx="58" cy="70" r="10" fill="#141414"/><circle cx="142" cy="70" r="10" fill="#141414"/><path d="M46 172Q100 118 154 172" ${TR} stroke-width="8" fill="none"/>`,
  sorprendido: `<g ${TR}><path d="M20 16Q50 -2 80 16M120 16Q150 -2 180 16" fill="none"/><ellipse cx="50" cy="62" rx="27" ry="33" fill="#fff"/><ellipse cx="150" cy="62" rx="27" ry="33" fill="#fff"/></g><circle cx="50" cy="64" r="7" fill="#141414"/><circle cx="150" cy="64" r="7" fill="#141414"/><ellipse cx="100" cy="150" rx="24" ry="30" fill="#5A1414" ${TR}/>`,
  picaro: `<g ${TR} fill="none"><path d="M24 64Q50 38 78 64"/><circle cx="150" cy="58" r="24" fill="#fff"/><path d="M34 128Q100 182 166 128"/></g><circle cx="146" cy="62" r="10" fill="#141414"/><path d="M116 150Q124 190 150 176Q160 166 152 147" fill="#E8455B" ${TR} stroke-width="5"/>`
};
/* cada cubo mostra um quarto da cara: 0 = cima-esq, 1 = cima-dir, 2 = baixo-esq, 3 = baixo-dir */
const QUAD = ['0 0 100 100', '100 0 100 100', '0 100 100 100', '100 100 100 100'];
const rosto = (emo, vb = '0 0 200 200') => `<svg viewBox="${vb}" aria-hidden="true">${ROSTO[emo]}</svg>`;
const embaralha = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const fmtT = ms => (Math.max(0, ms) / 1000).toFixed(1) + ' s';

$$('[data-jogo]').forEach(raiz => seguro('cubos', () => {
  const cels = $$('.cubo-cel', raiz), cubos = $$('[data-cubo]', raiz);
  const carta = $('[data-jg-carta]', raiz), cartaN = $('[data-jg-carta-n]', raiz), placar = $('[data-jg-placar]', raiz), msg = $('[data-jg-msg]', raiz);
  const campana = $('[data-jg-campana]', raiz), fim = $('[data-jg-fim]', raiz), somBtn = $('[data-jg-som]', raiz);
  const S = { modo: 'solo', cor: 'azul', alvo: 0, perm: [], ang: [0, 0, 0, 0], t0: 0, pronto: false, timer: null, cartas: [], rodada: 0, tempos: [], jogador: 0, placarReta: [0, 0], tReta: [null, null], ativo: true, som: false };
  let actx = null;
  function ding() {
    if (!S.som) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      const t = actx.currentTime;
      [1318, 1976].forEach((f, i) => { const o = actx.createOscillator(), g = actx.createGain(); o.frequency.value = f; o.type = 'sine'; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.18 / (i + 1), t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + 1.2); o.connect(g).connect(actx.destination); o.start(t); o.stop(t + 1.3); });
    } catch (_) { }
  }
  function monta(c) {
    const el = cubos[c];
    cels[c].style.setProperty('--cc', COR_CUBO[S.cor]);
    let h = '';
    for (let i = 0; i < 4; i++) h += `<div class="face" data-f="${i}" style="transform:rotateY(${i * 90}deg) translateZ(calc(var(--cs) / 2))">${rosto(EMO[S.perm[c][i]], QUAD[c])}<span class="sh"></span></div>`;
    el.innerHTML = h;
    aplica(c, S.ang[c]);
  }
  function aplica(c, ang) {
    const el = cubos[c];
    el.style.setProperty('--ry', ang + 'deg');
    $$('.face[data-f]', el).forEach((f, i) => {
      const phi = (ang + 90 * i) * Math.PI / 180, cs = Math.cos(phi);
      f.classList.toggle('fc-frente', cs > .99);
      $('.sh', f).style.setProperty('--sh', (.5 * (1 - Math.max(0, cs))).toFixed(3));
    });
  }
  const frente = c => ((-Math.round(S.ang[c] / 90) % 4) + 4) % 4;
  function confere() {
    let todos = true;
    cubos.forEach((el, c) => {
      const ok = S.perm[c][frente(c)] === S.alvo;
      cels[c].classList.toggle('certo', ok);
      el.setAttribute('aria-label', `Cubo ${c + 1}: ${ok ? 'en su lugar' : 'gíralo'}`);
      if (!ok) todos = false;
    });
    S.pronto = todos;
    campana.classList.toggle('lista', todos && S.ativo);
    if (S.ativo) msg.textContent = todos ? '¡Ya está! Toca la campana.' : 'Arrastra o toca cada cubo hasta copiar la carta.';
  }
  function pintaPlacar() {
    const t = parado != null ? parado : S.t0 ? performance.now() - S.t0 : 0;
    if (S.modo === 'solo') {
      const soma = S.tempos.reduce((a, b) => a + b, 0) + t;
      placar.innerHTML = `<div>Carta ${Math.min(3, S.rodada + 1)} de 3</div><b>${fmtT(soma)}</b>`;
    } else {
      placar.innerHTML = `<div class="pl-linha">${[0, 1].map(j => `<span class="pl-j${S.jogador === j ? ' vez' : ''}">Jugador ${j + 1}: <b style="font-size:18px">${S.placarReta[j]}</b>${S.tReta[j] != null ? ` · ${fmtT(S.tReta[j])}` : ''}</span>`).join('')}</div><div>Ronda ${S.rodada + 1} · gana quien llegue a 2${S.t0 ? ` · ${fmtT(t)}` : ''}</div>`;
    }
  }
  function relogio(liga) { clearInterval(S.timer); S.timer = null; if (liga) S.timer = setInterval(pintaPlacar, 100); }
  /* pausa: guarda o tempo já corrido e congela o placar; retoma de onde parou */
  let parado = null;
  function pausa() { if (!S.t0 || parado != null) return; parado = performance.now() - S.t0; relogio(false); pintaPlacar(); }
  function retoma() { if (parado == null) return; if (S.ativo && S.t0) { S.t0 = performance.now() - parado; relogio(true); } parado = null; }
  const visivel = () => document.body.dataset.rota === 'p-cubos' && document.visibilityState === 'visible' && naTela;
  let naTela = false;
  const confereRelogio = () => { if (visivel()) retoma(); else pausa(); };
  new IntersectionObserver(es => { es.forEach(e => { naTela = e.isIntersecting; }); confereRelogio(); }).observe(raiz);
  document.addEventListener('visibilitychange', confereRelogio);
  document.addEventListener('lojao:rota', confereRelogio);
  function sorteia() {
    S.cor = embaralha(Object.keys(COR_CUBO))[0];
    S.alvo = S.cartas[S.rodada % S.cartas.length];
  }
  function embaralhaCubos() {
    S.perm = [0, 1, 2, 3].map(() => embaralha([0, 1, 2, 3]));
    S.ang = S.perm.map(p => { let k; do { k = Math.floor(Math.random() * 4); } while (p[((-k % 4) + 4) % 4] === S.alvo); return k * 90; });
  }
  function mostraCarta(anima) {
    const troca = () => {
      carta.innerHTML = `<div class="jg-carta-in" style="background:${COR_CUBO[S.cor]}">${rosto(EMO[S.alvo])}</div>`;
      cartaN.textContent = EMO_NOME[EMO[S.alvo]];
      cubos.forEach((el, c) => { el.classList.add('arrasta'); monta(c); });
      requestAnimationFrame(() => requestAnimationFrame(() => cubos.forEach(el => el.classList.remove('arrasta'))));
      confere(); pintaPlacar();
    };
    if (!anima || REDUZ) troca(); else { carta.classList.add('vira'); setTimeout(() => { troca(); carta.classList.remove('vira'); }, 260); }
  }
  function novaRodada(anima) { relogio(false); parado = null; fim.hidden = true; S.ativo = true; S.t0 = 0; sorteia(); embaralhaCubos(); mostraCarta(anima); }
  function inicia() {
    relogio(false); parado = null;
    S.cartas = embaralha([0, 1, 2, 3]); S.rodada = 0; S.tempos = []; S.jogador = 0; S.placarReta = [0, 0]; S.tReta = [null, null];
    novaRodada(false);
  }
  function arranca() { if (!S.t0 && S.ativo) { parado = null; S.t0 = performance.now(); relogio(true); } }
  function gira(c, delta) {
    if (!S.ativo) return;
    retoma(); arranca();
    S.ang[c] += delta; aplica(c, S.ang[c]);
    setTimeout(confere, REDUZ ? 0 : 200);
  }
  function campainha() {
    campana.classList.remove('toca'); void campana.offsetWidth; campana.classList.add('toca');
    ding();
    if (!S.ativo) return;
    if (!S.pronto) { msg.textContent = 'Todavía no: mira bien la carta.'; return; }
    const t = parado != null ? parado : S.t0 ? performance.now() - S.t0 : 0;
    relogio(false); S.ativo = false; S.t0 = 0; parado = null;
    campana.classList.remove('lista');
    carta.classList.remove('acertou'); void carta.offsetWidth; carta.classList.add('acertou');
    if (S.modo === 'solo') {
      S.tempos.push(t); S.rodada++;
      pintaPlacar();
      if (S.rodada < 3) { msg.textContent = ['¡Esa es!', '¡Otra más!'][S.rodada - 1]; setTimeout(() => novaRodada(true), REDUZ ? 300 : 1100); }
      else {
        const tot = S.tempos.reduce((a, b) => a + b, 0);
        fim.innerHTML = `<h4>Tres caras en ${fmtT(tot)}</h4><p>En la mesa es mejor: 16 cubos, tarjetas y una campana de verdad. Reta a alguien y mira quién es más rápido.</p><div class="acoes"><button type="button" class="btn btn-acao btn-s" data-rola-compra="cubos">Ver cuántos llevar</button><button type="button" class="btn btn-sec btn-s" data-jg-outra>Jugar otra vez</button></div>`;
        fim.hidden = false; msg.textContent = '';
      }
    } else {
      S.tReta[S.jogador] = t;
      pintaPlacar();
      if (S.jogador === 0) {
        msg.textContent = '';
        fim.innerHTML = `<h4>Jugador 1: ${fmtT(t)}</h4><p>Pasa el celular. Jugador 2 arma la misma carta.</p><div class="acoes"><button type="button" class="btn btn-acao btn-s" data-jg-vez>Listo, juega el 2</button></div>`;
        fim.hidden = false;
      } else {
        const [a, b] = S.tReta, gan = a <= b ? 0 : 1;
        S.placarReta[gan]++;
        const acabou = S.placarReta[gan] >= 2;
        fim.innerHTML = `<h4>${acabou ? `¡Gana el Jugador ${gan + 1}!` : `Ronda para el Jugador ${gan + 1}`}</h4><p>${fmtT(a)} contra ${fmtT(b)}. ${acabou ? 'En la mesa, la campana decide.' : 'Sigue la próxima carta.'}</p><div class="acoes">${acabou ? '<button type="button" class="btn btn-acao btn-s" data-rola-compra="cubos">Ver cuántos llevar</button><button type="button" class="btn btn-sec btn-s" data-jg-outra>Otra partida</button>' : '<button type="button" class="btn btn-acao btn-s" data-jg-prox>Siguiente ronda</button>'}</div>`;
        fim.hidden = false; S.jogador = 0; pintaPlacar();
      }
    }
  }
  fim.addEventListener('click', e => {
    if (e.target.closest('[data-jg-outra]')) inicia();
    else if (e.target.closest('[data-jg-vez]')) { S.jogador = 1; S.ativo = true; S.t0 = 0; embaralhaCubos(); cubos.forEach((el, c) => { el.classList.add('arrasta'); monta(c); }); requestAnimationFrame(() => requestAnimationFrame(() => cubos.forEach(el => el.classList.remove('arrasta')))); confere(); fim.hidden = true; pintaPlacar(); }
    else if (e.target.closest('[data-jg-prox]')) { S.rodada++; S.tReta = [null, null]; novaRodada(true); }
  });
  campana.addEventListener('click', campainha);
  $('[data-jg-reinicia]', raiz).addEventListener('click', inicia);
  somBtn.addEventListener('click', () => { S.som = !S.som; somBtn.setAttribute('aria-pressed', S.som); somBtn.innerHTML = (S.som ? IC.sonido : IC.mudo) + `<span>${S.som ? 'Sonido encendido' : 'Sonido apagado'}</span>`; if (S.som) ding(); });
  $$('[data-jg-modo]', raiz).forEach(b => b.addEventListener('click', () => {
    S.modo = b.dataset.jgModo;
    $$('[data-jg-modo]', raiz).forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-checked', x === b); });
    inicia();
  }));
  $$('[data-jg-gira]', raiz).forEach(b => b.addEventListener('click', () => gira(+b.dataset.jgGira, 90)));
  cubos.forEach((el, c) => {
    el.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowRight') { e.preventDefault(); gira(c, 90); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); gira(c, -90); }
    });
    let d = null;
    el.addEventListener('pointerdown', e => {
      if (e.button > 0 || !S.ativo) return;
      d = { x: e.clientX, a: S.ang[c], mov: false, w: el.offsetWidth || 100, hist: [[e.clientX, performance.now()]], cur: S.ang[c] };
      try { el.setPointerCapture(e.pointerId); } catch (_) { }
      el.classList.add('arrasta');
    });
    el.addEventListener('pointermove', e => {
      if (!d) return;
      const dx = e.clientX - d.x;
      if (Math.abs(dx) > 5) d.mov = true;
      d.hist.push([e.clientX, performance.now()]); if (d.hist.length > 5) d.hist.shift();
      d.cur = d.a + dx * (90 / d.w) * 1.1;
      aplica(c, d.cur);
    });
    const solta = () => {
      if (!d) return;
      el.classList.remove('arrasta');
      let alvo;
      if (!d.mov) alvo = d.a + 90;
      else {
        const h = d.hist, a0 = h[0], a1 = h[h.length - 1];
        const v = (a1[0] - a0[0]) / Math.max(16, a1[1] - a0[1]) * (90 / d.w) * 1.1;
        alvo = Math.round((d.cur + v * 45) / 90) * 90;
        if (alvo === d.a && Math.abs(d.cur - d.a) > 24) alvo = d.a + Math.sign(d.cur - d.a) * 90;
        alvo = Math.max(d.a - 180, Math.min(d.a + 180, alvo));
      }
      S.ang[c] = alvo; aplica(c, alvo); d = null;
      retoma(); arranca();
      setTimeout(confere, REDUZ ? 0 : 220);
    };
    el.addEventListener('pointerup', solta); el.addEventListener('pointercancel', solta);
  });
  inicia();
}));

/* ---------------------------------------------------------------- tour */
seguro('tour', () => {
  const passos = DADOS.tour, anel = $('[data-tour-anel]'), card = $('[data-tour-card]');
  let i = -1;
  function posiciona() {
    const p = passos[i]; if (!p) return;
    const el = $(`section[data-rota="${p.rota}"] ${p.sel}`) || $(p.sel);
    if (!el || !el.getClientRects().length) { anel.hidden = true; return; }
    const r = el.getBoundingClientRect();
    anel.hidden = false;
    const cw = document.documentElement.clientWidth, x0 = Math.max(2, r.left - 6), x1 = Math.min(cw - 2, r.right + 6);
    Object.assign(anel.style, { left: (x0 + scrollX) + 'px', top: (r.top + scrollY - 6) + 'px', width: (x1 - x0) + 'px', height: Math.min(r.height + 12, innerHeight * .8) + 'px' });
    if (innerWidth >= 680) {
      card.style.left = ''; card.style.right = '';
      const c = card.getBoundingClientRect(), a = { l: x0, r: x1, t: r.top - 6, b: r.top - 6 + Math.min(r.height + 12, innerHeight * .8) };
      const cruza = c.left < a.r && c.right > a.l && c.top < a.b && c.bottom > a.t;
      if (cruza) { card.style.left = '20px'; card.style.right = 'auto'; }
    }
  }
  function mostra(k) {
    i = k;
    const p = passos[i];
    if (!p) { fecha(); return; }
    if (rotaAtual !== p.rota) location.hash = p.rota;
    setTimeout(() => {
      const el = $(`section[data-rota="${p.rota}"] ${p.sel}`) || $(p.sel);
      if (el) {
        const r = el.getBoundingClientRect(), mob = innerWidth < 680;
        const y = r.top + scrollY - (mob ? 70 : Math.max(80, (innerHeight - Math.min(r.height, innerHeight * .7)) / 2 - 40));
        scrollTo({ top: Math.max(0, y), behavior: REDUZ ? 'auto' : 'smooth' });
      }
      setTimeout(posiciona, REDUZ ? 30 : 450);
    }, 60);
    card.hidden = false;
    card.innerHTML = `<h4>${esc(p.t)}</h4><p>${esc(p.o)}</p><div class="tour-nav"><span>${i + 1} / ${passos.length}</span>${i > 0 ? '<button type="button" data-tour-ant>Anterior</button>' : ''}<button type="button" data-tour-sai>Fechar</button><button type="button" class="pri" data-tour-prox>${i < passos.length - 1 ? 'Próximo' : 'Concluir'}</button></div>`;
    $('[data-tour-prox]', card).focus({ preventScroll: true });
  }
  function fecha() { i = -1; anel.hidden = true; card.hidden = true; $('[data-tour]').classList.remove('on'); }
  $('[data-tour]').addEventListener('click', e => { if (i >= 0) { fecha(); return; } e.currentTarget.classList.add('on'); fechaCarro(); mostra(0); });
  card.addEventListener('click', e => {
    if (e.target.closest('[data-tour-prox]')) mostra(i + 1);
    else if (e.target.closest('[data-tour-ant]')) mostra(i - 1);
    else if (e.target.closest('[data-tour-sai]')) fecha();
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && i >= 0) fecha(); });
  addEventListener('resize', () => { if (i >= 0) posiciona(); });
  addEventListener('scroll', () => { if (i >= 0) posiciona(); }, { passive: true });
});

rota();
