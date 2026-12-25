import { capacidadeMinima, distribuirAtributos, montarCibernetica, ordenarRelic, ordenarVantagens, pontosDe } from './motor.js';

const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const COR = { Corpo: 'corpo', Reflexos: 'reflexos', 'Inteligência': 'inteligencia', 'Habilidade Técnica': 'tecnica', Moral: 'moral', Relic: 'relic' };
const ABAS = [['roteiro', 'Roteiro'], ['cibernetica', 'Cibernética'], ['arsenal', 'Arsenal e hacks'], ['arvore', 'Vantagens'], ['veiculos', 'Veículos'], ['fontes', 'Fontes'], ['pendencias', 'Pendências']];
const PENDENCIAS = ['Confirmar os atributos atuais no jogo.', 'Conferir ranks e pré-requisitos na árvore do PS5.', 'Confirmar a capacidade cibernética máxima e ocupada.', 'Conferir armas obtidas e missões ainda disponíveis.', 'Testar veículos na mesma rota e registrar estabilidade.'];
const VAZIO = { perfil: { nivel: null, credibilidade: null, pontosAtributo: null, pontosVantagem: null, pontosRelic: null, capacidade: null, reset: 'unknown', atributos: {} }, estilo: '', concluidos: [], pendencias: [] };

let K, D, plano = null, aba = 'roteiro', prazo;

// ---------- arquivo data/perfil.json ----------
function estadoArquivo(estado, texto) { $('#salvo').dataset.estado = estado; $('#salvo').textContent = texto; }

function falha(texto) { $('#falha').hidden = false; $('#falha').innerHTML = texto; }

async function carregarPerfil() {
  const r = await fetch('/api/perfil');
  const corpo = await r.json();
  if (!r.ok) throw new Error(corpo.erro);
  return { ...VAZIO, ...corpo, perfil: { ...VAZIO.perfil, ...corpo.perfil, atributos: { ...corpo.perfil?.atributos } } };
}

function salvar() {
  clearTimeout(prazo);
  estadoArquivo('salvando', 'Salvando');
  prazo = setTimeout(async () => {
    try {
      const r = await fetch('/api/perfil', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(D) });
      if (!r.ok) throw new Error((await r.json()).erro);
      estadoArquivo('ok', 'Salvo em data/perfil.json');
    } catch (e) { estadoArquivo('erro', `Não salvou: ${e.message}`); }
  }, 300);
}

// ---------- cálculo ----------
function calcular() {
  const e = K.estilos[D.estilo], p = D.perfil;
  const completos = K.atributos.every(a => p.atributos[a] >= 3);
  if (!e || !completos) return null;
  const attr = distribuirAtributos(e.marcos, p.atributos, p.pontosAtributo || 0);
  const vant = ordenarVantagens(K.vantagens, e.nota, attr.atributos, p.pontosVantagem || 0, K.notaMinima);
  const relic = ordenarRelic(K.vantagens, e.relic, p.pontosRelic || 0);
  const compradas = new Set(vant.ordem.map(v => v.en));
  const estimada = p.capacidade == null;
  const capacidade = estimada ? capacidadeMinima(p.nivel || 1, attr.atributos, compradas.has('Renaissance Punk')) : p.capacidade;
  return { e, attr, vant, relic, compradas, estimada, capacidade, ciber: montarCibernetica(e.ciber, K.equipamento, compradas, capacidade) };
}

// ---------- perfil ----------
function montarAtributos() {
  $('#atributos').innerHTML = K.atributos.map((a, i) => `<div class="atributo" style="--cor:var(--${COR[a]})"><b id="r${i}">${a}</b>
    <div class="passo"><button type="button" data-soma="-1" data-attr="${a}" aria-label="Diminuir ${a}">−</button>
    <input id="a${i}" type="number" min="3" max="20" data-attr="${a}" aria-labelledby="r${i}">
    <button type="button" data-soma="1" data-attr="${a}" aria-label="Aumentar ${a}">+</button></div>
    <div class="pinos" aria-hidden="true">${Array.from({ length: 20 }, (_, n) => `<i class="${[4, 9, 15, 20].includes(n + 1) ? 'marco' : ''}"></i>`).join('')}</div></div>`).join('');
}

