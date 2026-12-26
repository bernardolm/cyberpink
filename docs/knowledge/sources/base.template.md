# Base de conhecimento — builds de Cyberpunk 2077

> Jogo na versão {{VERSION}} com Phantom Liberty. Pesquisa de {{DATE}}. {{N_PERKS}} vantagens, {{N_BUILDS}} builds de fontes diferentes ({{N_LINKS}} decodificadas de links do planejador oficial, todas sem violar a árvore), {{N_URLS}} URLs em `bibliography.md`.
> Arquivo gerado. Não edite aqui: altere `sources/` e rode `python3 scripts/generate_knowledge.py`. O processo está em `method.md`.

## 1. Instruções para o agente

**Entrada.** O JSON que o app copia em **Copiar pedido para o agente**:

| Campo | Significado |
|---|---|
| `level`, `streetCred` | 1 a 60, 1 a 50 |
| `attributes` | valor atual dos 5 atributos (3 a 20) |
| `attributePoints` | pontos de atributo ainda não gastos |
| `perkPoints`, `relicPoints` | total de pontos, contando os já gastos em `perks` |
| `capacity` | capacidade cibernética máxima; `null` = desconhecida |
| `reset` | `available`, `used` ou `unknown` |
| `archetype` | uma das chaves de arquétipo da seção 5 |
| `weaponClasses` | 1 ou 2 chaves de classe de arma da seção 5, a principal primeiro |
| `perks`, `implants`, `weapons`, `vehicles` | o que o jogador já tem; `perks` inclui o Relic |

**Procedimento**

1. Confira se falta dado obrigatório: nível, cinco atributos, pontos, arquétipo e ao menos uma classe de arma. Se faltar, peça só o que falta.
2. Trate os atributos atuais como piso. Com `reset` igual a `used` ou `unknown`, nunca proponha reduzir um atributo. Vantagens podem ser redistribuídas.
3. Componha a build: marcos do arquétipo e, depois, os marcos das classes de arma escolhidas que o arquétipo ainda não cobre. Distribua os pontos de atributo por esses marcos, na ordem, pulando os já atingidos.
4. Calcule as vantagens só com os atributos atuais, nunca com os sugeridos no passo 3. Mantenha as de `perks`, desconte o custo delas e ordene o restante pela fórmula da seção 4 até acabar os pontos. Confira cada pré-requisito na seção 6.
5. Gaste os pontos Relic na ordem do arquétipo. Marcos do Relic custam 3 de uma vez.
6. Monte a cibernética pela lista de prioridade do arquétipo seguida da cibernética de sinergia das classes escolhidas, com os itens instalados primeiro e só os bônus das vantagens que ele já tem, até a capacidade informada. Sem capacidade informada, estime pela seção 2 e avise que é estimativa.
7. Indique armas das classes escolhidas (primeiro as do arquétipo, depois as da classe) checando disponibilidade: perdível, escolha de missão, final específico ou Phantom Liberty.
8. Entregue: atributos, vantagens em ordem com rank, Relic, cibernética com soma de custo, armas com rota, hacks em fila, ciclo de combate e o que depende de confirmação no jogo.

**Regras**

- Só cite vantagens, itens e custos que estejam neste arquivo. Se não estiver, diga que não está na base.
- Use o nome em pt-BR das vantagens (oficial, do planejador da CD PROJEKT RED). Para cibernética, hacks e armas, use os nomes das tabelas das seções 7, 8 e 9. Para os demais termos, use o glossário da seção 13. O que não estiver neles fica em inglês; não traduza por conta própria.
- Cada nó só abre quando o anterior está no **último rank**. Nunca liste um filho antes disso.
- Explique o motivo de cada escolha em uma linha e informe a adoção entre as fontes quando ela for menor que 70%.
- Quando as fontes divergirem, mostre as opções e o que cada uma troca. Não apresente gosto como fato.
- Nunca recomende para agora uma vantagem que os atributos atuais não abrem.
- Confira os pontos: atributos atuais mais disponíveis não passam de 15 + (nível − 1) + 7. Se passarem, avise e pergunte.
- Verifique orçamento: a soma dos ranks não pode passar dos pontos informados.

## 2. Orçamentos e limites

Confiança: **A** = duas ou mais fontes independentes ou dado oficial; **B** = uma fonte; **C** = inferência desta pesquisa.

