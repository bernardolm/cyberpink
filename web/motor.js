// Regras de recomendação. Mesmas fórmulas de conhecimento/gerar.py; descritas em conhecimento/base.md, seções 2 e 4.

export const pontosDe = v => v.ranks * v.custo;

export function distribuirAtributos(marcos, atuais, disponiveis) {
  const atributos = { ...atuais }, passos = [];
  let livres = disponiveis;
  for (const [nome, alvo] of marcos) {
    if (livres <= 0) break;
    if (atributos[nome] >= alvo) continue;
    const n = Math.min(alvo - atributos[nome], livres);
    passos.push({ nome, de: atributos[nome], para: atributos[nome] + n, alvo });
    atributos[nome] += n;
    livres -= n;
  }
  const proximo = marcos.find(([nome, alvo]) => atributos[nome] < alvo) || null;
  return { atributos, passos, livres, proximo };
}

function pacote(porNome, tem, alvo) {
  const saida = [];
  const visitar = n => {
    for (const r of porNome[n].requer) if (!tem.has(r) && !saida.includes(r)) visitar(r);
    if (!saida.includes(n)) saida.push(n);
  };
  visitar(alvo);
  return saida;
}

export function ordenarVantagens(vantagens, notas, atributos, total, minima) {
  const porNome = Object.fromEntries(vantagens.map(v => [v.en, v]));
  const lista = vantagens.filter(v => v.arvore !== 'Relic');
  const tem = new Set(), ordem = [];
  let resto = total;
  while (resto > 0) {
    let melhor = null;
    lista.forEach((v, i) => {
      if (tem.has(v.en) || (notas[v.en] || 0) < minima) return;
      const p = pacote(porNome, tem, v.en);
      const custo = p.reduce((s, n) => s + porNome[n].ranks, 0);
      if (custo > resto || p.some(n => porNome[n].atributo > atributos[porNome[n].arvore])) return;
      const valor = Math.round(1e6 * p.reduce((s, n) => s + (notas[n] || 0) * porNome[n].ranks, 0) / custo) / 1e6;
      if (!melhor || valor > melhor.valor || (valor === melhor.valor && (v.atributo < melhor.atributo || (v.atributo === melhor.atributo && i < melhor.i))))
        melhor = { valor, atributo: v.atributo, i, p };
    });
    if (!melhor) break;
    for (const n of melhor.p) { tem.add(n); ordem.push(porNome[n]); resto -= porNome[n].ranks; }
  }
  return { ordem, resto };
}

export function ordenarRelic(vantagens, sequencia, total) {
  const porNome = Object.fromEntries(vantagens.map(v => [v.en, v]));
  const tem = new Set(), ordem = [];
  let resto = total;
  for (const n of sequencia) {
    const v = porNome[n];
    if (pontosDe(v) > resto || v.requer.some(r => !tem.has(r))) continue;
    tem.add(n); ordem.push(v); resto -= pontosDe(v);
  }
  return { ordem, resto };
}

// Piso da capacidade: sem habilidade Engenheiro nem fragmentos, que o app não conhece.
export function capacidadeMinima(nivel, atributos, temPunk) {
  const base = 24 + 3 * (nivel - 1);
  return base + (temPunk ? 4 * Object.values(atributos).filter(x => x >= 9).length : 0);
}

export function montarCibernetica(prioridade, equipamento, compradas, capacidade) {
  const tem = n => compradas.has(n);
  const espacos = { ...equipamento.espacos };
  if (tem('License to Chrome')) espacos['Esqueleto']++;
  if (tem('Ambidextrous')) espacos['Mãos']++;
  const desconto = tem('All Things Cyber');
  let usado = 0;
  const itens = prioridade.map(nome => {
    const i = equipamento.cibernetica[nome];
    const custo = desconto && ['Esqueleto', 'Tegumentar'].includes(i.espaco) ? Math.round(i.custo * 0.8) : i.custo;
    let motivo = '';
    if (nome === 'Cellular Adapter' && !tem('Built Different')) motivo = 'exige Eu sou diferente';
    else if (!espacos[i.espaco]) motivo = 'sem espaço livre';
    else if (usado + custo > capacidade) motivo = 'não cabe na capacidade';
    if (!motivo) { espacos[i.espaco]--; usado += custo; }
    return { nome, ...i, custo, cabe: !motivo, motivo };
  });
  return { itens, usado, desconto };
}