function pintarPerfil() {
  document.querySelectorAll('[data-campo]').forEach(c => { if (c !== document.activeElement) c.value = D.perfil[c.dataset.campo] ?? (c.tagName === 'SELECT' ? 'unknown' : ''); });
  const alvo = plano?.attr.atributos;
  document.querySelectorAll('.atributo').forEach((linha, i) => {
    const a = K.atributos[i], v = D.perfil.atributos[a] || 0, campo = linha.querySelector('input');
    if (campo !== document.activeElement) campo.value = v || '';
    linha.querySelectorAll('.pinos i').forEach((p, n) => { p.classList.toggle('tem', n < v); p.classList.toggle('ganha', !!alvo && n >= v && n < alvo[a]); });
  });
  pintarRadar(alvo);
}

function pintarRadar(alvo) {
  const cx = 165, cy = 138, R = 92, n = K.atributos.length;
  const ponto = (i, v) => { const t = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Math.cos(t) * R * v / 20, cy + Math.sin(t) * R * v / 20]; };
  const forma = f => K.atributos.map((a, i) => ponto(i, f(a)).map(x => x.toFixed(1)).join()).join(' ');
  const atual = D.perfil.atributos;
  $('#radar').innerHTML = [4, 9, 15, 20].map(v => `<polygon points="${forma(() => v)}" fill="none" stroke="var(--linha)"/>`).join('')
    + (alvo ? `<polygon points="${forma(a => alvo[a])}" fill="var(--acido)" fill-opacity=".14" stroke="var(--acido)" stroke-width="2" stroke-dasharray="5 4"/>` : '')
    + `<polygon points="${forma(a => atual[a] || 0)}" fill="var(--rosa)" fill-opacity=".55" stroke="var(--rosa)" stroke-width="2.5"/>`
    + K.atributos.map((a, i) => { const [x, y] = ponto(i, 24.5); const anc = Math.abs(x - cx) < 9 ? 'middle' : x > cx ? 'start' : 'end'; const px = anc === 'start' ? x - 16 : anc === 'end' ? x + 16 : x;
      return `<text x="${px}" y="${y}" text-anchor="${anc}">${a === 'Habilidade Técnica' ? 'Técnica' : a}</text><text class="valor" x="${px}" y="${y + 17}" text-anchor="${anc}" style="fill:var(--${COR[a]})">${atual[a] || '—'}${alvo && alvo[a] > atual[a] ? ` → ${alvo[a]}` : ''}</text>`; }).join('');
}

function montarEstilos() {
  $('#estilos').insertAdjacentHTML('beforeend', Object.entries(K.estilos).map(([k, e]) =>
    `<label class="estilo"><input type="radio" name="estilo" value="${k}" ${k === D.estilo ? 'checked' : ''}><strong>${esc(e.nome)}</strong><span>${esc(e.resumo)}</span></label>`).join(''));
}

function pintarResumo() {
  const e = K.estilos[D.estilo];
  $('#resumo').innerHTML = !e ? '<p class="vazio">Escolha um estilo para gerar o roteiro.</p>' : `<dl class="resumo">
    <div><dt>Sistema operacional</dt><dd>${esc(e.so)}</dd></div><div><dt>Dificuldade</dt><dd>${esc(e.dif)}</dd></div>
    <div><dt>Builds comparadas</dt><dd>${e.completas + e.parciais} fontes</dd></div><div><dt>Confiança</dt><dd>${e.completas >= 5 ? 'Alta' : e.completas >= 3 ? 'Média' : 'Baixa'}</dd></div></dl>
    <p style="margin-top:16px"><b>Como joga.</b> ${esc(e.ciclo)}</p><p style="margin-top:8px"><b>Limite.</b> ${esc(e.fraco)}</p><p style="margin-top:8px"><b>Variações.</b> ${esc(e.variante)}</p>`;
}