| Regra | Fórmula | Conf. |
|---|---|---|
| Atributos | cada um de 3 a 20; faixas de vantagem em 4, 9, 15 e 20 | A |
| Pontos de atributo | `(nível − 1) + 7`: 56 no nível 50, 66 no nível 60 | A |
| Pontos de vantagem | `(nível − 1) + 2 por habilidade (níveis 15 e 35) + fragmentos` | A |
| Máximo de vantagens | 83 no nível 60 com 14 fragmentos; o planejador oficial conta 80; guias citam 13 fragmentos | divergente |
| Pontos Relic | 15: três marcos de 3 e seis de 1 | A |
| Capacidade cibernética | `24 + 3 × (nível − 1) + Engenheiro (5 no 10, +10 no 30) + 4 × atributos em 9+ (Punk revitalizado) + fragmentos (0 a 74)` | A |
| Capacidade no nível 60 | 201 de nível; 232 com Engenheiro e 4 atributos em 9; 306 com todos os fragmentos; teto 450 | A |
| Edgerunner | até +50 acima do limite, −0,5% de vida por ponto excedido | A |
| Chrome Compressor | +40 a +70 de capacidade, ocupa o sistema operacional | A |
| Tudo cibernético 2/2 | −20% no custo de Esqueleto e Pele | A |
| Tier por nível | T1 1–9, T2 10–19, T3 20–29, T4 30–39, T5 40+ | B |

Três atributos em 20 custam 51 pontos; no nível 60 sobram 15 para os outros dois. Atributo parado entre faixas (10 a 14, 16 a 19) só rende o bônus passivo.

**Bônus por ponto de atributo (A):** Corpo +2 vida; Reflexos +0,5% chance crítica; Habilidade Técnica +2 armadura; Inteligência +1 RAM a cada 4; Moral +1,25% dano crítico.

**Habilidades (sobem com uso):** Atirador (Moral) +10% e +15% de dano na cabeça nos níveis 10 e 30; Trilha-rede +1 RAM nos níveis 10 e 30 e +40% de duração de Turbinagem no 50; Engenheiro +15 e +25 de armadura nos níveis 5 e 25 e capacidade nos 10 e 30; Shinobi e Solo reforçam mobilidade e corpo a corpo. Todas dão 1 ponto de vantagem nos níveis 15 e 35.

## 3. Fórmulas de combate

**Dano médio com crítico (C, sobre valores B):** `dano × (1 + chance crítica × dano crítico)`. Base: 5% de chance e +50% de dano. Exemplo: 40% de chance e +150% → ×1,60. Chance acima de 100% é desperdício; com crítico garantido (Nervos de tungstênio, pontos fracos, Camuflagem com Sua Majestade), invista em dano crítico.

**Cabeça (B):** multiplicador padrão de +100%; Foco e Mira certeira somam bônus; Militech Apogee acrescenta 15% a 20%.

**Dano de hack (A):** hack de Controle ou Discreto antes de um de Combate ativa Exploração integrada (+60%) e anti-CAI (−1 RAM). Sobrecarga de sistema soma +7% por efeito único. Por isso a fila padrão é **Controle → Combate → o mais caro por último** (Domínio sequencial corta 50% do custo do último).

**Turbinagem (A):** 14 s, recarga de 30 s, cada RAM faltante custa 10 de vida.

**Armadura (C, ajustada à tabela da Gamestegy e coerente em todos os pontos):** `vida efetiva = 1 + armadura × 0,004 × m(nível)`, com m = 1,00 (níveis 1–9), 0,69 (12–17), 0,35 (20–25), 0,24 (28+).

| Armadura no nível 60 | 0 | 400 | 800 | 1000 | 1200 | 1500 |
|---|---|---|---|---|---|---|
| Vida efetiva | ×1,00 | ×1,38 | ×1,77 | ×1,96 | ×2,15 | ×2,44 |
| Redução | 0% | 28% | 43% | 49% | 53% | 59% |

Não há ganho acima de 1500 (A). Uma fonte cita teto de 50% nesse ponto; a tabela e relatos de jogadores apontam 59%. Armadura não protege contra dano contínuo, hacks e explosões (B).

**Mitigação (A):** `redução média = chance × força`. Chance de 0% a 100%; força de 50% a 90%. Funciona contra armas, dano contínuo e hacks; não contra granadas e explosões (B).

**Dano recebido (C):** `(1 ÷ vida efetiva) × (1 − chance × força)`.

**Metas de sobrevivência em Muito Difícil:** 800+ de armadura (Gamestegy) a 1000+ (guia da Steam) no nível 60, NeoFiber e Spring Joints, Vício em endorfina e Comigo ninguém pode. Melhor armadura por ponto de capacidade: Fortified Ankles 17,2; Cellular Adapter 16,2; Bionic Joints 11,9; Subdermal Armor 11,0 (B).

## 4. Fórmula de prioridade de vantagens

Definição própria desta base, para transformar consenso em ordem de compra. Não é regra do jogo.