// ---------- vistas ----------
const marcado = id => D.concluidos.includes(id) ? 'checked' : '';
const cabeca = (t, p, extra = '') => `<div class="cabeca"><div><h2>${t}</h2>${p ? `<p>${p}</p>` : ''}</div>${extra}</div>`;
const nomeV = v => v.pt === v.en ? esc(v.pt) : `${esc(v.pt)} <span class="nota">${esc(v.en)}</span>`;

function linhaVantagem(v, i) {
  const pct = K.estilos[D.estilo].adocao[v.en];
  return `<li><label class="item" style="--cor:var(--${COR[v.arvore]})"><input type="checkbox" data-id="v:${esc(v.en)}" ${marcado('v:' + v.en)}><span class="num">${i}</span>
    <span><b>${nomeV(v)}</b><small>${esc(v.arvore)}${v.atributo ? ' ' + v.atributo : ''}${pct && v.arvore !== 'Relic' ? ` · em ${pct}% das builds` : ''} · ${esc(v.efeito)}</small></span>
    <span class="ranks" role="img" aria-label="${v.custo > 1 ? `custa ${v.custo} pontos` : `${v.ranks} de ${v.ranks} ranks`}">${'<i></i>'.repeat(pontosDe(v))}</span></label></li>`;
}

const semPlano = () => `<p class="vazio">${K.estilos[D.estilo] ? 'Preencha os cinco atributos no perfil para calcular.' : 'Escolha um estilo para calcular.'}</p>`;

const VISTAS = {
  roteiro() {
    if (!plano) return semPlano();
    const { attr, vant, relic } = plano;
    let acum = 0;
    const vs = vant.ordem.map(v => { acum += v.ranks; return linhaVantagem(v, acum); }).join('');
    let ar = 0;
    return cabeca('Roteiro de compra', 'Siga de cima para baixo: cada nó só aparece depois dos pré-requisitos no último rank. O número é o total de pontos gastos até ali.',
      '<div class="botoes"><button class="botao" id="copiar">Copiar roteiro</button><button class="botao quieto" id="agente">Copiar pedido para o agente</button></div>')
      + `<div class="colunas"><div class="pilha"><section class="painel"><h3>Atributos</h3>${attr.passos.length ? `<ol class="passos">${attr.passos.map((p, i) =>
        `<li><label class="item" style="--cor:var(--${COR[p.nome]})"><input type="checkbox" data-id="a:${p.nome}:${p.para}" ${marcado(`a:${p.nome}:${p.para}`)}><span class="num">${i + 1}</span><span><b>${p.nome} ${p.de} → ${p.para}</b><small>${p.para < p.alvo ? `rumo ao marco ${p.alvo}` : `abre a faixa ${p.alvo}`}</small></span><span class="num">+${p.para - p.de}</span></label></li>`).join('')}</ol>` : '<p class="nota">Nenhum ponto de atributo para gastar agora.</p>'}
        ${attr.proximo ? `<p class="aviso"><b>Próximo alvo:</b> ${attr.proximo[0]} ${attr.proximo[1]} quando ganhar pontos.</p>` : ''}${attr.livres ? `<p class="aviso"><b>${attr.livres} pontos livres.</b> Os marcos do estilo já foram atingidos.</p>` : ''}</section>
        <section class="painel"><h3>Relic</h3>${relic.ordem.length ? `<ol class="passos">${relic.ordem.map(v => linhaVantagem(v, ar += pontosDe(v))).join('')}</ol>` : `<p class="nota">${D.perfil.pontosRelic ? 'Guarde: o primeiro marco custa 3 pontos.' : 'Informe seus pontos Relic. Exige Phantom Liberty.'}</p>`}
        ${relic.resto && relic.ordem.length ? `<p class="nota">${relic.resto} ponto(s) guardados.</p>` : ''}</section></div>
        <section class="painel"><h3>Vantagens: ${acum} de ${D.perfil.pontosVantagem || 0} pontos</h3>${vs ? `<ol class="passos">${vs}</ol>` : '<p class="nota">Informe os pontos de vantagem.</p>'}
        ${vant.resto && vs ? `<p class="aviso"><b>${vant.resto} pontos sobraram.</b> Faltam atributos para as próximas vantagens deste estilo.</p>` : ''}</section></div>`;
  },
  cibernetica() {
    if (!plano) return semPlano();
    const { ciber, capacidade, estimada, compradas } = plano, dentro = ciber.itens.filter(i => i.cabe), fora = ciber.itens.filter(i => !i.cabe);
    const carta = i => `<article class="carta ${i.cabe ? '' : 'fora'}"><div style="display:flex;justify-content:space-between;gap:8px"><h3>${esc(i.nome)}${i.iconica ? ' ◆' : ''}</h3><span class="custo">${i.custo}</span></div>
      <p class="meta">${esc(i.espaco)}${i.motivo ? ` · ${i.motivo}` : ''}</p><p>${esc(i.funcao || 'Alternativa do estilo; confira o efeito no medicânico.')}</p>${i.cabe ? `<label class="checar nota"><input type="checkbox" data-id="c:${esc(i.nome)}" ${marcado('c:' + i.nome)}>Instalado</label>` : ''}</article>`;
    return cabeca('Cibernética', `Prioridade do estilo até o limite de capacidade.${ciber.desconto ? ' Custos de Esqueleto e Tegumentar já com -20% de Tudo cibernético.' : ''} ◆ indica icônica. Nomes em inglês até confirmação em pt-BR.`)
      + `<div class="campo" style="max-width:260px;margin-bottom:16px"><label for="capacidade">Capacidade cibernética máxima</label><input id="capacidade" type="number" inputmode="numeric" min="0" max="450" placeholder="estimar" data-campo="capacidade" value="${D.perfil.capacidade ?? ''}"></div>
      <div class="barra" role="img" aria-label="${ciber.usado} de ${capacidade} de capacidade"><i style="width:${Math.min(100, 100 * ciber.usado / (capacidade || 1))}%"></i><span>${ciber.usado} de ${capacidade}</span></div>
      ${estimada ? '<p class="aviso" style="margin-top:12px"><b>Capacidade estimada pelo mínimo do nível.</b> Não inclui a habilidade Engenheiro nem fragmentos. Informe o valor real acima.</p>' : ''}
      ${compradas.has('Edgerunner') ? '<p class="aviso" style="margin-top:12px"><b>Edgerunner no plano:</b> dá para passar até 50 pontos do limite, perdendo 0,5% de vida por ponto.</p>' : ''}
      <h3 style="margin:24px 0 12px">Instalar agora</h3><div class="cartas">${dentro.map(carta).join('')}</div>
      ${fora.length ? `<h3 style="margin:32px 0 12px">Depois, quando couber</h3><div class="cartas">${fora.map(carta).join('')}</div>` : ''}`;
  },
  arsenal() {
    const e = K.estilos[D.estilo];
    if (!e) return semPlano();
    return cabeca('Arsenal e hacks', 'Armas indicadas pelas fontes, com a rota para obter. Confira na campanha se a missão ainda está disponível.')
      + `<div class="cartas">${e.armas.map(n => { const a = K.equipamento.armas[n]; return `<article class="carta"><h3>${esc(n)}</h3>${a ? `<p class="meta">${esc(a[0])}</p><p>${esc(a[1])}.</p><p class="nota">${esc(a[2])}</p>` : '<p>Instale nos braços; veja Cibernética.</p>'}
        <label class="checar nota"><input type="checkbox" data-id="w:${esc(n)}" ${marcado('w:' + n)}>Já tenho</label></article>`; }).join('')}</div>`
      + (e.hacks.length ? `<h2 style="margin:40px 0 16px">Filas de hacks</h2><div class="cartas">${e.hacks.map(h => `<article class="carta"><p class="meta">${esc(h[0])}</p><h3>${esc(h[1])}</h3><p>${esc(h[2])}.</p></article>`).join('')}</div>` : '');
  },
  arvore() {
    const no = plano?.compradas || new Set(), porNome = Object.fromEntries(K.vantagens.map(v => [v.en, v]));
    return cabeca('Todas as vantagens', 'Nomes oficiais em pt-BR. As que entram no seu roteiro estão marcadas com ■.') + [...K.atributos, 'Relic'].map((t, i) => `<details ${i ? '' : 'open'}><summary style="color:var(--${COR[t]})">${t}</summary><div class="rolar"><table>
      <thead><tr><th>Faixa</th><th>Vantagem</th><th>Ranks</th><th>Requer</th><th>Efeito</th></tr></thead><tbody>${K.vantagens.filter(v => v.arvore === t).map(v => `<tr><td>${v.atributo || '—'}</td><td>${no.has(v.en) || plano?.relic.ordem.includes(v) ? '■ ' : ''}${nomeV(v)}</td><td>${v.custo > 1 ? `1 (custa ${v.custo})` : v.ranks}</td><td>${esc(v.requer.map(r => porNome[r].pt).join(', ') || '—')}</td><td>${esc(v.efeito)}</td></tr>`).join('')}</tbody></table></div></details>`).join('');
  },
  veiculos() {
    return cabeca('Veículos', 'Velocidade final medida por uma fonte na versão 2.3. Dirigibilidade é relato de jogadores: teste na mesma rota antes de comprar.')
      + `<div class="painel rolar"><table><thead><tr><th>Veículo</th><th>Final</th><th>Dirigibilidade relatada</th><th>Obtenção</th></tr></thead><tbody>${K.equipamento.carros.map(c => `<tr><td><b>${esc(c[0])}</b></td><td style="min-width:120px">${c[1]} mph<span class="medida" style="width:${c[1] / 2.1}%"></span></td><td>${esc(c[2])}</td><td>${esc(c[3])}</td></tr>`).join('')}</tbody></table></div>`;
  },
  fontes() {
    const b = K.bibliografia, tipos = [...new Set(b.fontes.map(f => f.tipo))];
    const link = f => `<a href="${esc(f.url)}" target="_blank" rel="noopener">${esc(f.titulo)}</a>`;
    return cabeca('Fontes', `${b.fontes.length} páginas e ${b.videos.length} vídeos. Pesquisa de ${K.pesquisa.split('-').reverse().join('/')}, jogo na versão ${K.jogo}. A ordem de compra vem do consenso entre builds: cada fonte vale um voto por estilo.`)
      + tipos.map(t => `<details><summary>${esc(t)}</summary><div class="rolar"><table><tbody>${b.fontes.filter(f => f.tipo === t).map(f => `<tr><td>${link(f)}</td><td>${esc(f.situacao)}</td><td>${esc(f.uso)}</td></tr>`).join('')}</tbody></table></div></details>`).join('')
      + `<details><summary>Vídeos</summary><div class="rolar"><table><thead><tr><th>Vídeo</th><th>Canal</th><th>Visualizações</th><th>Likes</th><th>Uso</th></tr></thead><tbody>${[...b.videos].sort((x, y) => y.visualizacoes - x.visualizacoes).map(v => `<tr><td>${link(v)}</td><td>${esc(v.canal)}</td><td>${v.visualizacoes.toLocaleString('pt-BR')}</td><td>${v.likes.toLocaleString('pt-BR')}</td><td>${esc(v.situacao)}</td></tr>`).join('')}</tbody></table></div></details>`;
  },
  pendencias() {
    return cabeca('Pendências', 'O que só dá para confirmar no jogo.') + `<div class="painel">${PENDENCIAS.map((t, i) => `<label class="checar"><input type="checkbox" data-pendencia="${i}" ${D.pendencias.includes(i) ? 'checked' : ''}>${t}</label>`).join('')}</div>`;
  },
};