```
adoção(v, grupo)   = parcela das builds completas do grupo que usam v no último rank
                     (várias builds da mesma fonte valem 1 voto)
                     grupo = um arquétipo, ou uma classe de arma (as builds que a usam)
identidade(v)      = max(0, adoção no grupo − adoção média em todos os arquétipos)
nota_arquétipo(v)  = adoção + 0,1 × citações parciais (máx. 3) + 0,6 × identidade + 0,4 se fundação
mistura            = arquétipo híbrido ou temático soma parte da adoção de outro arquétipo
nota_classe(v)     = adoção + 0,1 × citações parciais (máx. 3) + 0,6 × identidade, só para vantagens da classe
fundação           = Analgésico, Avanço, Tudo cibernético, Punk revitalizado

nota da build(v)   = nota_arquétipo(v) × 0,5 se v é de uma classe de arma não escolhida
                     + soma das nota_classe(v) das classes escolhidas

repita até acabar os pontos:
  para cada vantagem com atributo suficiente, monte o pacote = ela + pré-requisitos que faltam
  compre o pacote de maior nota média por ponto que caiba no orçamento
```

Visualizações e likes **não** entram na nota: favorecem vídeos antigos. Servem para escolher o que pesquisar.

## 5. Arquétipos e classes de arma

O jogador escolhe um **arquétipo** (como joga) e **uma ou duas classes de arma** (com o que luta). A build soma os dois: atributos, vantagens, cibernética e armas vêm da combinação; Relic, hacks, ciclo de combate e ponto fraco vêm do arquétipo. Os arquétipos temáticos seguem personagens da série e usam a mistura de outros arquétipos quando não há fontes próprias.

**Arquétipos**

{{INDEX}}

**Classes de arma**

{{CLASS_INDEX}}

### Vantagens adotadas em quase todos os arquétipos

{{UNIVERSAL}}.

{{ARCHETYPES}}

### Classes de arma

Marcos e núcleo saem das builds que usam a classe. Uma vantagem de classe tem nota própria, somada à do arquétipo quando a classe é escolhida.

{{CLASSES}}

## 6. Árvores de vantagens

Nomes em pt-BR extraídos do planejador oficial. "Requer" exige o último rank do nó anterior.

{{TREES}}

## 7. Cibernética

Custo de capacidade, igual em todos os tiers. * = icônica. † = tradução livre desta base, sem confirmação no jogo: cite sempre com o nome em inglês. Terceiro espaço de Esqueleto: Licença cromática 3/3. Segundo espaço de Mãos: Ambidestria.

{{CYBERWARE}}

**Ciberdeques no tier máximo:** Tetratronic Rippler 20 de RAM e 8 espaços; NetWatch Netdriver 13 e 8; Militech Canto 10 e 4 (libera Portal da barreira negra); Arasaka Shadow, Biotech Σ, Militech Paraline e Raven Microcyber 9 e 8. A RAM do Rippler diverge entre fontes: 13 no T5 e 20 no T5++, já com o bônus próprio.

## 8. Hacks rápidos

RAM por tier. T5+ = variante icônica. † = tradução livre.

| Hack | Categoria | RAM | Efeito que importa |
|---|---|---|---|
| Superaquecer (Overheat) | Combate | T1 3, T2 4, T3 6, T4 7, T5 9 | fogo; derrete armadura a partir do T4 |
| Curto-circuito (Short Circuit) | Combate | T1 3, T2 4, T3 5, T4 7, T5 10 | elétrico; forte contra máquinas; escala com Erro de cibernética |
| Contágio (Contagion) | Combate | T2 5, T3 6, T4 9, T5 12 | veneno que se espalha; explode com fogo; inútil em máquinas |
| Esgotamento de sinapse (Synapse Burnout) | Combate | T3 10, T4 14, T5 16 | +10% por RAM gasta; dobra em Turbinagem |
| Reiniciar ópticas (Reboot Optics) | Controle | T1–2 2, T3 5, T4–5 7 | cega; +15% a +30% de dano na cabeça a partir do T3 |
| Erro de cibernética (Cyberware Malfunction) | Controle | T2 3, T3–5 4 | desliga cibernética; aumenta todo dano por carga |
| Prejudicar movimento (Cripple Movement) | Controle | T2 3, T3 4, T4–5 6 | imobiliza |
| Travar arma (Weapon Glitch) | Controle | T2 3, T3 4, T4–5 6 | trava ou destrói a arma |
| Ping | Discreto | T1–2 4, T3–4 5, T5 7, T5+ 4 | revela rede; T5 permite hackear dispositivos através de paredes |
| Isca (Bait) | Discreto | T1 2, T2–3 3, T4–5 4 | atrai o alvo |
| Pedir reforços (Request Backup)† | Discreto | T2–3 3, T4 4, T5 6, T5+ 3 | chama aliados do alvo |
| Memória formatada (Memory Wipe) | Discreto | T3 8, T4 10, T5 32 | **fique no T4**: torna a fila irrastreável; o T5 triplica o custo |
| Choque sônico (Sonic Shock) | Discreto | T2 3, T3 4, T4 5, T5 6, T5+ 2 | T5: desmaia alvo sob Memória formatada e Reiniciar ópticas |
| Ciberpsicose (Cyberpsychosis) | Supremo | 22 | alvo ataca aliados; custo cai com Erro de cibernética |
| Suicida (Suicide) | Supremo | 24 | custo cai após finalizador corpo a corpo |
| Colapso de sistema (System Collapse) | Supremo | 28 | silencioso e sem rastreio |
| Detonar granada (Detonate Grenade) | Supremo | 24 | explode a granada do alvo |
| Portal da barreira negra (Blackwall Gateway) | Supremo | 12 | só com Militech Canto |