function pintarAbas() {
  $('#abas').innerHTML = ABAS.map(([k, t]) => `<button type="button" role="tab" id="aba-${k}" aria-controls="vista" aria-selected="${k === aba}" tabindex="${k === aba ? 0 : -1}" data-aba="${k}">${t}</button>`).join('');
  $('#vista').setAttribute('aria-labelledby', `aba-${aba}`);
}
const pintarVista = () => { $('#vista').innerHTML = VISTAS[aba](); };

function atualizar() { plano = calcular(); pintarPerfil(); pintarResumo(); pintarVista(); }

// ---------- texto para copiar ----------
function textoRoteiro() {
  let n = 0;
  return [`${plano.e.nome} — nível ${D.perfil.nivel ?? '?'}`, '', 'ATRIBUTOS', ...plano.attr.passos.map(p => `${p.nome} ${p.de} → ${p.para}`), '', 'VANTAGENS',
    ...plano.vant.ordem.map(v => `${n += v.ranks}. ${v.pt} ${v.ranks}/${v.ranks} (${v.arvore})`), '', 'RELIC', ...plano.relic.ordem.map(v => `${v.pt} (${pontosDe(v)})`), '',
    'CIBERNÉTICA', ...plano.ciber.itens.filter(i => i.cabe).map(i => `${i.nome} (${i.custo})`)].join('\n');
}
const textoAgente = () => `Leia conhecimento/base.md e siga a seção 1. Monte a melhor build para este personagem:\n\n${JSON.stringify({ perfil: D.perfil, estilo: D.estilo, concluidos: D.concluidos }, null, 2)}`;