## 9. Armas icônicas

{{WEAPONS}}

Sentinela (Overwatch) e Sua Majestade (Her Majesty) já vêm silenciadas: ativam Instinto assassino. Herold Lowe, em Dogtown, vende várias icônicas perdidas (Phantom Liberty).

## 10. Veículos

Velocidade medida em reta na versão 2.3, sem medir curva. Dirigibilidade é relato de jogadores e varia; opiniões anteriores à 2.0 sobre Javelina e Coyote não valem mais sem teste.

{{CARS}}

{{MOTORCYCLES}}

Para quem prioriza controle: teste primeiro Herrera Outlaw, Rayfield Guinevere e Mizutani Shion MZ2.

## 11. Boas práticas

**Começo e progressão**
- Leve um atributo a 9 e depois a 15 antes de espalhar pontos; o segundo destino mais citado é Habilidade Técnica 9 (Tudo cibernético e Punk revitalizado).
- Vantagens são redistribuíveis fora de combate; atributos, só uma vez. Teste com vantagens, decida com atributos.
- Suba as cinco habilidades ao nível 35: são 10 pontos de vantagem.
- Invada todo ponto de acesso: rende componentes e hacks.
- Compre Memória formatada entre os níveis 30 e 39, enquanto os vendedores oferecem o T4.

**Cibernética**
- Melhore a cada troca de tier (10, 20, 30, 40): a armadura perde efeito com o nível.
- Preencha espaços vazios com itens baratos (Subdermal Armor, Titanium Bones, Reflex Tuner, Synaptic Accelerator) para ativar Ciborgue e Constituição do cromo.
- Edgerunner antes do nível 60 cobra vida; compense com Epimorphic Skeleton.

**Combate**
- Mira certeira só vale acima de 85% de vigor: recupere com Morte à distância e Saque rápido, e atire menos vezes.
- Builds de escopeta funcionam ao contrário: ganham com vigor baixo.
- Nervos de tungstênio não vale para pistola; Correr e atirar só vale para pistola.
- Treta em dobro só aceita pistolas e revólveres de potência e reduz o dano de cada arma em 37,5%.

**Dicas da pesquisa** (de `sources/research_*.json`)

{{TIPS}}

## 12. Divergências e lacunas

| Tema | O que as fontes dizem | Uso nesta base |
|---|---|---|
| Fragmentos de vantagem | 13 ou 14 | aceitar o número que o jogador informar |
| Atirador de precisão no ranking | Alcast A, Gamestegy B, G2A 8º de 10 | não ranquear; explicar limites |
| Fuzil de assalto | Alcast A, Gamestegy C | mostrar as duas leituras |
| Teto da armadura | 50% ou 59% | 59%, com ressalva |
| Tanque com escopeta, Atirador de precisão e Engenheiro | poucas fontes completas cada | confiança baixa; buscar mais fontes primeiro |

Não confirmados: nomes em pt-BR das 18 cibernéticas e do hack com †; custo por tier de melhorias; dirigibilidade medida; conteúdo falado dos vídeos; Reddit (bloqueado para leitura automática); Instagram e TikTok (não pesquisados).

**Correções sobre o DRAFT.md:** Raio (Bolt) tem 3 ranks e só depois abre Em carga, Relógio interno, Estado de choque e Tempestade de raios; a sequência antiga comprava 1. Especulação, anti-CAI e Sobrecarga de sistema exigem Exploração integrada 2/2, como o jogador observou. Contra-hack, Reciclagem de dados e Ciclo de resposta exigem Hack sequencial 2/2.

## 13. Glossário oficial inglês → pt-BR

Extraído dos textos do planejador oficial nas duas línguas. As 193 vantagens estão na seção 6. O jogo usa **abate** para Takedown (corpo a corpo furtivo) e **neutralizar** para qualquer eliminação.

{{GLOSSARY}}