async function copiar(botao, texto) {
  const antes = botao.textContent;
  try { await navigator.clipboard.writeText(texto); botao.textContent = 'Copiado'; } catch { botao.textContent = 'O navegador bloqueou a cópia'; }
  setTimeout(() => { botao.textContent = antes; }, 1800);
}

// ---------- eventos ----------
const limitar = (campo, v) => v === '' ? null : Math.max(+campo.min, Math.min(+campo.max, Math.round(+v)));

function ligar() {
  $('#atributos').addEventListener('click', ev => {
    const b = ev.target.closest('[data-soma]');
    if (!b) return;
    const a = b.dataset.attr;
    D.perfil.atributos[a] = Math.max(3, Math.min(20, (D.perfil.atributos[a] || 3) + +b.dataset.soma));
    atualizar(); salvar();
  });
  document.addEventListener('change', ev => {
    const c = ev.target;
    if (c.dataset.campo) D.perfil[c.dataset.campo] = c.tagName === 'SELECT' ? c.value : limitar(c, c.value);
    else if (c.dataset.attr) D.perfil.atributos[c.dataset.attr] = limitar(c, c.value);
    else if (c.name === 'estilo') D.estilo = c.value;
    else if (c.dataset.id) { D.concluidos = D.concluidos.filter(x => x !== c.dataset.id).concat(c.checked ? c.dataset.id : []); return salvar(); }
    else if (c.dataset.pendencia) { const i = +c.dataset.pendencia; D.pendencias = D.pendencias.filter(x => x !== i).concat(c.checked ? i : []); return salvar(); }
    else return;
    if (c.type === 'number') c.value = (c.dataset.campo ? D.perfil[c.dataset.campo] : D.perfil.atributos[c.dataset.attr]) ?? '';
    atualizar(); salvar();
  });
  $('#abas').addEventListener('click', ev => { const b = ev.target.closest('[data-aba]'); if (b) { aba = b.dataset.aba; pintarAbas(); pintarVista(); } });
  $('#abas').addEventListener('keydown', ev => {
    const d = { ArrowRight: 1, ArrowLeft: -1 }[ev.key];
    if (!d) return;
    aba = ABAS[(ABAS.findIndex(([k]) => k === aba) + d + ABAS.length) % ABAS.length][0];
    pintarAbas(); pintarVista(); $(`#aba-${aba}`).focus();
  });
  $('#vista').addEventListener('click', ev => {
    if (ev.target.id === 'copiar') copiar(ev.target, textoRoteiro());
    if (ev.target.id === 'agente') copiar(ev.target, textoAgente());
  });
}

async function iniciar() {
  try {
    [K, D] = await Promise.all([fetch('data/conhecimento.json').then(r => r.json()), carregarPerfil()]);
  } catch (e) {
    estadoArquivo('erro', 'Perfil não carregado');
    return falha(`<b>Não foi possível ler o perfil.</b> Rode <code>python3 server.py</code> na raiz do projeto e abra http://localhost:2077. Detalhe: ${esc(e.message)}`);
  }
  estadoArquivo('ok', 'Lido de data/perfil.json');
  montarAtributos(); montarEstilos(); pintarAbas(); ligar(); atualizar();
}
iniciar();
