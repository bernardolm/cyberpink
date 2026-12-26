# Base de conhecimento — builds de Cyberpunk 2077

> Jogo na versão 2.51 com Phantom Liberty. Pesquisa de 2026-12-25. 193 vantagens, 93 builds de fontes diferentes (31 decodificadas de links do planejador oficial, todas sem violar a árvore), 221 URLs em `bibliography.md`.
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

- `netrunner`: Netrunner / Hacker — hacks em fila e Overclock para limpar a sala sem precisar atirar
- `smart_netrunner`: Netrunner inteligente (híbrido) — armas inteligentes miram sozinhas; os hacks aumentam o dano de cada tiro
- `blades`: Ninja / Samurai (lâminas) — katana com Sandevistan, Dash e desvio de balas
- `tank`: Solo / Tanque — corpo e Habilidade Técnica no máximo para aguentar fogo e esmagar de perto
- `gunslinger`: Pistoleiro / Duas armas — duas pistolas ou revólveres de potência, com Focus e Deadeye para tiros na cabeça
- `stealth`: Furtivo / Assassino — abates silenciosos agachado, camuflagem óptica e saída de combate pela Relic
- `tech`: Engenheiro de armas tecnológicas — armas tecnológicas com tiro carregado (Bolt), explosivos e muita cibernética
- `sniper`: Atirador de precisão — fuzis de precisão e de elite com Focus, Deadeye e Long Shot
- `run_and_gun`: Run-and-gun (FPS clássico) — fuzis de assalto e SMGs em movimento constante, com Dash e Sandevistan
- `david`: David Martinez — edgerunner cheio de cromo: Sandevistan, Braços de gorila e escopetas (temático)
- `lucy`: Lucy — trilha-rede furtiva com Monofio, inspirada em Edgerunners (temático)
- `rebecca`: Rebecca — corre e atira com escopeta e armas automáticas, inspirada em Edgerunners (temático)
- `johnny`: Johnny Silverhand — malorian Arms 3516 e armas de potência, com um lado militar (temático)
- `adam_smasher`: Adam Smasher — metralhadoras leves, escopetas e lança-projéteis no braço, no estilo do borg da Arasaka (temático)
- `weak_kingsley`: Weak Kingsley (King) — revólver tecnológico, tiros carregados e Braços de gorila, no estilo de Edgerunners 2 (temático)
- `d`: D — militech Canto, Portal da barreira negra e Turbinagem, no estilo do netrunner de Edgerunners 2 (temático)
- `morgan_blackhand`: Morgan Blackhand — submetralhadoras inteligentes, lança-projéteis no braço e Sandevistan, no estilo do solo lendário (temático)

**Classes de arma**

- `handguns`: Pistolas e revólveres — tiros na cabeça com Focus e Deadeye; o ramo Double Trouble (2.5) libera duas pistolas ou revólveres de potência
- `precision`: Fuzis de precisão — abrem o combate de longe; Long Shot tira a perda de dano por distância e Nerves of Tungsten-Steel garante crítico
- `ar_smg`: Fuzis de assalto e submetralhadoras — fogo automático em movimento; ramo de Reflexos com Dash, recarga e penetração de armadura
- `shotgun_lmg`: Escopetas e metralhadoras — dano de perto e obliteração pelo ramo de Corpo; escopetas e metralhadoras leves e pesadas
- `blades`: Lâminas — katanas, facas, machetes e lâminas louva-a-deus; desvio de balas, Dash e finalizações
- `blunt`: Contundentes e Braços de gorila — martelos, tacos e Braços de gorila; controle de grupo com Quake e corpos arremessados
- `throwing`: Armas de arremesso — facas e machados de arremesso com veneno (Scorpion Sting) e retorno às mãos (Juggler)
- `smart`: Armas inteligentes — projéteis teleguiados que exigem o SmartLink; Recirculation devolve RAM a cada abate
- `tech`: Armas tecnológicas — tiro carregado que atravessa cobertura; o Bolt dá dano extra quando solto na janela certa

### Vantagens adotadas em quase todos os arquétipos

Analgésico (Painkiller) 100%; Escorregadio (Slippery) 100%; Tudo cibernético (All Things Cyber) 100%; Punk revitalizado (Renaissance Punk) 99%; Avanço (Dash) 98%; Licença cromática (License to Chrome) 97%; Constituição do cromo (Chrome Constitution) 94%; Vício em endorfina (Dorph-head) 94%; Sede de guerra (Glutton for War) 91%; Aberração da vida (Health Freak) 90%; Análise de vulnerabilidade (Vulnerability Analytics) 88%; Descarga de adrenalina (Adrenaline Rush) 88%; Jamanta (Juggernaut) 87%; Aprendizado de IA (Machine Learning) 87%; Comigo ninguém pode (Can't Touch This) 87%; Garantia estendida (Extended Warranty) 86%; Avanço aéreo (Air Dash) 84%; Tempo emprestado (Borrowed Time) 80%; Mente calma (Calm Mind) 73%; Atualização de driver (Driver Update) 72%; Memória muscular (Muscle Memory) 71%; Edgerunner 70%.

### Netrunner / Hacker — `netrunner`

Hacks em fila e Overclock para limpar a sala sem precisar atirar. Sistema operacional: Tetratronic Rippler, Militech Canto, Militech Paraline ou Raven Microcyber. Dificuldade: difícil.
Evidência: 9 fontes com build completa e 6 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: S (Netrunner, Blackwall Netrunner), A (Katana Netrunner, Monowire, D Netrunner), B (Dual Pistol Netrunner); G2A: 2º de 10 (Ultimate Netrunner).
**Prioridade de atributos:** Inteligência > Habilidade Técnica > Corpo > Reflexos > Moral.
**Classes de arma sugeridas, da melhor para a pior:** Armas inteligentes (`smart`), Pistolas e revólveres (`handguns`), Fuzis de assalto e submetralhadoras (`ar_smg`), Escopetas e metralhadoras (`shotgun_lmg`), Lâminas (`blades`).
**Atributos no nível 60 com armas inteligentes:** Corpo 20, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 6.
**Mediana das fontes:** Corpo 16, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 9.
**Marcos do arquétipo, em ordem:** Inteligência 9 → Habilidade Técnica 9 → Inteligência 15 → Inteligência 20 → Corpo 15 → Habilidade Técnica 15 → Habilidade Técnica 20 → Reflexos 9 → Corpo 20 → Reflexos 15 → Moral 6.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Corrida contra a mente (Race Against Mind) 100%; Ciclo de resposta (Feedback Loop) 100%; Domínio sequencial (Queue Mastery) 100%; Hack sequencial (Hack Queue) 100%; Sublimação (Sublimation) 100%; Otimização (Optimization) 100%; Exploração integrada (Embedded Exploit) 100%; Turbinagem (Overclock) 100%; Avanço (Dash) 100%; Analgésico (Painkiller) 100%; anti-CAI (ICEpick) 100%; Hack_raiz sequencial (Queue Hack_Root) 100%; Prioridade sequencial (Queue Prioritization) 100%; Aceleração sequencial (Queue Acceleration) 100%; Tudo cibernético (All Things Cyber) 100%; Pico de energia (Power Surge) 89%; Punk revitalizado (Renaissance Punk) 89%; Especulação (Speculation) 89%.

**Ordem de referência com 80 pontos, com armas inteligentes:** Especialista em aquisição 2/2 → Transferência de mira 3/3 → Sub-rotinas de precisão 1/1 → Otimização 1/1 → Exploração integrada 2/2 → Turbinagem 3/3 → Sinergia inteligente 1/1 → Especulação 1/1 → Recirculação 1/1 → Corrida contra a mente 1/1 → Sublimação 1/1 → Analgésico 1/1 → anti-CAI 1/1 → De olho em tudo 1/1 → Hack sequencial 2/2 → Aceleração sequencial 3/3 → Domínio sequencial 1/1 → Ciclo de resposta 1/1 → Hack_raiz sequencial 1/1 → Prioridade sequencial 1/1 → Tudo cibernético 2/2 → Escorregadio 1/1 → Avanço 2/2 → Pico de energia 1/1 → Punk revitalizado 1/1 → Velocidade terminal 1/1 → Transbordamento 1/1 → Sobrecarga de sistema 1/1 → Prisma de alvos 1/1 → Reciclagem de dados 1/1 → Comigo ninguém pode 1/1 → Constituição do cromo 1/1 → Daemon sangrento 1/1 → Vício em endorfina 1/1 → Licença cromática 3/3 → Garantia estendida 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Tempo emprestado 1/1 → Mente calma 1/1 → Propagação de proximidade 1/1 → Sem escapatória 1/1 → Contra-hack 1/1 → Finalizador: eletrizante 1/1 → Avanço aéreo 3/3 → Atualização de driver 1/1 → Perícia em chips 1/1 → Criptografia 1/1 → Hack automobilístico 1/1 → Sifão 1/1 → Ciborgue 1/1 → Edgerunner 1/1 → Subordinação 1/1 → Acrobacia aérea 1/1 → Aviso: perigo de explosão 1/1 → Parkour! 1/1 → Avanço doido 1/1 → Memória muscular 1/1 → Aerodinâmica 1/1 → Vício em velocidade 1/1.

**Fontes divergem sobre:** Edgerunner 58%; Hack automobilístico 56%; Daemon sangrento 56%; Parkour! 53%; Sifão 51%; Recirculação 51%; Especialista em aquisição 51%; Sub-rotinas de precisão 51%; Transferência de mira 51%; Sinergia inteligente 51%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Tetratronic Rippler | Sistema operacional | 16 | 16 | mais RAM; +15% dano de arma em alvo sob hack que não seja de Combate |
| Ex-disco (Ex-Disk) | Córtex frontal | 10 | 26 | +6 RAM e carregamento mais rápido |
| Melhoria de RAM (RAM Upgrade) | Córtex frontal | 8 | 34 | aumenta recuperação de RAM |
| Óptica Kiroshi "Sentinela" (Kiroshi Sentry Optics) | Rosto | 2 | 36 | opção barata |
| Gerenciamento de RAM Camillo (Camillo RAM Manager) | Córtex frontal | 8 | 44 | recupera RAM quando fica baixa |
| Biomonitor | Circulatório | 14 | 58 | cura automática com vida baixa |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 66 | pulo duplo |
| SmartLink (Smart Link) | Mãos | 4 | 70 | obrigatório para armas inteligentes |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 74 | armadura barata |
| Malha Cogito (Cogito Lattice) | Pele | 10 | 84 | armadura com RAM baixa |
| F-nix (Feen-X) | Esqueleto | 13 | 97 | recuperação de RAM de emergência |
| Monofio elétrico (Electrifying Monowire)† | Braços | 8 | 105 | — |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 115 | cura por abate |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 129 | chance e força de mitigação |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 134 | tempo lento com vida baixa |
| Contracouraça (Countershell)† | Pele | 10 | 144 | +50% chance de mitigação após golpe forte |
| Ossos de titânio (Titanium Bones)† | Esqueleto | 5 | 149 | carga; preenche espaço barato |
| Acelerador sináptico (Synaptic Accelerator)† | Sistema nervoso | 5 | 154 | tempo lento ao ser detectado |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 169 | cura instantânea; ativa Descarga de adrenalina |
| Recuperação de RAM (RAM Recoup) | Esqueleto | 11 | 180 | — |
| Otimizador cibersomático COX-2 (COX-2 Cybersomatic Optimizer)* | Córtex frontal | 50 | 230 | hacks sempre críticos; -4 RAM |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 278 | abates reduzem recargas |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 291 | força de mitigação |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 323 | vida percentual |
| Converte-dor (Painducer) | Pele | 24 | 347 | — |
| Monofio (Monowire) | Braços | 8 | 355 | — |
| Estimulante de memória (Memory Boost) | Córtex frontal | 18 | 373 | RAM ao abater |
| Evasão de ameaças (ThreatEvac)† | Circulatório | 5 | 378 | — |

**Armas:** Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Fenrir: submetralhadora de potência incendiária; Yinglong: submetralhadora inteligente com PEM; Genjiroh: pistola inteligente; Hércules 3AX (Hercules 3AX): fuzil de assalto inteligente; Pizdets: submetralhadora inteligente; Ba Xing Chong: escopeta inteligente.
**Hacks:** Alvo único: Erro de cibernética → Curto-circuito → Esgotamento de sinapse (Erro de cibernética acumula e multiplica o resto). Grupo: Contágio → Superaquecer (veneno se espalha e explode com fogo). Chefe: Erro de cibernética → 3x Contágio, depois Erro de cibernética → 3x Esgotamento de sinapse (exige Domínio sequencial). Dano máximo (fila do Kiwi): Erro de cibernética → Curto-circuito → Choque sônico → Esgotamento de sinapse (chefes e elites; o Sonic Shock ativa o Embedded Exploit no Synapse Burnout; pede 30+ de RAM total). Overclock infinito: Erro de cibernética → Erro de cibernética → Esgotamento de sinapse → Choque sônico (combate aberto contra grupos; Blood Daemon devolve a vida gasta no Overclock). Abate sem rastreio: Choque sônico → Esgotamento de sinapse (hack encoberto primeiro; matar na hora impede o rastreio). Blackwall: Choque sônico → Portal da barreira negra (só com o ciberdeque Militech Canto).

**Ciclo de combate:** Ping pela câmera ou de longe → Cyberware Malfunction para marcar → Synapse Burnout ou Short Circuit para matar → Overclock quando a RAM acaba, com itens de cura e Adrenaline Rush segurando a vida → arma inteligente com Recirculation para recuperar RAM.
**Ponto fraco:** Começo de jogo fraco até liberar o Overclock; depende de RAM, fila e vida; alguns inimigos resistem a hacks (o MaxTac ignora Reboot Optics).
**Variações:** Trocar o Tetratronic Rippler pelo Militech Canto (Blackwall Gateway com escopeta inteligente) ou pelo Raven Microcyber com katana; Monofio com Siphon e Finisher: Live Wire para recuperar RAM de perto.

### Netrunner inteligente (híbrido) — `smart_netrunner`

Armas inteligentes miram sozinhas; os hacks aumentam o dano de cada tiro. Sistema operacional: Militech Paraline ou Tetratronic Rippler. Dificuldade: média.
Evidência: 4 fontes com build completa e 1 parciais. Confiança média. Mistura: 30% de `netrunner`.

**Ranking nas fontes:** Gamestegy: S (Smart Weapons Build, Netgunner); G2A: 7º de 10 (Smart Weapon Netrunner).
**Prioridade de atributos:** Inteligência > Reflexos > Habilidade Técnica > Corpo > Moral.
**Classes de arma sugeridas, da melhor para a pior:** Armas inteligentes (`smart`), Fuzis de assalto e submetralhadoras (`ar_smg`), Escopetas e metralhadoras (`shotgun_lmg`), Pistolas e revólveres (`handguns`).
**Atributos no nível 60 com armas inteligentes:** Corpo 15, Reflexos 20, Inteligência 20, Habilidade Técnica 15, Moral 11.
**Mediana das fontes:** Corpo 15, Reflexos 20, Inteligência 20, Habilidade Técnica 20, Moral 6.
**Marcos do arquétipo, em ordem:** Inteligência 9 → Reflexos 9 → Inteligência 15 → Inteligência 20 → Reflexos 15 → Habilidade Técnica 9 → Reflexos 20 → Corpo 15 → Habilidade Técnica 15 → Moral 11.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Especialista em aquisição (Acquisition Specialist) 100%; Sem escapatória (No Escape) 100%; Otimização (Optimization) 100%; Turbinagem (Overclock) 100%; Velocidade terminal (Terminal Velocity) 100%; Sub-rotinas de precisão (Precision Subroutines) 100%; Transferência de mira (Target Lock Transfer) 100%; Recirculação (Recirculation) 75%; Atirador de elite (Sharpshooter) 100%; Especulação (Speculation) 75%; Hack sequencial (Hack Queue) 75%; Transbordamento (Spillover) 75%; Sublimação (Sublimation) 100%; Exploração integrada (Embedded Exploit) 100%; Avanço (Dash) 100%; Sinergia inteligente (Smart Synergy) 75%; Prisma de alvos (Targeting Prism) 75%; Domínio sequencial (Queue Mastery) 50%.

**Ordem de referência com 80 pontos, com armas inteligentes:** Especialista em aquisição 2/2 → Sub-rotinas de precisão 1/1 → Transferência de mira 3/3 → Velocidade terminal 1/1 → Sem escapatória 1/1 → Prisma de alvos 1/1 → Otimização 1/1 → Exploração integrada 2/2 → Especulação 1/1 → Recirculação 1/1 → Turbinagem 3/3 → Sinergia inteligente 1/1 → Transbordamento 1/1 → Sublimação 1/1 → De olho em tudo 1/1 → Hack sequencial 2/2 → Escorregadio 1/1 → Avanço 2/2 → Avanço aéreo 3/3 → Sobrecarga de sistema 1/1 → Pico de energia 1/1 → Analgésico 1/1 → Descarga de adrenalina 3/3 → Tudo cibernético 2/2 → Licença cromática 3/3 → Punk revitalizado 1/1 → Subordinação 1/1 → Aceleração sequencial 3/3 → Domínio sequencial 1/1 → Acrobacia aérea 1/1 → Sede de guerra 1/1 → Transfusão 1/1 → Atualização de driver 1/1 → Prioridade sequencial 1/1 → Ciborgue 1/1 → Mente calma 1/1 → Primeiros socorros 1/1 → Exército de uma pessoa só 1/1 → Garantia estendida 1/1 → Comigo ninguém pode 1/1 → Aerodinâmica 1/1 → Aberração da vida 2/2 → Vício em endorfina 1/1 → Constituição do cromo 1/1 → Jamanta 1/1 → Duro na queda 1/1 → Multitarefa 1/1 → Piromania 3/3 → Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → Perícia em chips 1/1 → Ciclo de resposta 1/1 → Hack_raiz sequencial 1/1 → Atirar para relaxar 1/1 → A prática leva à perfeição 1/1 → Submetraca 1/1 → Propagação de proximidade 1/1.

**Fontes divergem sobre:** Vício em velocidade 50%; Memória muscular 50%; Gosto por variedade 50%; Pulso firme 50%; Tiro ao vento 50%; Sal na ferida 50%; Vento a favor 50%; Tempo emprestado 50%; Perícia em chips 50%; Escudo de calor 50%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Paraline | Sistema operacional | 14 | 14 | versátil e barato; bom com Monofio e armas inteligentes |
| SmartLink (Smart Link) | Mãos | 4 | 18 | obrigatório para armas inteligentes |
| Óptica Kiroshi "Clarividente" (Kiroshi Clairvoyant Optics) | Rosto | 8 | 26 | realça inimigos |
| Melhoria de RAM (RAM Upgrade) | Córtex frontal | 8 | 34 | aumenta recuperação de RAM |
| Estimulante de memória (Memory Boost) | Córtex frontal | 18 | 52 | RAM ao abater |
| Biomonitor | Circulatório | 14 | 66 | cura automática com vida baixa |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 81 | cura instantânea; ativa Descarga de adrenalina |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 89 | pulo duplo |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 93 | armadura barata |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 106 | força de mitigação |
| Recuperação de RAM (RAM Recoup) | Esqueleto | 11 | 117 | — |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 131 | chance e força de mitigação |
| Monofio elétrico (Electrifying Monowire)† | Braços | 8 | 139 | — |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 149 | cura por abate |
| Ex-disco (Ex-Disk) | Córtex frontal | 10 | 159 | +6 RAM e carregamento mais rápido |
| Ossos de titânio (Titanium Bones)† | Esqueleto | 5 | 164 | carga; preenche espaço barato |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 169 | tempo lento com vida baixa |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 201 | vida percentual |
| AutoCAI (Self-ICE) | Córtex frontal | 5 | 206 | bloqueia hack inimigo |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 254 | abates reduzem recargas |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 284 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 296 | tempo lento ao mirar no avanço |
| Interface visual de profundidade de campo (Deep-field Visual Interface)* | Sistema nervoso | 40 | 336 | — |
| Contracouraça (Countershell)† | Pele | 10 | 346 | +50% chance de mitigação após golpe forte |
| Evasão de ameaças (ThreatEvac)† | Circulatório | 5 | 351 | — |
| F-nix (Feen-X) | Esqueleto | 13 | 364 | recuperação de RAM de emergência |
| Malha Cogito (Cogito Lattice) | Pele | 10 | 374 | armadura com RAM baixa |

**Armas:** Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Yinglong: submetralhadora inteligente com PEM; Pizdets: submetralhadora inteligente; Chesapeake: submetralhadora inteligente; Hércules 3AX (Hercules 3AX): fuzil de assalto inteligente; Ba Xing Chong: escopeta inteligente; Genjiroh: pistola inteligente.
**Hacks:** Abertura: Travar arma → Erro de cibernética (Travar arma dá crítico para arma inteligente a partir do T5). Dano máximo com arma inteligente: Ping → Reiniciar ópticas → Erro de cibernética → Superaquecer → Travar arma (depois atirar com zoom para acertar a cabeça). Fila barata: Erro de cibernética → Curto-circuito (funciona desde o começo do jogo).

**Ciclo de combate:** Fila de hacks para enfraquecer o alvo → segurar o gatilho da SMG inteligente → Recirculation devolve RAM a cada abate → Overclock para mais uma fila.
**Ponto fraco:** Demora para travar a mira e gasta muita munição.
**Variações:** Escopeta inteligente (Ba Xing Chong) ou fuzil inteligente no lugar da SMG; Tetratronic Rippler no lugar do Paraline para mais dano por hack.

### Ninja / Samurai (lâminas) — `blades`

Katana com Sandevistan, Dash e desvio de balas. Sistema operacional: Militech "Apogeu" Sandevistan, Militech "Falcon" Sandevistan ou Sandevistan Dynalar. Dificuldade: média.
Evidência: 7 fontes com build completa e 2 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: S (Samurai Katana, Sandevistan), A (Blades, Katana Pistol, Mantis Blade); G2A: 1º de 10 (Bullet-Time Ninja).
**Prioridade de atributos:** Reflexos > Habilidade Técnica > Corpo > Moral > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Lâminas (`blades`), Armas de arremesso (`throwing`), Pistolas e revólveres (`handguns`), Escopetas e metralhadoras (`shotgun_lmg`).
**Atributos no nível 60 com lâminas:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos do arquétipo, em ordem:** Reflexos 9 → Habilidade Técnica 9 → Reflexos 15 → Reflexos 20 → Habilidade Técnica 15 → Habilidade Técnica 20 → Corpo 15 → Corpo 20 → Moral 9 → Moral 18.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Sanguinário (Slaughterhouse) 100%; Finalizador: espadachim (Finisher: Bladerunner) 100%; Chumbo e aço (Lead and Steel) 100%; Clarão de aço (Flash of Steel) 100%; Oportunista (Opportunist) 100%; Essa vai longe (Going the Distance) 100%; Avanço (Dash) 100%; Reflexão de balas (Bullet Deflect) 86%; Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Avanço doido (Mad Dash) 100%; Flash e trovão (Flash and Thunderclap) 86%; Visão dobrada (Seeing Double) 86%; Acrobacia aérea (Aerial Acrobat) 100%; Avanço aéreo (Air Dash) 100%; Vento a favor (Tailwind) 86%; Garantia estendida (Extended Warranty) 100%.

**Ordem de referência com 80 pontos, com lâminas:** Escorregadio 1/1 → Chumbo e aço 2/2 → Finalizador: espadachim 3/3 → Sanguinário 1/1 → Clarão de aço 1/1 → Oportunista 1/1 → Essa vai longe 1/1 → Reflexão de balas 1/1 → Visão dobrada 1/1 → Avanço 2/2 → Avanço doido 1/1 → Flash e trovão 1/1 → Avanço aéreo 3/3 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Acrobacia aérea 1/1 → Vento a favor 1/1 → Comigo ninguém pode 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Vício em endorfina 1/1 → Constituição do cromo 1/1 → Licença cromática 3/3 → Garantia estendida 1/1 → Edgerunner 1/1 → Aerodinâmica 1/1 → Tempo emprestado 1/1 → Balas lentas 1/1 → Instinto assassino 1/1 → Ciborgue 1/1 → Força irrefreável 1/1 → Ordem de silêncio 1/1 → Exército de uma pessoa só 1/1 → Parkour! 1/1 → Mente calma 1/1 → Duro na queda 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Piromania 3/3 → Deltajock 1/1 → Escudo de calor 1/1 → Sacrifício e ganho 1/1 → Primeiros socorros 1/1 → Transfusão 1/1 → Fuga rápida 1/1 → Bomba relógio 1/1 → Ambidestria 1/1 → Perícia felina 1/1 → Sequência bruta 1/1 → Super deslizada 1/1 → Vício em velocidade 1/1 → Memória muscular 1/1 → Fogo ainda mais amigo 1/1 → Dia de sorte 1/1 → Picada de escorpião 2/2 → Malabarista 3/3 → Finalizador: misericórdia 1/1 → Salto de predador 1/1 → Mão leve 1/1 → Eu sou diferente 1/1.

**Fontes divergem sobre:** Sacrifício e ganho 57%; Deltajock 57%; Transfusão 57%; Primeiros socorros 57%; Escudo de calor 57%; Ambidestria 57%; Vício em velocidade 43%; Super deslizada 43%; Sequência bruta 43%; Bomba relógio 43%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Mapeamento espacial (Spatial Mapping) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Apogeu" Sandevistan (Militech Apogee)* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 74 | chance crítica alta |
| Medula densa (Dense Marrow) | Esqueleto | 13 | 87 | +dano corpo a corpo, +custo de vigor |
| Microrrotores (Microrotors)† | Circulatório | 12 | 99 | velocidade de ataque corpo a corpo |
| Trançado de cabo (Handle Wrap) | Mãos | 8 | 107 | — |
| Apunhalador (Stabber)† | Sistema nervoso | 12 | 119 | crítico com lâminas e arremesso |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 127 | pulo duplo |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 131 | armadura barata |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 163 | vida percentual |
| Estimulante de adrenalina (Adrenaline Booster)† | Circulatório | 14 | 177 | — |
| Juntas biônicas (Bionic Joints) | Esqueleto | 6 | 183 | armadura; preenche espaço barato |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 191 | armadura e bônus tecnológico; exige Eu sou diferente |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 196 | tempo lento com vida baixa |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 201 | dano contra máquinas |
| Segundo Fôlego (Second Heart) | Circulatório | 30 | 231 | revive uma vez por recarga |
| Shock-n-Awe | Pele | 20 | 251 | — |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 299 | abates reduzem recargas |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 312 | força de mitigação |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 326 | chance e força de mitigação |
| Interface visual de profundidade de campo (Deep-field Visual Interface)* | Sistema nervoso | 40 | 366 | — |
| Contracouraça (Countershell)† | Pele | 10 | 376 | +50% chance de mitigação após golpe forte |
| Converte-dor (Painducer) | Pele | 24 | 400 | — |
| Biomonitor | Circulatório | 14 | 414 | cura automática com vida baixa |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 424 | cura por abate |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 439 | cura instantânea; ativa Descarga de adrenalina |
| Óptica Kiroshi "Profeta" (Kiroshi Doomsayer Optics) | Rosto | 2 | 441 | — |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 449 | — |
| Proxiescudo (ProxiShield) | Pele | 8 | 457 | — |
| Carapaça (Carapace)† | Pele | 13 | 470 | — |

**Armas:** Byakko: katana; Errata: katana térmica; Satori: katana; Nehan: faca; Bisturi (Scalpel): katana.

**Ciclo de combate:** Ligar o Sandevistan antes de entrar no grupo → Air Dash até o atirador mais perigoso → combo curto de katana → passar de inimigo em inimigo antes de o tempo voltar → guardar as finalizações (Bladerunner) para curar.
**Ponto fraco:** Perigoso quando o Sandevistan está em recarga ou quando não dá para alcançar o inimigo.
**Variações:** Lâminas louva-a-deus com Jailbreak e Spatial Mapping no lugar da katana; pistola de apoio (Katana Pistol); com Berserk no lugar do Sandevistan vira tanque.

### Solo / Tanque — `tank`

Corpo e Habilidade Técnica no máximo para aguentar fogo e esmagar de perto. Sistema operacional: Frenesi BioDyne, Frenesi Militech, Compressor de cromo, Militech "Apogeu" Sandevistan ou Sandevistan Dynalar. Dificuldade: fácil.
Evidência: 9 fontes com build completa e 5 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: S (Berserk), A (Solo, Gorilla Arms), B (Shotgun, Adam Smasher); G2A: 4º (Savage Slugger Solo) e 6º (Shotgun Tank) de 10.
**Prioridade de atributos:** Corpo > Habilidade Técnica > Reflexos > Moral > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Escopetas e metralhadoras (`shotgun_lmg`), Contundentes e Braços de gorila (`blunt`), Lâminas (`blades`).
**Atributos no nível 60 com escopetas e metralhadoras:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos do arquétipo, em ordem:** Corpo 9 → Habilidade Técnica 9 → Corpo 15 → Corpo 20 → Habilidade Técnica 15 → Habilidade Técnica 20 → Reflexos 9 → Reflexos 15 → Reflexos 20 → Moral 9 → Moral 18.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Tudo cibernético (All Things Cyber) 100%; Sacrifício e ganho (Pain to Gain) 100%; Avanço (Dash) 100%; Analgésico (Painkiller) 100%; Punk revitalizado (Renaissance Punk) 100%; Força irrefreável (Unstoppable Force) 100%; Escudo de calor (Heat Shield) 89%; Jamanta (Juggernaut) 100%; Descarga de adrenalina (Adrenaline Rush) 100%; Bomba relógio (Ticking Time Bomb) 78%; Licença cromática (License to Chrome) 100%; Edgerunner 89%; Garantia estendida (Extended Warranty) 100%; Mente calma (Calm Mind) 100%; Piromania (Pyromania) 89%; Duro na queda (Comeback Kid) 89%; Vício em endorfina (Dorph-head) 100%; Fogo ainda mais amigo (Friendlier Fire) 78%.

**Ordem de referência com 80 pontos, com escopetas e metralhadoras:** Morre! Morre! Morre! 2/2 → Obliteração espontânea 3/3 → Sinistro 1/1 → Descarga de sangue 1/1 → Carnificina cara a cara 1/1 → Como uma pena 1/1 → Lacerar e rasgar 1/1 → Balé de balas 1/1 → Não para, não para, não 1/1 → Tudo cibernético 2/2 → Analgésico 1/1 → Rompe-crânio 1/1 → Punk revitalizado 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Sede de sangue 1/1 → Sacrifício e ganho 1/1 → Escorregadio 1/1 → Avanço 2/2 → Força irrefreável 1/1 → Massacre 1/1 → Licença cromática 3/3 → Edgerunner 1/1 → Garantia estendida 1/1 → Mente calma 1/1 → Duro na queda 1/1 → Vício em endorfina 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Escudo de calor 1/1 → Bomba relógio 1/1 → Fogo ainda mais amigo 1/1 → Primeiros socorros 1/1 → Transfusão 1/1 → Ciborgue 1/1 → Comigo ninguém pode 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Parkour! 1/1 → Atualização de driver 1/1 → Vício em velocidade 1/1 → Aerodinâmica 1/1 → Tempo emprestado 1/1 → Constituição do cromo 1/1 → Ambidestria 1/1 → Exército de uma pessoa só 1/1 → Demolição 2/2 → Tremor 3/3 → Perícia em chips 1/1 → Avanço doido 1/1 → Finalizador: arremesso brutal 1/1 → Sequência bruta 1/1 → Cidade para queimar 1/1 → Sobras de demolição 1/1 → Eu sou diferente 1/1 → Memória muscular 1/1 → Epicentro 1/1 → Super deslizada 1/1 → Médico de campo 1/1 → Lança-morte 1/1 → Descoberta 1/1 → Vento a favor 1/1.

**Fontes divergem sobre:** Morre! Morre! Morre! 56%; Balé de balas 56%; Não para, não para, não 56%; Como uma pena 56%; Demolição 56%; Mata-moscas 56%; Absorção cinética 56%; Bate-volta 56%; Descoberta 56%; Obliteração espontânea 56%.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Compressor de cromo (Chrome Compressor)* | Sistema operacional | 0 | 0 | +40 a +70 de capacidade; ocupa o sistema operacional |
| Óptica Kiroshi "Sentinela" (Kiroshi Sentry Optics) | Rosto | 2 | 2 | opção barata |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 17 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 31 | cura automática com vida baixa |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 35 | armadura barata |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 43 | armadura e bônus tecnológico; exige Eu sou diferente |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 75 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 89 | chance e força de mitigação |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 97 | pulo duplo |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 110 | força de mitigação |
| Microgerador (Microgenerator) | Mãos | 9 | 119 | — |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 131 | reduz recuo |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 141 | cura por abate |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 146 | tempo lento com vida baixa |
| Braços de gorila (Gorilla Arms) | Braços | 8 | 154 | — |
| Parabelo (Para Bellum) | Esqueleto | 20 | 174 | — |
| Proxiescudo (ProxiShield) | Pele | 8 | 182 | — |
| Segundo Fôlego (Second Heart) | Circulatório | 30 | 212 | revive uma vez por recarga |
| Frenesi BioDyne (BioDyne Berserk) | Sistema operacional | 20 | 232 | Frenesi para corpo a corpo |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 262 | chance crítica alta |
| Medula densa (Dense Marrow) | Esqueleto | 13 | 275 | +dano corpo a corpo, +custo de vigor |
| Microrrotores (Microrotors)† | Circulatório | 12 | 287 | velocidade de ataque corpo a corpo |
| Tornozelos fortificados (Fortified Ankles) | Pernas | 6 | 293 | melhor armadura por ponto de capacidade |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 298 | dano contra máquinas |
| Trançado de cabo (Handle Wrap) | Mãos | 8 | 306 | — |
| Quitina (Chitin)* | Pele | 40 | 346 | — |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 394 | abates reduzem recargas |
| Shock-n-Awe | Pele | 20 | 414 | — |
| Contracouraça (Countershell)† | Pele | 10 | 424 | +50% chance de mitigação após golpe forte |
| Converte-dor (Painducer) | Pele | 24 | 448 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 483 | — |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 491 | — |

**Armas:** Tripa (Guts): escopeta de potência; Soberania (Sovereign): escopeta de potência de cano duplo; Ordem (Order): escopeta tecnológica de cano duplo; Bloody Maria: escopeta de potência; Dezertora (Dezerter): escopeta de potência de cano duplo; O Carrasco (The Headsman): escopeta de potência; Martelo da Sasquatch (Sasquatch's Hammer): martelo; Taco de baseball banhado a ouro (Gold-Plated Baseball Bat): taco; Lei de Murphy (Murphy's Law): contundente de uma mão; Ba Xing Chong: escopeta inteligente.

**Ciclo de combate:** Usar item de cura para ganhar adrenalina (Adrenaline Rush) → avançar sob fogo com o Berserk → Quake e Wrecking Ball para controlar o grupo → arremessar corpos (Savage Sling) ou escopeta de perto → Pain to Gain recarrega a cura a cada abate.
**Ponto fraco:** Alvos voadores, distantes ou inacessíveis atrasam o build; pouca pressão a distância.
**Variações:** Berserk para corpo a corpo puro (Braços de gorila, martelo); Chrome Compressor ou Sandevistan para a versão de escopeta; lança-projéteis com Jailbreak, Doomlauncher e Launch Capacity Override (Rocket Doombringer).

### Pistoleiro / Duas armas — `gunslinger`

Duas pistolas ou revólveres de potência, com Focus e Deadeye para tiros na cabeça. Sistema operacional: Militech "Apogeu" Sandevistan. Dificuldade: média.
Evidência: 7 fontes com build completa e 1 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: A (Gunslinger – Dual Pistol); G2A: 3º de 10 (Dual-Wield Gunslinger).
**Prioridade de atributos:** Moral > Reflexos > Habilidade Técnica > Corpo > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Pistolas e revólveres (`handguns`), Fuzis de precisão (`precision`), Lâminas (`blades`).
**Atributos no nível 60 com pistolas e revólveres:** Corpo 18, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Mediana das fontes:** Corpo 18, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos do arquétipo, em ordem:** Moral 9 → Habilidade Técnica 9 → Moral 15 → Moral 20 → Reflexos 9 → Habilidade Técnica 15 → Habilidade Técnica 20 → Reflexos 15 → Corpo 15 → Reflexos 20 → Corpo 18.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Avanço (Dash) 100%; Morte à distância (California Reaper) 100%; Disparo longo (Long Shot) 100%; Analgésico (Painkiller) 100%; Matar ou morrer (High Noon) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%; Molezinha (No Sweat) 100%; Correr e atirar (Run 'N' Gun) 86%; Recarregue e repita (Rinse and Reload) 100%; Respiração profunda (Deep Breath) 100%; Mano a mano (Head to Head) 100%; Saque rápido (Quick Draw) 86%; Edgerunner 100%; Garantia estendida (Extended Warranty) 100%; Comigo ninguém pode (Can't Touch This) 100%; Jamanta (Juggernaut) 100%; Descarga de adrenalina (Adrenaline Rush) 100%.

**Ordem de referência com 80 pontos, com pistolas e revólveres:** Foco 2/2 → Mira certeira 3/3 → Matar ou morrer 1/1 → Morte à distância 1/1 → Disparo longo 1/1 → Mano a mano 1/1 → Respiração profunda 1/1 → Molezinha 1/1 → Recarregue e repita 1/1 → Saque rápido 1/1 → Correr e atirar 1/1 → Nervos de tungstênio 1/1 → Treta em dobro 2/2 → Duas mãos direitas 1/1 → Tequila tripla 1/1 → Pitada de amor 1/1 → Desce dois, desce mais 1/1 → Rojão! 1/1 → Analgésico 1/1 → Escorregadio 1/1 → Avanço 2/2 → Comigo ninguém pode 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Tudo cibernético 2/2 → Licença cromática 3/3 → Edgerunner 1/1 → Garantia estendida 1/1 → Vício em endorfina 1/1 → Punk revitalizado 1/1 → Parkour! 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Ciborgue 1/1 → Sequência bruta 1/1 → Multitarefa 1/1 → Super deslizada 1/1 → Memória muscular 1/1 → Mente calma 1/1 → Vício em velocidade 1/1 → Pulso firme 1/1 → Exército de uma pessoa só 1/1 → Dia de sorte 1/1 → Constituição do cromo 1/1 → Força irrefreável 1/1 → Duro na queda 1/1 → Ambidestria 1/1 → Avanço doido 1/1 → Avanço aéreo 3/3 → Aerodinâmica 1/1 → Acrobacia aérea 1/1 → Perícia felina 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Eu sou diferente 1/1 → Tempo emprestado 1/1 → Médico de campo 1/1 → Instinto assassino 1/1 → Ordem de silêncio 1/1 → Guerreiro da estrada 1/1 → Piromania 3/3 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Bomba relógio 1/1 → Transfusão 1/1.

**Fontes divergem sobre:** Transfusão 57%; Médico de campo 57%; Piromania 57%; Fogo ainda mais amigo 57%; Lança-morte 57%; Eu sou diferente 57%; Bomba relógio 57%; Vento a favor 43%; Primeiros socorros 43%; Cidade para queimar 43%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Falcon" Sandevistan (Militech Falcon)* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 69 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 81 | tempo lento ao mirar no avanço |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 84 | melhora o Kerenzikov por custo mínimo |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 96 | reduz recuo |
| Coprocessador balístico (Ballistic Coprocessor) | Mãos | 2 | 98 | melhora ricochete de armas Power |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 106 | pulo duplo |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 121 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 135 | cura automática com vida baixa |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 139 | armadura barata |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 171 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 185 | chance e força de mitigação |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 193 | — |
| AutoCAI (Self-ICE) | Córtex frontal | 5 | 198 | bloqueia hack inimigo |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 203 | dano contra máquinas |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 216 | força de mitigação |
| Contracouraça (Countershell)† | Pele | 10 | 226 | +50% chance de mitigação após golpe forte |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 236 | cura por abate |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 284 | abates reduzem recargas |
| Moldura cinética (Kinetic Frame) | Esqueleto | 13 | 297 | — |
| Suporte do córtex visual (Visual Cortex Support)† | Sistema nervoso | 20 | 317 | — |
| Converte-dor (Painducer) | Pele | 24 | 341 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 376 | — |
| Evasão de ameaças (ThreatEvac)† | Circulatório | 5 | 381 | — |
| Braços de gorila (Gorilla Arms) | Braços | 8 | 389 | — |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 394 | tempo lento com vida baixa |

**Armas:** Malorian Arms 3516: pistola de potência; La Chingona Dorada: par de pistolas de potência; Orgulho (Pride): pistola de potência; Anistia (Amnesty): revólver de potência; Fiel (Ol' Reliable): revólver de potência com mira; Arcanjo (Archangel): revólver de potência; Kongou: pistola de potência; Noite Macabra (Dying Night): pistola de potência.

**Ciclo de combate:** Mirar com vigor cheio para ativar Focus e Deadeye → tiros na cabeça; cada abate renova o Focus (Head to Head) e devolve vigor (California Reaper) → High Noon acelera a recarga → Sandevistan para alinhar várias cabeças.
**Ponto fraco:** O ramo Double Trouble só vale para pistolas e revólveres de potência; inimigos com muita vida e pouca munição de pistola pesam quando se erra a cabeça.
**Variações:** Revólver único e pesado (Archangel) no lugar das duas pistolas; katana de apoio (Katana Pistol); com ciberdeque vira o Dual Pistol Netrunner.

### Furtivo / Assassino — `stealth`

Abates silenciosos agachado, camuflagem óptica e saída de combate pela Relic. Sistema operacional: Militech "Apogeu" Sandevistan ou Tetratronic Rippler. Dificuldade: média.
Evidência: 10 fontes com build completa e 2 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: S (Stealth Netrunner), A (Stealth, Corpo Assassin, Ninja), B (Throwing Knife); G2A: 5º de 10 (Stealth Assassin).
**Prioridade de atributos:** Moral > Habilidade Técnica > Reflexos > Inteligência > Corpo.
**Classes de arma sugeridas, da melhor para a pior:** Armas de arremesso (`throwing`), Fuzis de precisão (`precision`), Lâminas (`blades`), Pistolas e revólveres (`handguns`), Armas tecnológicas (`tech`).
**Atributos no nível 60 com armas de arremesso:** Corpo 15, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 15, Reflexos 16, Inteligência 9.5, Habilidade Técnica 20, Moral 20.
**Marcos do arquétipo, em ordem:** Moral 9 → Habilidade Técnica 9 → Moral 15 → Moral 20 → Reflexos 9 → Habilidade Técnica 15 → Habilidade Técnica 20 → Corpo 15 → Reflexos 15 → Reflexos 20.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Ordem de silêncio (Gag Order) 90%; Instinto assassino (Killer Instinct) 90%; Perícia felina (Feline Footwork) 90%; Avanço (Dash) 80%; Ninjutsu 80%; Morte rasteira (Creeping Death) 80%; Sumiço (Vanishing Act) 70%; Escorregadio (Slippery) 100%; Tempo emprestado (Borrowed Time) 90%; Garantia estendida (Extended Warranty) 90%; Finalizador: misericórdia (Finisher: Act of Mercy) 60%; Picada de escorpião (Scorpion Sting) 60%; Malabarista (Juggler) 60%; Aberração da vida (Health Freak) 90%; Vício em endorfina (Dorph-head) 90%.

**Ordem de referência com 80 pontos, com armas de arremesso:** Picada de escorpião 2/2 → Malabarista 3/3 → Finalizador: misericórdia 1/1 → Salto de predador 1/1 → Mão leve 1/1 → Parasita 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Corrosão 1/1 → Neurotoxina 1/1 → Absorção de toxina acelerada 1/1 → Instinto assassino 1/1 → Ordem de silêncio 1/1 → Perícia felina 1/1 → Passar adiante 1/1 → Ninjutsu 3/3 → Estilo acima de substância 1/1 → Escorregadio 1/1 → Avanço 2/2 → Morte rasteira 1/1 → Sumiço 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Tempo emprestado 1/1 → Licença cromática 3/3 → Garantia estendida 1/1 → Vício em endorfina 1/1 → Ponto cego 1/1 → Constituição do cromo 1/1 → Fuga rápida 1/1 → Comigo ninguém pode 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Serpentina 1/1 → Avanço shinobi 1/1 → Ciborgue 1/1 → Avanço aéreo 3/3 → Parkour! 1/1 → Transfusão 1/1 → Duro na queda 1/1 → Memória muscular 1/1 → Atualização de driver 1/1 → Mente calma 1/1 → Força irrefreável 1/1 → Edgerunner 1/1 → Pulso firme 1/1 → Multitarefa 1/1 → Primeiros socorros 1/1 → Acrobacia aérea 1/1 → Aerodinâmica 1/1 → Vício em velocidade 1/1 → Perícia em chips 1/1 → Ambidestria 1/1 → Foco 2/2 → Mira certeira 3/3 → Nervos de tungstênio 1/1 → Disparo longo 1/1 → Médico de campo 1/1 → Exército de uma pessoa só 1/1 → Deltajock 1/1 → Avanço doido 1/1 → Eu sou diferente 1/1.

**Fontes divergem sobre:** Mente calma 60%; Força irrefreável 60%; Multitarefa 60%; Pulso firme 60%; Transfusão 60%; Atualização de driver 60%; Ponto cego 60%; Fuga rápida 60%; Picada de escorpião 60%; Salto de predador 60%.

**Relic, em ordem:** Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Mapeamento espacial (Spatial Mapping) [1] → Adição de lançamentos (Launch Capacity Override) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Apogeu" Sandevistan (Militech Apogee)* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Óptica Kiroshi "Clarividente" (Kiroshi Clairvoyant Optics) | Rosto | 8 | 52 | realça inimigos |
| Camuflagem óptica (Optical Camo) | Pele | 16 | 68 | -90% de visibilidade por alguns segundos |
| Trançado de cabo (Handle Wrap) | Mãos | 8 | 76 | — |
| Apunhalador (Stabber)† | Sistema nervoso | 12 | 88 | crítico com lâminas e arremesso |
| Kerenzikov | Sistema nervoso | 12 | 100 | tempo lento ao mirar no avanço |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 115 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 129 | cura automática com vida baixa |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 137 | pulo duplo |
| Patas de lince (Lynx Paws) | Pernas | 5 | 142 | passos silenciosos |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 146 | armadura barata |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 178 | vida percentual |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 191 | força de mitigação |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 196 | tempo lento com vida baixa |
| AutoCAI (Self-ICE) | Córtex frontal | 5 | 201 | bloqueia hack inimigo |
| Coprocessador balístico (Ballistic Coprocessor) | Mãos | 2 | 203 | melhora ricochete de armas Power |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 213 | cura por abate |
| Braços de gorila (Gorilla Arms) | Braços | 8 | 221 | — |
| Tetratronic Rippler | Sistema operacional | 16 | 237 | mais RAM; +15% dano de arma em alvo sob hack que não seja de Combate |
| Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics) | Rosto | 10 | 247 | mostra inimigos atrás de cobertura |
| Ex-disco (Ex-Disk) | Córtex frontal | 10 | 257 | +6 RAM e carregamento mais rápido |
| Gerenciamento de RAM Camillo (Camillo RAM Manager) | Córtex frontal | 8 | 265 | recupera RAM quando fica baixa |
| Acelerador sináptico (Synaptic Accelerator)† | Sistema nervoso | 5 | 270 | tempo lento ao ser detectado |
| Monofio elétrico (Electrifying Monowire)† | Braços | 8 | 278 | — |
| Juntas biônicas (Bionic Joints) | Esqueleto | 6 | 284 | armadura; preenche espaço barato |
| Ossos de titânio (Titanium Bones)† | Esqueleto | 5 | 289 | carga; preenche espaço barato |
| Defenzikov | Pele | 16 | 305 | defesa após Kerenzikov |
| Microgerador (Microgenerator) | Mãos | 9 | 314 | — |
| Otimizador cibersomático COX-2 (COX-2 Cybersomatic Optimizer)* | Córtex frontal | 50 | 364 | hacks sempre críticos; -4 RAM |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 412 | abates reduzem recargas |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 426 | chance e força de mitigação |
| Contracouraça (Countershell)† | Pele | 10 | 436 | +50% chance de mitigação após golpe forte |
| Óptica Kiroshi "Profeta" (Kiroshi Doomsayer Optics) | Rosto | 2 | 438 | — |
| Moldura cinética (Kinetic Frame) | Esqueleto | 13 | 451 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 486 | — |
| Mamba-negra (Black Mamba)† | Circulatório | 16 | 502 | — |

**Armas:** Caça-cabeças (Headhunter): faca de arremesso; Presa-azul (Blue Fang): faca de arremesso; Nehan: faca; Sua Majestade (Her Majesty): pistola de potência silenciada; Sentinela (Overwatch): fuzil de alta precisão de potência, silenciado; Rasetsu: fuzil de alta precisão tecnológico; Descoberta (Breakthrough): fuzil de alta precisão tecnológico; Fiel (Ol' Reliable): revólver de potência com mira; Arcanjo (Archangel): revólver de potência; Orgulho (Pride): pistola de potência; Mancenilha (Mancinella): revólver de potência.
**Hacks:** Com ciberdeque: Ping → Reiniciar ópticas → Choque sônico (controle antes da faca). Fila furtiva: Memória formatada T4 → Reiniciar ópticas T5 → Choque sônico T5+ (desmaia o alvo sem rastreio; exige fila de 3). Fila de combate: Erro de cibernética → Curto-circuito → Reiniciar ópticas → Esgotamento de sinapse (fila de 4, com o hack mais caro por último). Reconhecimento: Ping T3+ (revela rede e dispositivos). Abate furtivo sem rastreio: Memória formatada → Reiniciar ópticas → Choque sônico (com ciberdeque; Memory Wipe T4 basta, Sonic Shock T5+). Abate furtivo com System Collapse: Reiniciar ópticas → Memória formatada → Choque sônico → Colapso de sistema (com ciberdeque; tira o alvo de vez). Isca e reforço: Isca → Pedir reforços (pela câmera, junta os inimigos num ponto). Reconhecimento: Ping (revela inimigos e dispositivos da rede).

**Ciclo de combate:** Ping (com ciberdeque) → andar agachado com Ninjutsu e Serpentine → tiro silenciado na cabeça (Killer Instinct) ou faca de arremesso → se for detectado, Optical Camo com Emergency Cloaking para sair do combate e recomeçar.
**Ponto fraco:** Bem menos confortável depois do alarme e em chefes obrigatórios; elites nem sempre caem com um tiro (a Pride é a exceção citada).
**Variações:** Ciberdeque (Tetratronic Rippler) com fila furtiva no lugar do Sandevistan (Corpo Assassin, Stealth Netrunner); facas de arremesso com katana (Ninja); fuzil tech Rasetsu para atravessar paredes.

### Engenheiro de armas tecnológicas — `tech`

Armas tecnológicas com tiro carregado (Bolt), explosivos e muita cibernética. Sistema operacional: Compressor de cromo, Militech "Apogeu" Sandevistan ou Sandevistan Dynalar. Dificuldade: difícil.
Evidência: 3 fontes com build completa e 1 parciais. Confiança média.

**Ranking nas fontes:** Gamestegy: A na lista e na página do build (o texto do ranking o comenta na seção B); G2A: 9º de 10 (Tech Weapon Engineer).
**Prioridade de atributos:** Habilidade Técnica > Moral > Corpo > Reflexos > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Armas tecnológicas (`tech`), Fuzis de precisão (`precision`), Escopetas e metralhadoras (`shotgun_lmg`).
**Atributos no nível 60 com armas tecnológicas:** Corpo 20, Reflexos 15, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 19, Reflexos 19, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos do arquétipo, em ordem:** Habilidade Técnica 9 → Habilidade Técnica 15 → Habilidade Técnica 20 → Moral 9 → Corpo 9 → Moral 15 → Corpo 15 → Moral 20 → Reflexos 9 → Corpo 20 → Reflexos 15.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Reação em cadeia (Chain Lightning) 100%; Raio (Bolt) 100%; Estado de choque (Shock Value) 100%; Relógio interno (Internal Clock) 100%; Tempestade de raios (Lightning Storm) 100%; Eu sou diferente (Built Different) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Tudo cibernético (All Things Cyber) 100%; Nervos de tungstênio (Nerves of Tungsten-Steel) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%; Edgerunner 100%; Ciborgue (Cyborg) 100%; Ambidestria (Ambidextrous) 100%; Licença cromática (License to Chrome) 100%; Tempo emprestado (Borrowed Time) 100%; Garantia estendida (Extended Warranty) 100%.

**Ordem de referência com 80 pontos, com armas tecnológicas:** Raio 3/3 → Reação em cadeia 1/1 → Relógio interno 1/1 → Tempestade de raios 1/1 → Estado de choque 1/1 → Em carga 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Licença cromática 3/3 → Eu sou diferente 1/1 → Edgerunner 1/1 → Ciborgue 1/1 → Ambidestria 1/1 → Escorregadio 1/1 → Avanço 2/2 → Garantia estendida 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Tempo emprestado 1/1 → Constituição do cromo 1/1 → Analgésico 1/1 → Piromania 3/3 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Avanço aéreo 3/3 → Comigo ninguém pode 1/1 → Descarga de adrenalina 3/3 → Vício em endorfina 1/1 → Cidade para queimar 1/1 → Perícia felina 1/1 → Acobertado 1/1 → Ponto cego 1/1 → Ninjutsu 3/3 → Morte rasteira 1/1 → Foco 2/2 → Mira certeira 3/3 → Nervos de tungstênio 1/1 → Bomba relógio 1/1 → Primeiros socorros 1/1 → Escudo de calor 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Aerodinâmica 1/1 → Duro na queda 1/1 → Mente calma 1/1 → Jamanta 1/1 → Recarregue e repita 1/1 → Morte à distância 1/1 → Disparo longo 1/1 → Mano a mano 1/1 → Respiração profunda 1/1 → Matar ou morrer 1/1 → Automaníaco 1/1 → Estrada da fúria 1/1 → Avanço shinobi 1/1 → Alvo pequeno 1/1 → Saque rápido 1/1 → Serpentina 1/1 → Molezinha 1/1 → Sumiço 1/1.

**Fontes divergem sobre:** Vício em velocidade 33%; Exército de uma pessoa só 33%; Estrada da fúria 33%; Morre! Morre! Morre! 33%; Obliteração espontânea 33%; Descarga de sangue 33%; Sinistro 33%; Carnificina cara a cara 33%; Sede de sangue 33%; Força irrefreável 33%.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Remoção de limitador (Limiter Removal) [1] → Mapeamento espacial (Spatial Mapping) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Apogeu" Sandevistan (Militech Apogee)* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics) | Rosto | 10 | 54 | mostra inimigos atrás de cobertura |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 62 | armadura e bônus tecnológico; exige Eu sou diferente |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 74 | reduz recuo |
| Microgerador (Microgenerator) | Mãos | 9 | 83 | — |
| Camuflagem óptica (Optical Camo) | Pele | 16 | 99 | -90% de visibilidade por alguns segundos |
| Tornozelos fortificados (Fortified Ankles) | Pernas | 6 | 105 | melhor armadura por ponto de capacidade |
| Circuito de retorno (Feedback Circuit)† | Circulatório | 14 | 119 | — |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 133 | chance e força de mitigação |
| Módulo Newton (Newton Module) | Córtex frontal | 14 | 147 | — |
| Moldura cinética (Kinetic Frame) | Esqueleto | 13 | 160 | — |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 164 | armadura barata |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 196 | vida percentual |
| Suporte do córtex visual (Visual Cortex Support)† | Sistema nervoso | 20 | 216 | — |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 226 | cura por abate |
| Revestimento de embreagem (Clutch Padding)† | Circulatório | 12 | 238 | — |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 243 | dano contra máquinas |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 248 | tempo lento com vida baixa |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 296 | abates reduzem recargas |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 304 | — |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 317 | força de mitigação |
| Contracouraça (Countershell)† | Pele | 10 | 327 | +50% chance de mitigação após golpe forte |
| Biomonitor | Circulatório | 14 | 341 | cura automática com vida baixa |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 356 | cura instantânea; ativa Descarga de adrenalina |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 364 | pulo duplo |
| Conversor de adrenalina (Adrenaline Converter)† | Sistema nervoso | 6 | 370 | — |
| Shock-n-Awe | Pele | 20 | 390 | — |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 420 | chance crítica alta |

**Armas:** Descoberta (Breakthrough): fuzil de alta precisão tecnológico; Rasetsu: fuzil de alta precisão tecnológico; Viuveiro (Widow Maker): fuzil de precisão tecnológico; Martelo de Camarada (Comrade's Hammer): revólver tecnológico; Ordem (Order): escopeta tecnológica de cano duplo; Raiju: submetralhadora tecnológica.

**Ciclo de combate:** Carregar e soltar o tiro na janela do Bolt para dano extra e atravessar cobertura → Chain Lightning espalha choque → lança-projéteis e granadas acumulam Pyromania → Ticking Time Bomb no aperto.
**Ponto fraco:** O tiro carregado exige tempo e posição; soltar fora da janela desperdiça o tiro; o lança-projéteis rende pouco dano.
**Variações:** Sandevistan no lugar do Chrome Compressor para acertar o Bolt com calma; escopeta tech (Order) de perto; fuzil tech (Rasetsu, Breakthrough) de longe.

### Atirador de precisão — `sniper`

Fuzis de precisão e de elite com Focus, Deadeye e Long Shot. Sistema operacional: Militech "Apogeu" Sandevistan, Sandevistan Dynalar ou Tetratronic Rippler. Dificuldade: média.
Evidência: 3 fontes com build completa e 2 parciais. Confiança média.

**Ranking nas fontes:** Gamestegy: B (Sniper); G2A: 8º de 10 (Sniper and Precision Assassin).
**Prioridade de atributos:** Moral > Habilidade Técnica > Reflexos > Corpo > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Fuzis de precisão (`precision`), Pistolas e revólveres (`handguns`), Armas tecnológicas (`tech`).
**Atributos no nível 60 com fuzis de precisão:** Corpo 20, Reflexos 18, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Mediana das fontes:** Corpo 18, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos do arquétipo, em ordem:** Moral 9 → Habilidade Técnica 9 → Moral 15 → Moral 20 → Habilidade Técnica 15 → Habilidade Técnica 20 → Reflexos 9 → Corpo 15 → Reflexos 15 → Corpo 20 → Reflexos 18.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Nervos de tungstênio (Nerves of Tungsten-Steel) 100%; Respiração profunda (Deep Breath) 100%; Morte à distância (California Reaper) 100%; Disparo longo (Long Shot) 100%; Saque rápido (Quick Draw) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%; Molezinha (No Sweat) 100%; Recarregue e repita (Rinse and Reload) 100%; Avanço (Dash) 100%; Analgésico (Painkiller) 100%; Matar ou morrer (High Noon) 100%; Mano a mano (Head to Head) 100%; Edgerunner 100%; Tudo cibernético (All Things Cyber) 100%; Comigo ninguém pode (Can't Touch This) 100%; Descarga de adrenalina (Adrenaline Rush) 100%; Serpentina (Serpentine) 67%.

**Ordem de referência com 80 pontos, com fuzis de precisão:** Foco 2/2 → Mira certeira 3/3 → Disparo longo 1/1 → Morte à distância 1/1 → Nervos de tungstênio 1/1 → Molezinha 1/1 → Saque rápido 1/1 → Mano a mano 1/1 → Respiração profunda 1/1 → Matar ou morrer 1/1 → Recarregue e repita 1/1 → Perícia felina 1/1 → Analgésico 1/1 → Instinto assassino 1/1 → Escorregadio 1/1 → Avanço 2/2 → Tudo cibernético 2/2 → Comigo ninguém pode 1/1 → Descarga de adrenalina 3/3 → Licença cromática 3/3 → Edgerunner 1/1 → Ponto cego 1/1 → Punk revitalizado 1/1 → Ninjutsu 3/3 → Serpentina 1/1 → Morte rasteira 1/1 → Parkour! 1/1 → Acobertado 1/1 → Sumiço 1/1 → Ordem de silêncio 1/1 → Memória muscular 1/1 → Força irrefreável 1/1 → Ambidestria 1/1 → Atualização de driver 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Avanço aéreo 3/3 → Aerodinâmica 1/1 → Acrobacia aérea 1/1 → Tempo emprestado 1/1 → Garantia estendida 1/1 → Jamanta 1/1 → Vício em endorfina 1/1 → Constituição do cromo 1/1 → Vai com tudo 1/1 → Sobras de demolição 1/1 → Rojão! 1/1 → Super deslizada 1/1 → Fogo ainda mais amigo 1/1 → Médico de campo 1/1 → Avanço doido 1/1 → Escudo de calor 1/1 → Primeiros socorros 1/1 → Vício em velocidade 1/1 → Pulso firme 1/1 → Transfusão 1/1 → Exército de uma pessoa só 1/1 → Duro na queda 1/1 → Multitarefa 1/1 → Mente calma 1/1 → Ciborgue 1/1 → Promoção-relâmpago 1/1 → Avanço shinobi 1/1.

**Fontes divergem sobre:** Sacrifício e ganho 33%; Sequência bruta 33%; Vento a favor 33%; Perícia em chips 33%; Cidade para queimar 33%; Promoção-relâmpago 33%; Lança-morte 33%; Bomba relógio 33%; De olho em tudo 33%; Alvo pequeno 33%.

**Relic, em ordem:** Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Apogeu" Sandevistan (Militech Apogee)* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics) | Rosto | 10 | 54 | mostra inimigos atrás de cobertura |
| Camuflagem óptica (Optical Camo) | Pele | 16 | 70 | -90% de visibilidade por alguns segundos |
| Kerenzikov | Sistema nervoso | 12 | 82 | tempo lento ao mirar no avanço |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 85 | melhora o Kerenzikov por custo mínimo |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 97 | reduz recuo |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 105 | pulo duplo |
| Biomonitor | Circulatório | 14 | 119 | cura automática com vida baixa |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 123 | armadura barata |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 155 | vida percentual |
| Acelerador sináptico (Synaptic Accelerator)† | Sistema nervoso | 5 | 160 | tempo lento ao ser detectado |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 175 | cura instantânea; ativa Descarga de adrenalina |
| AutoCAI (Self-ICE) | Córtex frontal | 5 | 180 | bloqueia hack inimigo |
| Coprocessador balístico (Ballistic Coprocessor) | Mãos | 2 | 182 | melhora ricochete de armas Power |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 195 | força de mitigação |
| Contracouraça (Countershell)† | Pele | 10 | 205 | +50% chance de mitigação após golpe forte |
| Moldura cinética (Kinetic Frame) | Esqueleto | 13 | 218 | — |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 228 | cura por abate |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 276 | abates reduzem recargas |
| Óptica Kiroshi "Clarividente" (Kiroshi Clairvoyant Optics) | Rosto | 8 | 284 | realça inimigos |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 298 | chance e força de mitigação |
| Interface visual de profundidade de campo (Deep-field Visual Interface)* | Sistema nervoso | 40 | 338 | — |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 343 | tempo lento com vida baixa |
| Proteção de alcance (RangeGuard) | Pele | 11 | 354 | — |
| Microgerador (Microgenerator) | Mãos | 9 | 363 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 398 | — |
| Patas de lince (Lynx Paws) | Pernas | 5 | 403 | passos silenciosos |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 411 | — |

**Armas:** Sentinela (Overwatch): fuzil de alta precisão de potência, silenciado; Zero-Cinco (O'Five): fuzil de alta precisão de potência explosivo; Rasetsu: fuzil de alta precisão tecnológico; Descoberta (Breakthrough): fuzil de alta precisão tecnológico; Faisqueira (Sparky): fuzil de alta precisão de potência elétrico; Borzaya: fuzil de alta precisão de potência incendiário; Sua Majestade (Her Majesty): pistola de potência silenciada; Mancenilha (Mancinella): revólver de potência.
**Hacks:** Reconhecimento: Ping (só com ciberdeque; ajuda a seguir os inimigos pelo cenário).

**Ciclo de combate:** Estudar o local do alto → primeiro tiro silenciado (Overwatch) com Focus → Deadeye e Nerves of Tungsten-Steel garantem crítico na cabeça → trocar para pistola ou revólver de perto (Quick Draw) → camuflagem para reposicionar.
**Ponto fraco:** Salas pequenas, inimigos que avançam e brigas apertadas.
**Variações:** Fuzil tech (Rasetsu, Breakthrough) com Bolt e Chain Lightning para atravessar paredes (Silent Deadeye); ciberdeque com Ping no lugar do Sandevistan.

### Run-and-gun (FPS clássico) — `run_and_gun`

Fuzis de assalto e SMGs em movimento constante, com Dash e Sandevistan. Sistema operacional: Militech "Apogeu" Sandevistan, Sandevistan Dynalar ou Compressor de cromo. Dificuldade: fácil.
Evidência: 6 fontes com build completa e 1 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: C (Assault Rifle); G2A: 10º de 10 (AR and SMG Run-and-Gun).
**Prioridade de atributos:** Reflexos > Habilidade Técnica > Corpo > Moral > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Fuzis de assalto e submetralhadoras (`ar_smg`), Escopetas e metralhadoras (`shotgun_lmg`), Pistolas e revólveres (`handguns`).
**Atributos no nível 60 com fuzis de assalto e submetralhadoras:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos do arquétipo, em ordem:** Reflexos 9 → Habilidade Técnica 9 → Reflexos 15 → Reflexos 20 → Habilidade Técnica 15 → Habilidade Técnica 20 → Corpo 15 → Corpo 20 → Moral 9 → Moral 18.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Sal na ferida (Salt in the Wound) 100%; Kerenzikov aéreo (Air Kerenzikov) 100%; Avanço (Dash) 100%; A prática leva à perfeição (Practice Makes Perfect) 100%; Pistoleiro (Gundancer) 100%; Gosto por variedade (Spice of Life) 100%; Atirador de elite (Sharpshooter) 100%; Analgésico (Painkiller) 100%; Visão concentrada (Tunnel Vision) 100%; Pronto, descansado, recarregado (Ready, Rested, Reloaded) 100%; Vento a favor (Tailwind) 100%; Pulso firme (Steady Grip) 100%; Tiro ao vento (Spray and Pray) 83%; Atirar para relaxar (Shoot to Chill) 83%; Acrobacia aérea (Aerial Acrobat) 100%; Avanço aéreo (Air Dash) 100%; Multitarefa (Multitasker) 100%; Edgerunner 100%.

**Ordem de referência com 80 pontos, com fuzis de assalto e submetralhadoras:** Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → A prática leva à perfeição 1/1 → Sal na ferida 1/1 → Visão concentrada 1/1 → Pistoleiro 1/1 → Atirar para relaxar 1/1 → Gosto por variedade 1/1 → Tiro ao vento 1/1 → Submetraca 1/1 → Mente sobre matéria 1/1 → Escorregadio 1/1 → Avanço 2/2 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Kerenzikov aéreo 1/1 → Analgésico 1/1 → Vento a favor 1/1 → Pulso firme 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Tudo cibernético 2/2 → Licença cromática 3/3 → Edgerunner 1/1 → Punk revitalizado 1/1 → Vício em endorfina 1/1 → Comigo ninguém pode 1/1 → Aerodinâmica 1/1 → Força irrefreável 1/1 → Piromania 3/3 → Duro na queda 1/1 → Mente calma 1/1 → Médico de campo 1/1 → Escudo de calor 1/1 → Garantia estendida 1/1 → Constituição do cromo 1/1 → Primeiros socorros 1/1 → Vício em velocidade 1/1 → Transfusão 1/1 → Exército de uma pessoa só 1/1 → Parkour! 1/1 → Ciborgue 1/1 → Ambidestria 1/1 → Atualização de driver 1/1 → Sequência bruta 1/1 → Super deslizada 1/1 → Tempo emprestado 1/1 → Deltajock 1/1 → Vai com tudo 1/1 → Cidade para queimar 1/1 → Sobras de demolição 1/1 → Bomba relógio 1/1 → Avanço doido 1/1 → Dia de sorte 1/1 → Eu sou diferente 1/1 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Instinto assassino 1/1 → Ordem de silêncio 1/1 → Sacrifício e ganho 1/1.

**Fontes divergem sobre:** Deltajock 50%; Avanço doido 50%; Sobras de demolição 50%; Vai com tudo 50%; Cidade para queimar 50%; Bomba relógio 50%; Sacrifício e ganho 33%; Dia de sorte 33%; Fogo ainda mais amigo 33%; Lança-morte 33%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Falcon" Sandevistan (Militech Falcon)* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 69 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 81 | tempo lento ao mirar no avanço |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 84 | melhora o Kerenzikov por custo mínimo |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 96 | reduz recuo |
| Coprocessador balístico (Ballistic Coprocessor) | Mãos | 2 | 98 | melhora ricochete de armas Power |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 106 | pulo duplo |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 121 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 135 | cura automática com vida baixa |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 139 | armadura barata |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 147 | armadura e bônus tecnológico; exige Eu sou diferente |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 179 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 193 | chance e força de mitigação |
| Microgerador (Microgenerator) | Mãos | 9 | 202 | — |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 207 | tempo lento com vida baixa |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 220 | força de mitigação |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 230 | cura por abate |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 238 | — |
| Defenzikov | Pele | 16 | 254 | defesa após Kerenzikov |
| Contracouraça (Countershell)† | Pele | 10 | 264 | +50% chance de mitigação após golpe forte |
| Moldura cinética (Kinetic Frame) | Esqueleto | 13 | 277 | — |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 325 | abates reduzem recargas |
| Estimulante universal (Universal Booster) | Esqueleto | 20 | 345 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 380 | — |
| Tornozelos fortificados (Fortified Ankles) | Pernas | 6 | 386 | melhor armadura por ponto de capacidade |

**Armas:** Psalm 11:6: fuzil de assalto de potência; Carmen: fuzil de assalto de potência; Fenrir: submetralhadora de potência incendiária; Resolvedora de Problemas (Problem Solver): submetralhadora de potência; Serra Circular (Buzzsaw): submetralhadora de potência; Prejudice: fuzil de assalto de potência.

**Ciclo de combate:** Dash e Air Dash para trocar de posição sem parar → fogo automático contínuo (Sharpshooter, Practice Makes Perfect) → Shoot to Chill para furar armadura → trocar de arma em vez de recarregar (Submachine Fun) → Sandevistan para invadir.
**Ponto fraco:** Menos dano de pico que builds especializados; fuzis de assalto causam menos dano que outras armas e cibernéticas.
**Variações:** SMG no lugar do fuzil; Chrome Compressor no lugar do Sandevistan para mais capacidade de cibernética.

### David Martinez — `david`

Edgerunner cheio de cromo: Sandevistan, Braços de gorila e escopetas. Sistema operacional: Militech "Apogeu" Sandevistan. Dificuldade: média.
Evidência: 0 fontes com build completa e 1 parciais. Confiança baixa. Mistura: 50% de `smart_netrunner`; 50% de `tank`.

**Ranking nas fontes:** Gamestegy: B; NorZZa: um dos 5 builds "mais quebrados".
**Prioridade de atributos:** Habilidade Técnica > Corpo > Reflexos > Moral > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Armas inteligentes (`smart`), Contundentes e Braços de gorila (`blunt`), Escopetas e metralhadoras (`shotgun_lmg`), Pistolas e revólveres (`handguns`), Armas tecnológicas (`tech`).
**Atributos no nível 60 com armas inteligentes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos do arquétipo, em ordem:** Habilidade Técnica 9 → Corpo 9 → Reflexos 9 → Habilidade Técnica 15 → Habilidade Técnica 20 → Corpo 15 → Corpo 20 → Reflexos 15 → Reflexos 20 → Moral 9 → Moral 18.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Avanço (Dash) 0%; Tudo cibernético (All Things Cyber) 0%; Avanço aéreo (Air Dash) 0%; Licença cromática (License to Chrome) 0%; Punk revitalizado (Renaissance Punk) 0%; Analgésico (Painkiller) 0%; Aberração da vida (Health Freak) 0%; Sede de guerra (Glutton for War) 0%; Piromania (Pyromania) 0%; Ciborgue (Cyborg) 0%; Edgerunner 0%; Garantia estendida (Extended Warranty) 0%; Jamanta (Juggernaut) 0%; Escudo de calor (Heat Shield) 0%; Descarga de adrenalina (Adrenaline Rush) 0%; Acrobacia aérea (Aerial Acrobat) 0%; Atualização de driver (Driver Update) 0%; Transfusão (Transfusion) 0%.

**Ordem de referência com 80 pontos, com armas inteligentes:** Tudo cibernético 2/2 → Escorregadio 1/1 → Avanço 2/2 → Avanço aéreo 3/3 → Licença cromática 3/3 → Punk revitalizado 1/1 → Analgésico 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Ciborgue 1/1 → Edgerunner 1/1 → Garantia estendida 1/1 → Escudo de calor 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Acrobacia aérea 1/1 → Atualização de driver 1/1 → Transfusão 1/1 → Vício em endorfina 1/1 → Bomba relógio 1/1 → Sacrifício e ganho 1/1 → Mente calma 1/1 → Aerodinâmica 1/1 → Primeiros socorros 1/1 → Constituição do cromo 1/1 → Duro na queda 1/1 → Comigo ninguém pode 1/1 → Exército de uma pessoa só 1/1 → Vício em velocidade 1/1 → Tempo emprestado 1/1 → Avanço doido 1/1 → Perícia em chips 1/1 → Fogo ainda mais amigo 1/1 → Ambidestria 1/1 → Lança-morte 1/1 → Força irrefreável 1/1 → Vento a favor 1/1 → Parkour! 1/1 → Memória muscular 1/1 → Pulso firme 1/1 → Multitarefa 1/1 → Morre! Morre! Morre! 2/2 → Sequência bruta 1/1 → Demolição 2/2 → Tremor 3/3 → Finalizador: arremesso brutal 1/1 → Como uma pena 1/1 → Obliteração espontânea 3/3 → Carnificina cara a cara 1/1 → Lacerar e rasgar 1/1 → Super deslizada 1/1 → Médico de campo 1/1 → Raio 3/3 → Reação em cadeia 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Apogeu" Sandevistan (Militech Apogee)* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Braços de gorila (Gorilla Arms) | Braços | 8 | 52 | — |
| SmartLink (Smart Link) | Mãos | 4 | 56 | obrigatório para armas inteligentes |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 86 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 98 | tempo lento ao mirar no avanço |
| Medula densa (Dense Marrow) | Esqueleto | 13 | 111 | +dano corpo a corpo, +custo de vigor |
| Microrrotores (Microrotors)† | Circulatório | 12 | 123 | velocidade de ataque corpo a corpo |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 138 | cura instantânea; ativa Descarga de adrenalina |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 146 | pulo duplo |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 150 | armadura barata |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 158 | armadura e bônus tecnológico; exige Eu sou diferente |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 190 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 204 | chance e força de mitigação |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 217 | força de mitigação |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 222 | tempo lento com vida baixa |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 227 | dano contra máquinas |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 237 | cura por abate |
| Segundo Fôlego (Second Heart) | Circulatório | 30 | 267 | revive uma vez por recarga |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 315 | abates reduzem recargas |
| Revulsor* | Sistema nervoso | 35 | 350 | — |
| Contracouraça (Countershell)† | Pele | 10 | 360 | +50% chance de mitigação após golpe forte |
| Shock-n-Awe | Pele | 20 | 380 | — |
| Converte-dor (Painducer) | Pele | 24 | 404 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 439 | — |
| Biomonitor | Circulatório | 14 | 453 | cura automática com vida baixa |
| Estabilizador isométrico (Isometric Stabilizer)* | Circulatório | 40 | 493 | — |
| Tornozelos fortificados (Fortified Ankles) | Pernas | 6 | 499 | melhor armadura por ponto de capacidade |

**Armas:** Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Yinglong: submetralhadora inteligente com PEM; Pizdets: submetralhadora inteligente; Hércules 3AX (Hercules 3AX): fuzil de assalto inteligente; Taco de baseball banhado a ouro (Gold-Plated Baseball Bat): taco; Martelo da Sasquatch (Sasquatch's Hammer): martelo; Ordem (Order): escopeta tecnológica de cano duplo; Tripa (Guts): escopeta de potência; Ba Xing Chong: escopeta inteligente; Noite Macabra (Dying Night): pistola de potência.

**Ciclo de combate:** Sandevistan para ir de inimigo em inimigo antes que reajam → escopeta ou Braços de gorila de perto → Edgerunner e Ticking Time Bomb no limite do cromo.
**Ponto fraco:** A Gamestegy não aponta fraqueza própria; como build de escopeta, perde força a distância.
**Variações:** Escopeta tech (Order) ou de potência (Guts); lança-projéteis com Jailbreak no lugar dos Braços de gorila.

### Lucy — `lucy`

Trilha-rede furtiva com Monofio, inspirada em Edgerunners. Sistema operacional: Tetratronic Rippler. Dificuldade: difícil.
Evidência: 6 fontes com build completa e 1 parciais. Confiança alta.

**Ranking nas fontes:** Gamestegy: B; Big Dan Gaming: abre a lista de 10 como "God-Tier Netrunner".
**Prioridade de atributos:** Inteligência > Corpo > Reflexos > Habilidade Técnica > Moral.
**Classes de arma sugeridas, da melhor para a pior:** Armas inteligentes (`smart`), Pistolas e revólveres (`handguns`).
**Atributos no nível 60 com armas inteligentes:** Corpo 16, Reflexos 15, Inteligência 20, Habilidade Técnica 15, Moral 15.
**Mediana das fontes:** Corpo 15.5, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 15.
**Marcos do arquétipo, em ordem:** Inteligência 9 → Inteligência 15 → Inteligência 20 → Habilidade Técnica 9 → Corpo 9 → Reflexos 9 → Moral 9 → Corpo 15 → Habilidade Técnica 15 → Reflexos 15 → Moral 15 → Corpo 16.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Otimização (Optimization) 100%; Turbinagem (Overclock) 100%; Exploração integrada (Embedded Exploit) 100%; Finalizador: eletrizante (Finisher: Live Wire) 83%; Transbordamento (Spillover) 83%; Hack sequencial (Hack Queue) 83%; Pico de energia (Power Surge) 83%; Sublimação (Sublimation) 83%; anti-CAI (ICEpick) 83%; Corrida contra a mente (Race Against Mind) 83%; Propagação de proximidade (Proximate Propagation) 83%; Aceleração sequencial (Queue Acceleration) 83%; Sifão (Siphon) 67%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Ciclo de resposta (Feedback Loop) 67%.

**Ordem de referência com 80 pontos, com armas inteligentes:** Especialista em aquisição 2/2 → Sub-rotinas de precisão 1/1 → Transferência de mira 3/3 → Velocidade terminal 1/1 → Otimização 1/1 → Exploração integrada 2/2 → Turbinagem 3/3 → Sinergia inteligente 1/1 → Especulação 1/1 → Recirculação 1/1 → Transbordamento 1/1 → Pico de energia 1/1 → Sublimação 1/1 → anti-CAI 1/1 → Corrida contra a mente 1/1 → Propagação de proximidade 1/1 → De olho em tudo 1/1 → Hack sequencial 2/2 → Aceleração sequencial 3/3 → Finalizador: eletrizante 1/1 → Sifão 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Ciclo de resposta 1/1 → Hack_raiz sequencial 1/1 → Domínio sequencial 1/1 → Prioridade sequencial 1/1 → Prisma de alvos 1/1 → Escorregadio 1/1 → Avanço 2/2 → Licença cromática 3/3 → Garantia estendida 1/1 → Sem escapatória 1/1 → Atualização de driver 1/1 → Descarga de adrenalina 3/3 → Reciclagem de dados 1/1 → Jamanta 1/1 → Perícia em chips 1/1 → Ninjutsu 3/3 → Perícia felina 1/1 → Ponto cego 1/1 → Sobrecarga de sistema 1/1 → Subordinação 1/1 → Duro na queda 1/1 → Ciborgue 1/1 → Constituição do cromo 1/1 → Vício em velocidade 1/1 → Trilha-oculto 1/1 → Exército de uma pessoa só 1/1 → Hack automobilístico 1/1 → Contra-hack 1/1 → Vício em endorfina 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Instinto assassino 1/1 → Cypher_AbateForçado 1/1 → Sede de guerra 1/1 → Mente calma 1/1 → Copiar e colar 1/1 → Aviso: perigo de explosão 1/1.

**Fontes divergem sobre:** Mente calma 50%; Sede de guerra 50%; Hack automobilístico 50%; Contra-hack 50%; Trilha-oculto 50%; Perícia felina 50%; Ponto cego 50%; Ninjutsu 50%; Memória muscular 33%; Parkour! 33%.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Tetratronic Rippler | Sistema operacional | 16 | 16 | mais RAM; +15% dano de arma em alvo sob hack que não seja de Combate |
| Monofio elétrico (Electrifying Monowire)† | Braços | 8 | 24 | — |
| Óptica Kiroshi "Sentinela" (Kiroshi Sentry Optics) | Rosto | 2 | 26 | opção barata |
| Ex-disco (Ex-Disk) | Córtex frontal | 10 | 36 | +6 RAM e carregamento mais rápido |
| SmartLink (Smart Link) | Mãos | 4 | 40 | obrigatório para armas inteligentes |
| Medula densa (Dense Marrow) | Esqueleto | 13 | 53 | +dano corpo a corpo, +custo de vigor |
| F-nix (Feen-X) | Esqueleto | 13 | 66 | recuperação de RAM de emergência |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 81 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 95 | cura automática com vida baixa |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 103 | pulo duplo |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 117 | chance e força de mitigação |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 121 | armadura barata |
| Contracouraça (Countershell)† | Pele | 10 | 131 | +50% chance de mitigação após golpe forte |
| Ossos de titânio (Titanium Bones)† | Esqueleto | 5 | 136 | carga; preenche espaço barato |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 141 | tempo lento com vida baixa |
| Acelerador sináptico (Synaptic Accelerator)† | Sistema nervoso | 5 | 146 | tempo lento ao ser detectado |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 156 | cura por abate |
| Gerenciamento de RAM Camillo (Camillo RAM Manager) | Córtex frontal | 8 | 164 | recupera RAM quando fica baixa |
| Shock-n-Awe | Pele | 20 | 184 | — |
| Monofio (Monowire) | Braços | 8 | 192 | — |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 224 | vida percentual |
| Recuperação de RAM (RAM Recoup) | Esqueleto | 11 | 235 | — |
| Sensores atômicos (Atomic Sensors) | Sistema nervoso | 5 | 240 | — |
| Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics) | Rosto | 10 | 250 | mostra inimigos atrás de cobertura |
| Realocador de RAM (RAM Reallocator)* | Córtex frontal | 40 | 290 | — |
| Otimizador cibersomático COX-2 (COX-2 Cybersomatic Optimizer)* | Córtex frontal | 50 | 340 | hacks sempre críticos; -4 RAM |

**Armas:** Monofio (cibernética de braços); Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Fenrir: submetralhadora de potência incendiária; Sua Majestade (Her Majesty): pistola de potência silenciada.
**Hacks:** No Monofio: Erro de cibernética (carregar o golpe envia de graça com Liberação). Fila: Erro de cibernética → Esgotamento de sinapse (finaliza elites). Dano corpo a corpo: Prejudicar movimento → Erro de cibernética → Superaquecer → Choque sônico (depois golpear com o Monofio). Overclock infinito: Erro de cibernética → Erro de cibernética → Esgotamento de sinapse → Choque sônico (grupos em combate aberto).

**Ciclo de combate:** Fila de hacks para travar o alvo → Monofio com Data Tunneling espalha o hack → Siphon e Finisher: Live Wire recuperam RAM → pistola silenciada para abates furtivos.
**Ponto fraco:** As do trilha-rede (RAM e vida) e mais o risco de lutar perto com o Monofio sob fogo.
**Variações:** Sem Monofio vira o trilha-rede padrão; COX-2 no lugar do Ex-Disk para críticos garantidos nos hacks.

### Rebecca — `rebecca`

Corre e atira com escopeta e armas automáticas, inspirada em Edgerunners. Sistema operacional: Compressor de cromo. Dificuldade: fácil.
Evidência: 1 fontes com build completa e 0 parciais. Confiança baixa. Mistura: 70% de `tank`; 30% de `gunslinger`.

**Ranking nas fontes:** Gamestegy: B.
**Prioridade de atributos:** Corpo > Reflexos > Moral > Habilidade Técnica > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Escopetas e metralhadoras (`shotgun_lmg`), Pistolas e revólveres (`handguns`), Fuzis de assalto e submetralhadoras (`ar_smg`).
**Atributos no nível 60 com escopetas e metralhadoras:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 15, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 15, Moral 20.
**Marcos do arquétipo, em ordem:** Corpo 9 → Reflexos 9 → Moral 9 → Corpo 15 → Reflexos 15 → Corpo 20 → Reflexos 20 → Moral 15 → Moral 20 → Habilidade Técnica 9 → Habilidade Técnica 15.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Massacre (Onslaught) 100%; Como uma pena (Like a Feather) 100%; Obliteração espontânea (Spontaneous Obliteration) 100%; Descarga de sangue (Rush of Blood) 100%; Sinistro (Dread) 100%; Carnificina cara a cara (Close-quarters Carnage) 100%; Balé de balas (Bullet Ballet) 100%; Submetraca (Submachine Fun) 100%; Correr e atirar (Run 'N' Gun) 100%; Morre! Morre! Morre! (Die! Die! Die!) 100%; Avanço (Dash) 100%; Atirar para relaxar (Shoot to Chill) 100%; A prática leva à perfeição (Practice Makes Perfect) 100%; Sacrifício e ganho (Pain to Gain) 100%; Atirador de elite (Sharpshooter) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%; Ambidestria (Ambidextrous) 100%.

**Ordem de referência com 80 pontos, com escopetas e metralhadoras:** Morre! Morre! Morre! 2/2 → Obliteração espontânea 3/3 → Descarga de sangue 1/1 → Carnificina cara a cara 1/1 → Sinistro 1/1 → Como uma pena 1/1 → Balé de balas 1/1 → Não para, não para, não 1/1 → Massacre 1/1 → Lacerar e rasgar 1/1 → Rompe-crânio 1/1 → Analgésico 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Sede de sangue 1/1 → Sacrifício e ganho 1/1 → Escorregadio 1/1 → Avanço 2/2 → Comigo ninguém pode 1/1 → Tudo cibernético 2/2 → Licença cromática 3/3 → Ambidestria 1/1 → Punk revitalizado 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Atualização de driver 1/1 → Mente calma 1/1 → Força irrefreável 1/1 → Parkour! 1/1 → Vício em velocidade 1/1 → Garantia estendida 1/1 → Ciborgue 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Tempo emprestado 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Aerodinâmica 1/1 → Vício em endorfina 1/1 → Constituição do cromo 1/1 → Duro na queda 1/1 → Transfusão 1/1 → Exército de uma pessoa só 1/1 → Perícia em chips 1/1 → Piromania 3/3 → Escudo de calor 1/1 → Fogo ainda mais amigo 1/1 → Primeiros socorros 1/1 → Foco 2/2 → Mira certeira 3/3 → Correr e atirar 1/1 → Sequência bruta 1/1 → Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → Submetraca 1/1 → Atirar para relaxar 1/1 → A prática leva à perfeição 1/1 → Gosto por variedade 1/1 → Avanço doido 1/1 → Sal na ferida 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Frenesi BioDyne (BioDyne Berserk) | Sistema operacional | 20 | 20 | Frenesi para corpo a corpo |
| Óptica Kiroshi "Sentinela" (Kiroshi Sentry Optics) | Rosto | 2 | 22 | opção barata |
| Coprocessador balístico (Ballistic Coprocessor) | Mãos | 2 | 24 | melhora ricochete de armas Power |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 39 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 53 | cura automática com vida baixa |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 57 | armadura barata |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 65 | armadura e bônus tecnológico; exige Eu sou diferente |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 97 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 111 | chance e força de mitigação |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 119 | pulo duplo |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 132 | força de mitigação |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 144 | reduz recuo |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 154 | cura por abate |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 159 | tempo lento com vida baixa |
| Braços de gorila (Gorilla Arms) | Braços | 8 | 167 | — |
| Parabelo (Para Bellum) | Esqueleto | 20 | 187 | — |
| Segundo Fôlego (Second Heart) | Circulatório | 30 | 217 | revive uma vez por recarga |
| Contracouraça (Countershell)† | Pele | 10 | 227 | +50% chance de mitigação após golpe forte |
| Shock-n-Awe | Pele | 20 | 247 | — |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 277 | chance crítica alta |
| Microgerador (Microgenerator) | Mãos | 9 | 286 | — |
| Kerenzikov | Sistema nervoso | 12 | 298 | tempo lento ao mirar no avanço |

**Armas:** Tripa (Guts): escopeta de potência; Soberania (Sovereign): escopeta de potência de cano duplo; Bloody Maria: escopeta de potência; Dezertora (Dezerter): escopeta de potência de cano duplo; La Chingona Dorada: par de pistolas de potência; Orgulho (Pride): pistola de potência; Ordem (Order): escopeta tecnológica de cano duplo; Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Prejudice: fuzil de assalto de potência; Psalm 11:6: fuzil de assalto de potência.

**Ciclo de combate:** Avançar atirando de escopeta (Guts) → trocar para arma automática conforme a distância → abates mantêm a adrenalina e a cura (Pain to Gain).
**Ponto fraco:** A escopeta perde força a distância.
**Variações:** Fuzil de assalto ou SMG como arma principal no lugar da escopeta.

### Johnny Silverhand — `johnny`

Malorian Arms 3516 e armas de potência, com um lado militar. Sistema operacional: Militech "Falcon" Sandevistan, Sandevistan Dynalar ou Compressor de cromo. Dificuldade: média.
Evidência: 1 fontes com build completa e 0 parciais. Confiança baixa. Mistura: 100% de `gunslinger`.

**Ranking nas fontes:** Gamestegy: B.
**Prioridade de atributos:** Corpo > Moral > Reflexos > Habilidade Técnica > Inteligência.
**Classes de arma sugeridas, da melhor para a pior:** Pistolas e revólveres (`handguns`), Escopetas e metralhadoras (`shotgun_lmg`), Fuzis de assalto e submetralhadoras (`ar_smg`).
**Atributos no nível 60 com pistolas e revólveres:** Corpo 20, Reflexos 15, Inteligência 3, Habilidade Técnica 15, Moral 20; 8 pontos livres.
**Mediana das fontes:** Corpo 20, Reflexos 15, Inteligência 3, Habilidade Técnica 15, Moral 20.
**Marcos do arquétipo, em ordem:** Moral 9 → Corpo 9 → Moral 15 → Moral 20 → Corpo 15 → Corpo 20 → Reflexos 9 → Habilidade Técnica 9 → Reflexos 15 → Habilidade Técnica 15.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Balé de balas (Bullet Ballet) 100%; Correr e atirar (Run 'N' Gun) 100%; Morre! Morre! Morre! (Die! Die! Die!) 100%; Avanço (Dash) 100%; Atirar para relaxar (Shoot to Chill) 100%; Analgésico (Painkiller) 100%; A prática leva à perfeição (Practice Makes Perfect) 100%; Nervos de tungstênio (Nerves of Tungsten-Steel) 100%; Molezinha (No Sweat) 100%; Atirador de elite (Sharpshooter) 100%; Recarregue e repita (Rinse and Reload) 100%; Respiração profunda (Deep Breath) 100%; Morte à distância (California Reaper) 100%; Disparo longo (Long Shot) 100%; Matar ou morrer (High Noon) 100%; Mano a mano (Head to Head) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%.

**Ordem de referência com 80 pontos, com pistolas e revólveres:** Foco 2/2 → Mira certeira 3/3 → Matar ou morrer 1/1 → Mano a mano 1/1 → Respiração profunda 1/1 → Morte à distância 1/1 → Disparo longo 1/1 → Molezinha 1/1 → Recarregue e repita 1/1 → Correr e atirar 1/1 → Nervos de tungstênio 1/1 → Saque rápido 1/1 → Analgésico 1/1 → Treta em dobro 2/2 → Duas mãos direitas 1/1 → Tequila tripla 1/1 → Pitada de amor 1/1 → Desce dois, desce mais 1/1 → Escorregadio 1/1 → Avanço 2/2 → Rojão! 1/1 → Descarga de adrenalina 3/3 → Força irrefreável 1/1 → Comigo ninguém pode 1/1 → Jamanta 1/1 → Tudo cibernético 2/2 → Licença cromática 3/3 → Garantia estendida 1/1 → Punk revitalizado 1/1 → Pulso firme 1/1 → Parkour! 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Ciborgue 1/1 → Sequência bruta 1/1 → Multitarefa 1/1 → Ambidestria 1/1 → Super deslizada 1/1 → Memória muscular 1/1 → Mente calma 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Tempo emprestado 1/1 → Avanço aéreo 3/3 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Dia de sorte 1/1 → Vício em endorfina 1/1 → Constituição do cromo 1/1 → Aerodinâmica 1/1 → Duro na queda 1/1 → Acrobacia aérea 1/1 → Morre! Morre! Morre! 2/2 → Balé de balas 1/1 → Avanço doido 1/1 → Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → Atirar para relaxar 1/1 → A prática leva à perfeição 1/1 → Eu sou diferente 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Mapeamento espacial (Spatial Mapping) [1] → Remoção de limitador (Limiter Removal) [1] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Falcon" Sandevistan (Militech Falcon)* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 69 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 81 | tempo lento ao mirar no avanço |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 84 | melhora o Kerenzikov por custo mínimo |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 96 | reduz recuo |
| Coprocessador balístico (Ballistic Coprocessor) | Mãos | 2 | 98 | melhora ricochete de armas Power |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 106 | pulo duplo |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 121 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 135 | cura automática com vida baixa |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 139 | armadura barata |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 171 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 185 | chance e força de mitigação |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 193 | — |
| AutoCAI (Self-ICE) | Córtex frontal | 5 | 198 | bloqueia hack inimigo |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 203 | dano contra máquinas |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 216 | força de mitigação |
| Contracouraça (Countershell)† | Pele | 10 | 226 | +50% chance de mitigação após golpe forte |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 236 | cura por abate |
| Defenzikov | Pele | 16 | 252 | defesa após Kerenzikov |
| Microgerador (Microgenerator) | Mãos | 9 | 261 | — |

**Armas:** Malorian Arms 3516: pistola de potência; La Chingona Dorada: par de pistolas de potência; Orgulho (Pride): pistola de potência; Anistia (Amnesty): revólver de potência; Fiel (Ol' Reliable): revólver de potência com mira; Arcanjo (Archangel): revólver de potência; Mancenilha (Mancinella): revólver de potência; Noite Macabra (Dying Night): pistola de potência; O Carrasco (The Headsman): escopeta de potência; Soberania (Sovereign): escopeta de potência de cano duplo; Dezertora (Dezerter): escopeta de potência de cano duplo; Resolvedora de Problemas (Problem Solver): submetralhadora de potência; Serra Circular (Buzzsaw): submetralhadora de potência.

**Ciclo de combate:** Malorian Arms 3516 como arma principal (tem um ataque corpo a corpo especial) → Focus e Deadeye para tiros na cabeça → escopeta ou SMG de apoio.
**Ponto fraco:** As do pistoleiro: munição limitada e inimigos com muita vida quando se erra a cabeça.
**Variações:** Revólver Archangel no lugar da Malorian; escopeta ou SMG para o lado militar.

### Adam Smasher — `adam_smasher`

Metralhadoras leves, escopetas e lança-projéteis no braço, no estilo do borg da Arasaka. Sistema operacional: Sandevistan. Dificuldade: baixa.
Evidência: 0 fontes com build completa e 0 parciais. Confiança baixa. Mistura: 70% de `tank`; 30% de `run_and_gun`.

**Classes de arma sugeridas, da melhor para a pior:** Escopetas e metralhadoras (`shotgun_lmg`).
**Atributos no nível 60 com escopetas e metralhadoras:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 15; 3 pontos livres.
**Mediana das fontes:** sem fonte com atributos.
**Marcos do arquétipo, em ordem:** Corpo 9 → Habilidade Técnica 9 → Reflexos 9 → Corpo 15 → Habilidade Técnica 15 → Corpo 20 → Reflexos 15 → Habilidade Técnica 20 → Reflexos 20 → Moral 15.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Avanço (Dash) 0%; Punk revitalizado (Renaissance Punk) 0%; Analgésico (Painkiller) 0%; Tudo cibernético (All Things Cyber) 0%; Força irrefreável (Unstoppable Force) 0%; Acrobacia aérea (Aerial Acrobat) 0%; Mente calma (Calm Mind) 0%; Escudo de calor (Heat Shield) 0%; Aerodinâmica (Aerodynamic) 0%.

**Ordem de referência com 80 pontos, com escopetas e metralhadoras:** Morre! Morre! Morre! 2/2 → Obliteração espontânea 3/3 → Descarga de sangue 1/1 → Carnificina cara a cara 1/1 → Sinistro 1/1 → Como uma pena 1/1 → Balé de balas 1/1 → Não para, não para, não 1/1 → Lacerar e rasgar 1/1 → Rompe-crânio 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Escorregadio 1/1 → Avanço 2/2 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Sede de sangue 1/1 → Força irrefreável 1/1 → Mente calma 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Aerodinâmica 1/1 → Duro na queda 1/1 → Vício em velocidade 1/1 → Atualização de driver 1/1 → Parkour! 1/1 → Sacrifício e ganho 1/1 → Constituição do cromo 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Escudo de calor 1/1 → Primeiros socorros 1/1 → Transfusão 1/1 → Licença cromática 3/3 → Garantia estendida 1/1 → Edgerunner 1/1 → Massacre 1/1 → Ciborgue 1/1 → Vício em endorfina 1/1 → Exército de uma pessoa só 1/1 → Tempo emprestado 1/1 → Bomba relógio 1/1 → Comigo ninguém pode 1/1 → Fogo ainda mais amigo 1/1 → Sequência bruta 1/1 → Vento a favor 1/1 → Ambidestria 1/1 → Médico de campo 1/1 → Pulso firme 1/1 → Avanço doido 1/1 → Super deslizada 1/1 → Cidade para queimar 1/1 → Sobras de demolição 1/1 → Memória muscular 1/1 → Multitarefa 1/1 → Perícia em chips 1/1 → Deltajock 1/1 → Vai com tudo 1/1 → Eu sou diferente 1/1 → Dia de sorte 1/1 → Lança-morte 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Falcon" Sandevistan (Militech Falcon)* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 47 | — |
| Kerenzikov | Sistema nervoso | 12 | 59 | tempo lento ao mirar no avanço |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 62 | melhora o Kerenzikov por custo mínimo |
| Defenzikov | Pele | 16 | 78 | defesa após Kerenzikov |
| Shock-n-Awe | Pele | 20 | 98 | — |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 111 | força de mitigação |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 143 | vida percentual |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 157 | chance e força de mitigação |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 169 | reduz recuo |
| Força imutável (Immovable Force)* | Mãos | 35 | 204 | — |
| Biomonitor | Circulatório | 14 | 218 | cura automática com vida baixa |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 233 | cura instantânea; ativa Descarga de adrenalina |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 281 | abates reduzem recargas |
| Converte-dor (Painducer) | Pele | 24 | 305 | — |
| Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* | Rosto | 30 | 335 | chance crítica alta |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 343 | pulo duplo |
| Quitina (Chitin)* | Pele | 40 | 383 | — |
| Mamba-negra (Black Mamba)† | Circulatório | 16 | 399 | — |
| Revulsor* | Sistema nervoso | 35 | 434 | — |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 444 | cura por abate |

**Armas:** Ba Xing Chong: escopeta inteligente; Tripa (Guts): escopeta de potência.

**Ciclo de combate:** Mirar e avançar ativa o Kerenzikov (Defenzikov protege) → fogo contínuo nos pontos fracos com a metralhadora leve → lança-projéteis e granadas acumulam Piromania → Sandevistan quando o grupo aperta → Obliterar e curar com Biomonitor e Bomba de sangue.
**Ponto fraco:** Gasta muita munição pesada, não tem furtividade e o lança-projéteis rende pouco sem as vantagens Relic (precisa de Phantom Liberty).
**Variações:** As metralhadoras leves que as fontes indicam (MA70 HB, Defender, Wild Dog) e o mod Firecracker ainda não estão no catálogo. A Gamestegy usa Militech "Falcon" Sandevistan com Kerenzikov; a AlcastHQ troca pela Militech "Apogeu" Sandevistan, lança-projéteis tóxico e Mamba-negra. A Ba Xing Chong só sai do esconderijo de Adam Smasher no pós-jogo.

### Weak Kingsley (King) — `weak_kingsley`

Revólver tecnológico, tiros carregados e Braços de gorila, no estilo de Edgerunners 2. Sistema operacional: Compressor de cromo ou Frenesi. Dificuldade: média.
Evidência: 0 fontes com build completa e 0 parciais. Confiança baixa. Mistura: 50% de `gunslinger`; 30% de `tech`; 20% de `tank`.

**Classes de arma sugeridas, da melhor para a pior:** Pistolas e revólveres (`handguns`), Armas tecnológicas (`tech`), Contundentes e Braços de gorila (`blunt`).
**Atributos no nível 60 com pistolas e revólveres:** Corpo 20, Reflexos 15, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** sem fonte com atributos.
**Marcos do arquétipo, em ordem:** Moral 9 → Habilidade Técnica 9 → Corpo 9 → Moral 15 → Habilidade Técnica 15 → Corpo 15 → Reflexos 9 → Moral 20 → Habilidade Técnica 20 → Reflexos 15 → Corpo 20.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Avanço (Dash) 0%; Punk revitalizado (Renaissance Punk) 0%; Analgésico (Painkiller) 0%; Tudo cibernético (All Things Cyber) 0%; Ciborgue (Cyborg) 0%; Edgerunner 0%.

**Ordem de referência com 80 pontos, com pistolas e revólveres:** Foco 2/2 → Mira certeira 3/3 → Matar ou morrer 1/1 → Mano a mano 1/1 → Morte à distância 1/1 → Disparo longo 1/1 → Respiração profunda 1/1 → Recarregue e repita 1/1 → Molezinha 1/1 → Saque rápido 1/1 → Nervos de tungstênio 1/1 → Correr e atirar 1/1 → Treta em dobro 2/2 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Duas mãos direitas 1/1 → Tequila tripla 1/1 → Pitada de amor 1/1 → Desce dois, desce mais 1/1 → Escorregadio 1/1 → Avanço 2/2 → Rojão! 1/1 → Licença cromática 3/3 → Ciborgue 1/1 → Edgerunner 1/1 → Garantia estendida 1/1 → Comigo ninguém pode 1/1 → Vício em endorfina 1/1 → Constituição do cromo 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Memória muscular 1/1 → Avanço aéreo 3/3 → Multitarefa 1/1 → Ambidestria 1/1 → Descarga de adrenalina 3/3 → Mente calma 1/1 → Eu sou diferente 1/1 → Aerodinâmica 1/1 → Jamanta 1/1 → Duro na queda 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Parkour! 1/1 → Tempo emprestado 1/1 → Vício em velocidade 1/1 → Força irrefreável 1/1 → Exército de uma pessoa só 1/1 → Acrobacia aérea 1/1 → Piromania 3/3 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Sequência bruta 1/1 → Pulso firme 1/1 → Bomba relógio 1/1 → Primeiros socorros 1/1 → Super deslizada 1/1 → Transfusão 1/1 → Dia de sorte 1/1 → Escudo de calor 1/1 → Médico de campo 1/1 → Cidade para queimar 1/1 → Avanço doido 1/1 → Sacrifício e ganho 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Compressor de cromo (Chrome Compressor)* | Sistema operacional | 0 | 0 | +40 a +70 de capacidade; ocupa o sistema operacional |
| Frenesi Zetatech (Zetatech Berserk) | Sistema operacional | 16 | 16 | — |
| Braços de gorila (Gorilla Arms) | Braços | 8 | 24 | — |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 72 | abates reduzem recargas |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 75 | melhora o Kerenzikov por custo mínimo |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 107 | vida percentual |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 120 | força de mitigação |
| Avis rara (Rara Avis)* | Esqueleto | 36 | 156 | — |
| Interface visual de profundidade de campo (Deep-field Visual Interface)* | Sistema nervoso | 40 | 196 | — |
| Kerenzikov | Sistema nervoso | 12 | 208 | tempo lento ao mirar no avanço |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 222 | chance e força de mitigação |
| Defenzikov | Pele | 16 | 238 | defesa após Kerenzikov |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 246 | armadura e bônus tecnológico; exige Eu sou diferente |
| Editor de dor (Pain Editor)† | Pele | 28 | 274 | — |
| Óptica Kiroshi "Espreitador" (Kiroshi Stalker Optics) | Rosto | 2 | 276 | — |
| Força imutável (Immovable Force)* | Mãos | 35 | 311 | — |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 323 | reduz recuo |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 333 | cura por abate |
| Reciclador eletromagnético (Electromag Recycler)* | Circulatório | 40 | 373 | — |
| Biomonitor | Circulatório | 14 | 387 | cura automática com vida baixa |
| Tendões de Jenkins (Jenkins' Tendons) | Pernas | 6 | 393 | — |

**Armas:** Martelo de Camarada (Comrade's Hammer): revólver tecnológico; Noite Macabra (Dying Night): pistola de potência.

**Ciclo de combate:** Mirar e avançar ativa o Kerenzikov → carregar o revólver e soltar o Raio pela cobertura → Foco e Mira certeira garantem crítico na cabeça → de perto, Braços de gorila e Tremor caindo sobre o grupo → curar com Biomonitor.
**Ponto fraco:** O tempo do Raio exige prática, não tem hacks nem furtividade e o corpo a corpo fica preso ao Frenesi na versão da AlcastHQ.
**Variações:** A Coronation, revólver do King na missão Clampdown, e os revólveres DR-12 Quasar e RT-46 Burya ainda não estão no catálogo. A Gamestegy usa Compressor de cromo; a AlcastHQ usa Frenesi Zetatech com Braços de gorila elétricos e Óptica Kiroshi "Espreitador". No começo, a Noite Macabra segura até a Coronation.

### D — `d`

Militech Canto, Portal da barreira negra e Turbinagem, no estilo do netrunner de Edgerunners 2. Sistema operacional: Ciberdeque. Dificuldade: alta.
Evidência: 0 fontes com build completa e 0 parciais. Confiança baixa. Mistura: 70% de `netrunner`; 30% de `smart_netrunner`.

**Classes de arma sugeridas, da melhor para a pior:** Armas inteligentes (`smart`), Pistolas e revólveres (`handguns`).
**Atributos no nível 60 com armas inteligentes:** Corpo 15, Reflexos 9, Inteligência 20, Habilidade Técnica 20, Moral 9; 8 pontos livres.
**Mediana das fontes:** sem fonte com atributos.
**Marcos do arquétipo, em ordem:** Inteligência 9 → Corpo 9 → Habilidade Técnica 9 → Inteligência 15 → Corpo 15 → Inteligência 20 → Habilidade Técnica 15 → Reflexos 9 → Habilidade Técnica 20 → Moral 9.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Sublimação (Sublimation) 0%; Otimização (Optimization) 0%; Exploração integrada (Embedded Exploit) 0%; Turbinagem (Overclock) 0%; Avanço (Dash) 0%; Analgésico (Painkiller) 0%; Tudo cibernético (All Things Cyber) 0%; Hack sequencial (Hack Queue) 0%; Pico de energia (Power Surge) 0%; Punk revitalizado (Renaissance Punk) 0%; De olho em tudo (Eye in the Sky) 0%; Domínio sequencial (Queue Mastery) 0%; Prioridade sequencial (Queue Prioritization) 0%; Aceleração sequencial (Queue Acceleration) 0%; Especulação (Speculation) 0%; Ciclo de resposta (Feedback Loop) 0%; Hack_raiz sequencial (Queue Hack_Root) 0%; Transbordamento (Spillover) 0%.

**Ordem de referência com 80 pontos, com armas inteligentes:** Especialista em aquisição 2/2 → Sub-rotinas de precisão 1/1 → Transferência de mira 3/3 → Velocidade terminal 1/1 → Prisma de alvos 1/1 → Sem escapatória 1/1 → Otimização 1/1 → Exploração integrada 2/2 → Especulação 1/1 → Recirculação 1/1 → Turbinagem 3/3 → Sinergia inteligente 1/1 → Sublimação 1/1 → Analgésico 1/1 → Tudo cibernético 2/2 → De olho em tudo 1/1 → Hack sequencial 2/2 → Pico de energia 1/1 → Punk revitalizado 1/1 → Escorregadio 1/1 → Avanço 2/2 → Aceleração sequencial 3/3 → Domínio sequencial 1/1 → Prioridade sequencial 1/1 → Ciclo de resposta 1/1 → Hack_raiz sequencial 1/1 → Transbordamento 1/1 → anti-CAI 1/1 → Corrida contra a mente 1/1 → Sobrecarga de sistema 1/1 → Propagação de proximidade 1/1 → Atualização de driver 1/1 → Licença cromática 3/3 → Vício em endorfina 1/1 → Comigo ninguém pode 1/1 → Garantia estendida 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Constituição do cromo 1/1 → Subordinação 1/1 → Reciclagem de dados 1/1 → Descarga de adrenalina 3/3 → Mente calma 1/1 → Jamanta 1/1 → Perícia em chips 1/1 → Ciborgue 1/1 → Finalizador: eletrizante 1/1 → Contra-hack 1/1 → Edgerunner 1/1 → Transfusão 1/1 → Tempo emprestado 1/1 → Hack automobilístico 1/1 → Daemon sangrento 1/1 → Exército de uma pessoa só 1/1 → Multitarefa 1/1 → Sifão 1/1 → Primeiros socorros 1/1 → Duro na queda 1/1 → Vício em velocidade 1/1 → Piromania 3/3 → Parkour! 1/1 → Bomba relógio 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Canto* | Sistema operacional | 33 | 33 | — |
| Raven Microcyber | Sistema operacional | 20 | 53 | — |
| Ex-disco (Ex-Disk) | Córtex frontal | 10 | 63 | +6 RAM e carregamento mais rápido |
| Estimulante de memória (Memory Boost) | Córtex frontal | 18 | 81 | RAM ao abater |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 129 | abates reduzem recargas |
| SmartLink (Smart Link) | Mãos | 4 | 133 | obrigatório para armas inteligentes |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 165 | vida percentual |
| F-nix (Feen-X) | Esqueleto | 13 | 178 | recuperação de RAM de emergência |
| Juntas com molas (Spring Joints)† | Esqueleto | 13 | 191 | força de mitigação |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 205 | chance e força de mitigação |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 210 | tempo lento com vida baixa |
| Acelerador sináptico (Synaptic Accelerator)† | Sistema nervoso | 5 | 215 | tempo lento ao ser detectado |
| Converte-dor (Painducer) | Pele | 24 | 239 | — |
| Contracouraça (Countershell)† | Pele | 10 | 249 | +50% chance de mitigação após golpe forte |
| Shock-n-Awe | Pele | 20 | 269 | — |
| Óptica Kiroshi "Sentinela" (Kiroshi Sentry Optics) | Rosto | 2 | 271 | opção barata |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 281 | cura por abate |
| Biomonitor | Circulatório | 14 | 295 | cura automática com vida baixa |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 310 | cura instantânea; ativa Descarga de adrenalina |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 318 | pulo duplo |
| Monofio (Monowire) | Braços | 8 | 326 | — |

**Armas:** Yinglong: submetralhadora inteligente com PEM; Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Orgulho (Pride): pistola de potência; Noite Macabra (Dying Night): pistola de potência; La Chingona Dorada: par de pistolas de potência.
**Hacks:** Turbinagem sem fim: Erro de cibernética → Erro de cibernética → Esgotamento de sinapse → Choque sônico (ativa Exploração integrada e mantém a Turbinagem). Sequência da Kiwi: Erro de cibernética → Curto-circuito → Choque sônico → Esgotamento de sinapse (dano máximo em chefes, com 30+ de RAM). Grupo: Contágio → Curto-circuito → Esgotamento de sinapse → Portal da barreira negra (espalha pelo grupo a partir da Turbinagem).

**Ciclo de combate:** Turbinagem abre a luta (Bomba relógio atordoa) → hacks pagos com vida se espalham pelo grupo → Portal da barreira negra frita as cibernéticas → Yinglong trava na hora e limpa o resto → Daemon sangrento, Biomonitor e Cura ao matar devolvem a vida.
**Ponto fraco:** A Turbinagem drena a vida rápido, não tem ferramentas de furtividade e o Militech Canto só vem no fim de Phantom Liberty.
**Variações:** Até o Militech Canto, o Raven Microcyber já espalha os hacks na hora. A Gamestegy fecha a distância com pistolas de potência; a AlcastHQ usa a Yinglong e a Protótipo: Shingen Mark V. Lizzie, Lexington x-MOD2, Seraph e Dian ainda não estão no catálogo.

### Morgan Blackhand — `morgan_blackhand`

Submetralhadoras inteligentes, lança-projéteis no braço e Sandevistan, no estilo do solo lendário. Sistema operacional: Sandevistan. Dificuldade: baixa.
Evidência: 0 fontes com build completa e 0 parciais. Confiança baixa. Mistura: 50% de `smart_netrunner`; 50% de `run_and_gun`.

**Classes de arma sugeridas, da melhor para a pior:** Armas inteligentes (`smart`), Fuzis de assalto e submetralhadoras (`ar_smg`).
**Atributos no nível 60 com armas inteligentes:** Corpo 15, Reflexos 20, Inteligência 17, Habilidade Técnica 20, Moral 9.
**Mediana das fontes:** sem fonte com atributos.
**Marcos do arquétipo, em ordem:** Reflexos 9 → Habilidade Técnica 9 → Inteligência 9 → Reflexos 15 → Habilidade Técnica 15 → Corpo 15 → Inteligência 15 → Reflexos 20 → Habilidade Técnica 20 → Moral 9.

**Núcleo (nota do arquétipo; adoção nas builds completas):** Avanço (Dash) 0%; Punk revitalizado (Renaissance Punk) 0%; Analgésico (Painkiller) 0%; Tudo cibernético (All Things Cyber) 0%; Pronto, descansado, recarregado (Ready, Rested, Reloaded) 0%; Atirador de elite (Sharpshooter) 0%; Pistoleiro (Gundancer) 0%; Acrobacia aérea (Aerial Acrobat) 0%; Visão concentrada (Tunnel Vision) 0%; A prática leva à perfeição (Practice Makes Perfect) 0%; Transfusão (Transfusion) 0%.

**Ordem de referência com 80 pontos, com armas inteligentes:** Especialista em aquisição 2/2 → Sub-rotinas de precisão 1/1 → Transferência de mira 3/3 → Velocidade terminal 1/1 → Sem escapatória 1/1 → Prisma de alvos 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Escorregadio 1/1 → Avanço 2/2 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Sede de guerra 1/1 → Transfusão 1/1 → Aberração da vida 2/2 → Atualização de driver 1/1 → Aerodinâmica 1/1 → Piromania 3/3 → Duro na queda 1/1 → Licença cromática 3/3 → Multitarefa 1/1 → Edgerunner 1/1 → Primeiros socorros 1/1 → Vento a favor 1/1 → Otimização 1/1 → Exploração integrada 2/2 → Especulação 1/1 → Recirculação 1/1 → Exército de uma pessoa só 1/1 → Vício em endorfina 1/1 → Descarga de adrenalina 3/3 → Mente calma 1/1 → Pulso firme 1/1 → Garantia estendida 1/1 → Jamanta 1/1 → Constituição do cromo 1/1 → Ciborgue 1/1 → Escudo de calor 1/1 → Comigo ninguém pode 1/1 → Memória muscular 1/1 → Vício em velocidade 1/1 → Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → Tempo emprestado 1/1 → Médico de campo 1/1 → Pistoleiro 1/1 → Turbinagem 3/3 → Pico de energia 1/1 → Sublimação 1/1 → Força irrefreável 1/1 → Visão concentrada 1/1 → A prática leva à perfeição 1/1 → Sequência bruta 1/1 → Super deslizada 1/1 → Parkour! 1/1 → Ambidestria 1/1 → Gosto por variedade 1/1 → Sal na ferida 1/1 → Atirar para relaxar 1/1.

**Fontes divergem sobre:** nada relevante.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech "Falcon" Sandevistan (Militech Falcon)* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Sistema lança-projéteis (Projectile Launch System) | Braços | 8 | 47 | — |
| SmartLink (Smart Link) | Mãos | 4 | 51 | obrigatório para armas inteligentes |
| Absorção de choque (Shock Absorber) | Mãos | 12 | 63 | reduz recuo |
| Quitina (Chitin)* | Pele | 40 | 103 | — |
| Armadura subdérmica (Subdermal Armor) | Pele | 4 | 107 | armadura barata |
| Adaptador celular (Cellular Adapter) | Pele | 8 | 115 | armadura e bônus tecnológico; exige Eu sou diferente |
| AutoCAI (Self-ICE) | Córtex frontal | 5 | 120 | bloqueia hack inimigo |
| Núcleo mecatrônico (Mechatronic Core) | Córtex frontal | 5 | 125 | dano contra máquinas |
| Sistema de reforço Kerenzikov (Kerenzikov Boost System) | Córtex frontal | 3 | 128 | melhora o Kerenzikov por custo mínimo |
| Axolotle (Axolotl)* | Córtex frontal | 48 | 176 | abates reduzem recargas |
| Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics) | Rosto | 10 | 186 | mostra inimigos atrás de cobertura |
| Esqueleto epimórfico (Epimorphic Skeleton) | Esqueleto | 32 | 218 | vida percentual |
| Juntas biônicas (Bionic Joints) | Esqueleto | 6 | 224 | armadura; preenche espaço barato |
| Parabelo (Para Bellum) | Esqueleto | 20 | 244 | — |
| Avis rara (Rara Avis)* | Esqueleto | 36 | 280 | — |
| NeoFibra (NeoFiber) | Sistema nervoso | 14 | 294 | chance e força de mitigação |
| Ajustador de reflexo (Reflex Tuner) | Sistema nervoso | 5 | 299 | tempo lento com vida baixa |
| Conversor de adrenalina (Adrenaline Converter)† | Sistema nervoso | 6 | 305 | — |
| Biomonitor | Circulatório | 14 | 319 | cura automática com vida baixa |
| Bomba de sangue (Blood Pump) | Circulatório | 15 | 334 | cura instantânea; ativa Descarga de adrenalina |
| Cura ao matar (Heal-On-Kill) | Circulatório | 10 | 344 | cura por abate |
| Tendões reforçados (Reinforced Tendons) | Pernas | 8 | 352 | pulo duplo |

**Armas:** Protótipo: Shingen Mark V (Prototype: Shingen Mark V): submetralhadora inteligente; Chesapeake: submetralhadora inteligente; Pizdets: submetralhadora inteligente; Ba Xing Chong: escopeta inteligente.

**Ciclo de combate:** Escanear com a Óptica Kiroshi "Oráculo" → Sandevistan no meio do grupo (Bomba relógio atordoa) → rajadas inteligentes da Protótipo: Shingen Mark V → trocar para a Chesapeake em vez de recarregar (Submetraca) → lança-projéteis em grupos e mechs → curar com Biomonitor.
**Ponto fraco:** Sem hacks; Edgerunner custa vida máxima e a Ba Xing Chong só sai no pós-jogo.
**Variações:** Sem Phantom Liberty, a Yinglong substitui a Chesapeake, o Proxiescudo ocupa o lugar da Chitin e o lança-projéteis dispara um foguete por vez. Até a Militech "Falcon" Sandevistan (nível 30), use a Sandevistan Dynalar.


### Classes de arma

Marcos e núcleo saem das builds que usam a classe. Uma vantagem de classe tem nota própria, somada à do arquétipo quando a classe é escolhida.

### Pistolas e revólveres — `handguns`

Tiros na cabeça com Focus e Deadeye; o ramo Double Trouble (2.5) libera duas pistolas ou revólveres de potência. Evidência: 15 fontes com build completa e 5 parciais que usam a classe.

**Marcos da classe:** Moral 9 → Moral 15 → Moral 20.
**Núcleo (adoção nas builds da classe):** Matar ou morrer (High Noon) 93%; Mano a mano (Head to Head) 93%; Mira certeira (Deadeye) 93%; Foco (Focus) 93%; Respiração profunda (Deep Breath) 87%; Morte à distância (California Reaper) 87%; Disparo longo (Long Shot) 87%; Recarregue e repita (Rinse and Reload) 80%; Saque rápido (Quick Draw) 73%; Molezinha (No Sweat) 93%; Nervos de tungstênio (Nerves of Tungsten-Steel) 67%; Correr e atirar (Run 'N' Gun) 53%; Treta em dobro (Double Trouble) 33%; Duas mãos direitas (Two Right Hands) 33%; Tequila tripla (Triple Tequila) 33%; Pitada de amor (Splash of Love) 33%; Desce dois, desce mais (Keep 'Em Comin') 33%.
**Cibernética de sinergia:** Kerenzikov, Coprocessador balístico (Ballistic Coprocessor), Sistema lança-projéteis (Projectile Launch System), Suporte do córtex visual (Visual Cortex Support)†, Moldura cinética (Kinetic Frame), Absorção de choque (Shock Absorber), Força imutável (Immovable Force)*, Camuflagem óptica (Optical Camo).
**Armas icônicas da classe:** Sua Majestade (Her Majesty); Malorian Arms 3516; La Chingona Dorada; Orgulho (Pride); Kongou; Noite Macabra (Dying Night); Genjiroh; Arcanjo (Archangel); Anistia (Amnesty); Fiel (Ol' Reliable); Martelo de Camarada (Comrade's Hammer); Mancenilha (Mancinella); Aparição (Apparition); Caos (Chaos); Morte e juros (Death and Taxes); Lexington x-MOD2; Lizzie; Plano B (Plan B); Serafim (Seraph); Capanga (Skippy); Pane (Crash); Doom Doom; Coroação (Coronation); Pária (Pariah); Cremadora (Scorch); Catahoula; Ambição (Ambition); Guepardo (Cheetah); Anti-crime (Crimestopper); Ogou; Riskit; Rook; Kappa x-MOD2; Águia de aço (Bald Eagle); Gris-Gris; Rosco; Laika; Taigan.

### Fuzis de precisão — `precision`

Abrem o combate de longe; Long Shot tira a perda de dano por distância e Nerves of Tungsten-Steel garante crítico. Evidência: 20 fontes com build completa e 5 parciais que usam a classe.

**Marcos da classe:** Moral 9 → Moral 15 → Moral 20.
**Núcleo (adoção nas builds da classe):** Mira certeira (Deadeye) 95%; Foco (Focus) 95%; Disparo longo (Long Shot) 90%; Morte à distância (California Reaper) 85%; Mano a mano (Head to Head) 95%; Molezinha (No Sweat) 90%; Saque rápido (Quick Draw) 80%; Nervos de tungstênio (Nerves of Tungsten-Steel) 80%; Respiração profunda (Deep Breath) 80%; Matar ou morrer (High Noon) 90%; Recarregue e repita (Rinse and Reload) 80%.
**Cibernética de sinergia:** Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics), Coprocessador balístico (Ballistic Coprocessor), Kerenzikov, Óptica Kiroshi "Clarividente" (Kiroshi Clairvoyant Optics), Proteção de alcance (RangeGuard), Camuflagem óptica (Optical Camo), Interface visual de profundidade de campo (Deep-field Visual Interface)*, Patas de lince (Lynx Paws).
**Armas icônicas da classe:** Sentinela (Overwatch); Rasetsu; Descoberta (Breakthrough); Zero-Cinco (O'Five); Borzaya; Faisqueira (Sparky); Viuveiro (Widow Maker); Supercrítico (Hypercritical); NDI Osprey (Nokota Osprey); Yasha; Foxhound; Achilles x-MOD2.

### Fuzis de assalto e submetralhadoras — `ar_smg`

Fogo automático em movimento; ramo de Reflexos com Dash, recarga e penetração de armadura. Evidência: 14 fontes com build completa e 2 parciais que usam a classe.

**Marcos da classe:** Reflexos 9 → Reflexos 15 → Reflexos 20.
**Núcleo (adoção nas builds da classe):** Atirador de elite (Sharpshooter) 86%; A prática leva à perfeição (Practice Makes Perfect) 79%; Atirar para relaxar (Shoot to Chill) 71%; Pronto, descansado, recarregado (Ready, Rested, Reloaded) 86%; Visão concentrada (Tunnel Vision) 79%; Sal na ferida (Salt in the Wound) 64%; Pistoleiro (Gundancer) 64%; Gosto por variedade (Spice of Life) 64%; Submetraca (Submachine Fun) 57%; Tiro ao vento (Spray and Pray) 50%; Mente sobre matéria (Mind Over Matter) 50%; Kerenzikov aéreo (Air Kerenzikov) 43%.
**Cibernética de sinergia:** Kerenzikov, Absorção de choque (Shock Absorber), Coprocessador balístico (Ballistic Coprocessor), Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)*, Estimulante universal (Universal Booster).
**Armas icônicas da classe:** Fenrir; Protótipo: Shingen Mark V (Prototype: Shingen Mark V); Yinglong; Pizdets; Chesapeake; Resolvedora de Problemas (Problem Solver); Serra Circular (Buzzsaw); Raiju; Hércules 3AX (Hercules 3AX); Psalm 11:6; Carmen; Prejudice; Separados, fracassaremos (Divided We Stand); Moron Labe; Falcão (Hawk); Chinook; Pit Bull; Kyubi x-MOD2; Umbra x-MOD2; Guilhotina x-MOD2 (Guillotine x-MOD2); Erebus.

### Escopetas e metralhadoras — `shotgun_lmg`

Dano de perto e obliteração pelo ramo de Corpo; escopetas e metralhadoras leves e pesadas. Evidência: 7 fontes com build completa e 5 parciais que usam a classe.

**Marcos da classe:** Corpo 9 → Corpo 15 → Corpo 20.
**Núcleo (adoção nas builds da classe):** Obliteração espontânea (Spontaneous Obliteration) 100%; Descarga de sangue (Rush of Blood) 100%; Carnificina cara a cara (Close-quarters Carnage) 100%; Morre! Morre! Morre! (Die! Die! Die!) 100%; Sinistro (Dread) 100%; Como uma pena (Like a Feather) 86%; Balé de balas (Bullet Ballet) 86%; Não para, não para, não (Don't Stop Me Now) 86%; Sede de sangue (Bloodlust) 71%; Lacerar e rasgar (Rip and Tear) 57%; Rompe-crânio (Skullcracker) 57%; Massacre (Onslaught) 29%.
**Cibernética de sinergia:** Absorção de choque (Shock Absorber), Parabelo (Para Bellum), Microgerador (Microgenerator), Força imutável (Immovable Force)*, Conversor de adrenalina (Adrenaline Converter)†, Converte-dor (Painducer), Sistema lança-projéteis (Projectile Launch System), Segundo Fôlego (Second Heart).
**Armas icônicas da classe:** Ba Xing Chong; Tripa (Guts); Soberania (Sovereign); Ordem (Order); Bloody Maria; Dezertora (Dezerter); O Carrasco (The Headsman); Mox; AmStaff (Amstaff); Alabai; Pozhar x-MOD2; Cão Selvagem (Wild Dog); MA70 HB x-MOD2.

### Lâminas — `blades`

Katanas, facas, machetes e lâminas louva-a-deus; desvio de balas, Dash e finalizações. Evidência: 11 fontes com build completa e 2 parciais que usam a classe.

**Marcos da classe:** Reflexos 9 → Reflexos 15 → Reflexos 20.
**Núcleo (adoção nas builds da classe):** Chumbo e aço (Lead and Steel) 100%; Reflexão de balas (Bullet Deflect) 91%; Finalizador: espadachim (Finisher: Bladerunner) 91%; Flash e trovão (Flash and Thunderclap) 91%; Visão dobrada (Seeing Double) 91%; Clarão de aço (Flash of Steel) 91%; Oportunista (Opportunist) 91%; Essa vai longe (Going the Distance) 91%; Sanguinário (Slaughterhouse) 82%; Balas lentas (Bullet Time) 9%.
**Cibernética de sinergia:** Trançado de cabo (Handle Wrap), Apunhalador (Stabber)†, Microrrotores (Microrotors)†, Medula densa (Dense Marrow), Interface visual de profundidade de campo (Deep-field Visual Interface)*, Lâminas louva-a-deus (Mantis Blades), Inversão periférica (Peripheral Inverse)*, Bomba de sangue (Blood Pump).
**Armas icônicas da classe:** Byakko; Errata; Satori; Bisturi (Scalpel); Nehan; Unicórnio Preto (Black Unicorn); Faca de açougueiro (Butcher's Cleaver); Palito de coquetel (Cocktail Stick); Jinchu-maru; Tsumetogi; Volkodav; Gwynbleidd; Laminomática x-MOD2 (Cut-o-Matic x-MOD2); Sihil.

### Contundentes e Braços de gorila — `blunt`

Martelos, tacos e Braços de gorila; controle de grupo com Quake e corpos arremessados. Evidência: 5 fontes com build completa e 3 parciais que usam a classe.

**Marcos da classe:** Corpo 9 → Corpo 15 → Corpo 20.
**Núcleo (adoção nas builds da classe):** Demolição (Wrecking Ball) 100%; Tremor (Quake) 100%; Epicentro (Epicenter) 100%; Finalizador: arremesso brutal (Finisher: Savage Sling) 100%; Descoberta (Breakthrough) 100%; Mata-moscas (Fly Swatter) 100%; Absorção cinética (Kinetic Absorption) 100%; Bate-volta (Clapback) 100%; Efeito cascata (Ripple Effect) 100%; Pós-choque (Aftershock) 100%.
**Cibernética de sinergia:** Braços de gorila (Gorilla Arms), Medula densa (Dense Marrow), Microrrotores (Microrotors)†, Frenesi BioDyne (BioDyne Berserk), Frenesi Militech (Militech Berserk)*, Estabilizador isométrico (Isometric Stabilizer)*.
**Armas icônicas da classe:** Martelo da Sasquatch (Sasquatch's Hammer); Taco de baseball banhado a ouro (Gold-Plated Baseball Bat); Lei de Murphy (Murphy's Law); Pá de zelador (Caretaker's Spade); Boca-de-algodão (Cottonmouth); Sininho (Tinker Bell); Sir John Phallustiff; GBA 9000 (BFC 9000); Pé de cabra (Crowbar); Espanca-neném (Baby Boomer); Taco de baseball xMOD2 (Baseball Bat x-MOD2).

### Armas de arremesso — `throwing`

Facas e machados de arremesso com veneno (Scorpion Sting) e retorno às mãos (Juggler). Evidência: 9 fontes com build completa e 1 parciais que usam a classe.

**Marcos da classe:** Moral 9 → Moral 15 → Moral 20.
**Núcleo (adoção nas builds da classe):** Finalizador: misericórdia (Finisher: Act of Mercy) 100%; Picada de escorpião (Scorpion Sting) 100%; Malabarista (Juggler) 100%; Salto de predador (Pounce) 100%; Mão leve (Sleight of Hand) 100%; Parasita (Parasite) 78%; Corrosão (Corrosion) 56%; Neurotoxina (Neurotoxin) 56%; Absorção de toxina acelerada (Accelerated Toxin Absorption) 56%; Passar adiante (Pay It Forward) 56%; Estilo acima de substância (Style Over Substance) 44%.
**Cibernética de sinergia:** Trançado de cabo (Handle Wrap), Apunhalador (Stabber)†, Patas de lince (Lynx Paws), Camuflagem óptica (Optical Camo), Mamba-negra (Black Mamba)†.
**Armas icônicas da classe:** Caça-cabeças (Headhunter); Presa-azul (Blue Fang); Aguilhão (Stinger); Dente de sabre (Fang); Agaou; Claw x-MOD2; Boar Carver.

### Armas inteligentes — `smart`

Projéteis teleguiados que exigem o SmartLink; Recirculation devolve RAM a cada abate. Evidência: 11 fontes com build completa e 1 parciais que usam a classe.

**Marcos da classe:** Inteligência 9 → Inteligência 15 → Inteligência 20.
**Núcleo (adoção nas builds da classe):** Especialista em aquisição (Acquisition Specialist) 100%; Sub-rotinas de precisão (Precision Subroutines) 100%; Transferência de mira (Target Lock Transfer) 100%; Recirculação (Recirculation) 91%; Sinergia inteligente (Smart Synergy) 91%; Velocidade terminal (Terminal Velocity) 76%; Prisma de alvos (Targeting Prism) 61%; Sem escapatória (No Escape) 55%.
**Cibernética de sinergia:** SmartLink (Smart Link), Óptica Kiroshi "Clarividente" (Kiroshi Clairvoyant Optics), Militech Paraline, Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)*.
**Armas icônicas da classe:** Genjiroh; Protótipo: Shingen Mark V (Prototype: Shingen Mark V); Yinglong; Pizdets; Chesapeake; Hércules 3AX (Hercules 3AX); Ba Xing Chong; Capanga (Skippy); Separados, fracassaremos (Divided We Stand); Anti-crime (Crimestopper); Ogou; Kappa x-MOD2; Yasha.

### Armas tecnológicas — `tech`

Tiro carregado que atravessa cobertura; o Bolt dá dano extra quando solto na janela certa. Evidência: 6 fontes com build completa e 3 parciais que usam a classe.

**Marcos da classe:** Habilidade Técnica 15 → Habilidade Técnica 20.
**Núcleo (adoção nas builds da classe):** Raio (Bolt) 100%; Reação em cadeia (Chain Lightning) 100%; Relógio interno (Internal Clock) 100%; Tempestade de raios (Lightning Storm) 100%; Estado de choque (Shock Value) 83%; Em carga (In Charge) 83%.
**Cibernética de sinergia:** Circuito de retorno (Feedback Circuit)†, Microgerador (Microgenerator), Absorção de choque (Shock Absorber), Sistema lança-projéteis (Projectile Launch System), Compressor de cromo (Chrome Compressor)*, Conversor de adrenalina (Adrenaline Converter)†.
**Armas icônicas da classe:** Rasetsu; Descoberta (Breakthrough); Viuveiro (Widow Maker); Martelo de Camarada (Comrade's Hammer); Raiju; Ordem (Order); Aparição (Apparition); Caos (Chaos); Lizzie; Coroação (Coronation); Pária (Pariah); Cremadora (Scorch); Catahoula; Ambição (Ambition); Gris-Gris; Laika; Foxhound; Achilles x-MOD2.


## 6. Árvores de vantagens

Nomes em pt-BR extraídos do planejador oficial. "Requer" exige o último rank do nó anterior.

### Corpo

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | Analgésico (Painkiller) | — | todas | regenera vida lentamente em combate |
| 4 | 1 | Vício em velocidade (Speed Junkie) | Analgésico | todas | +60% regeneração correndo |
| 4 | 1 | Duro na queda (Comeback Kid) | Analgésico | todas | +1% regeneração por 1% de vida faltante |
| 4 | 1 | Exército de uma pessoa só (Army of One) | Analgésico | todas | +10% regeneração por inimigo próximo |
| 4 | 1 | Vício em endorfina (Dorph-head) | Analgésico | todas | ampliador de vida ou Bomba de sangue dá +100% chance de mitigação por 2 s |
| 4 | 1 | Estrada da fúria (Fury Road) | — | todas | colisão: +50% dano ao alvo, -50% ao seu carro |
| 9 | 2 | Morre! Morre! Morre! (Die! Die! Die!) | — | escopetas e metralhadoras | N1 +12,5% crítico com vigor baixo; N2 cadência e manejo melhoram sem vigor |
| 9 | 1 | Balé de balas (Bullet Ballet) | Morre! Morre! Morre! | escopetas e metralhadoras | -25% dispersão em movimento |
| 9 | 1 | Não para, não para, não (Don't Stop Me Now) | Morre! Morre! Morre! | escopetas e metralhadoras | abaixo de 33% de vigor: +15% chance e +5% força de mitigação |
| 9 | 1 | Como uma pena (Like a Feather) | Morre! Morre! Morre! | escopetas e metralhadoras | sem penalidade de movimento com armas pesadas |
| 9 | 2 | Demolição (Wrecking Ball) | — | contundentes e braços de gorila | N1 -15% vigor; N2 investida bloqueando |
| 9 | 1 | Mata-moscas (Fly Swatter) | Demolição | contundentes e braços de gorila | -40% dano à distância ao bloquear |
| 9 | 1 | Absorção cinética (Kinetic Absorption) | Demolição | contundentes e braços de gorila | bloquear dá +10% vigor e +30% dano por 5 s |
| 9 | 1 | Bate-volta (Clapback) | Demolição | contundentes e braços de gorila | contra-ataques derrubam ou atordoam |
| 9 | 1 | Descoberta (Breakthrough) | Demolição | contundentes e braços de gorila | ataque forte: -40% armadura do alvo por 7 s |
| 15 | 3 | Obliteração espontânea (Spontaneous Obliteration) | Morre! Morre! Morre! | escopetas e metralhadoras | N1 +12,5% crítico sem vigor; N2 +10% dano perto; N3 chance de obliterar (máx. 20%) |
| 15 | 1 | Descarga de sangue (Rush of Blood) | Obliteração espontânea | escopetas e metralhadoras | +20% recarga por 8 s após desmembrar |
| 15 | 1 | Rompe-crânio (Skullcracker) | Obliteração espontânea | escopetas e metralhadoras | coronhada até +200% sem vigor |
| 15 | 1 | Sinistro (Dread) | Obliteração espontânea | escopetas e metralhadoras | -15% armadura inimiga; desmembrar espalha |
| 15 | 1 | Carnificina cara a cara (Close-quarters Carnage) | Obliteração espontânea | escopetas e metralhadoras | +chance de obliterar de perto (máx. 10%) |
| 15 | 1 | Sede de sangue (Bloodlust) | Descarga de sangue; Jamanta | escopetas e metralhadoras | +50 adrenalina ao desmembrar |
| 15 | 3 | Descarga de adrenalina (Adrenaline Rush) | Analgésico | todas | N1 +35 vida; N2 +20% regeneração; N3 ampliadores de vida e Bomba de sangue dão adrenalina de 30% da vida (teto 50%) |
| 15 | 1 | Mente calma (Calm Mind) | Descarga de adrenalina | todas | adrenalina demora +3 s para cair |
| 15 | 1 | Jamanta (Juggernaut) | Descarga de adrenalina | todas | com adrenalina: +20% velocidade e +10% dano |
| 15 | 1 | Força irrefreável (Unstoppable Force) | Descarga de adrenalina | todas | com adrenalina: imune a derrubada, cegueira e lentidão |
| 15 | 1 | Efeito cascata (Ripple Effect) | Mente calma; Pós-choque | contundentes e braços de gorila | +15% vida por inimigo atingido pelo Tremor |
| 15 | 3 | Tremor (Quake) | Demolição | contundentes e braços de gorila | N1 -15% vigor; N2 +20% velocidade; N3 golpe no chão em área |
| 15 | 1 | Epicentro (Epicenter) | Tremor | contundentes e braços de gorila | Tremor no ar escala com a queda |
| 15 | 1 | Pós-choque (Aftershock) | Tremor | contundentes e braços de gorila | +30 vigor por inimigo atingido |
| 20 | 1 | Lacerar e rasgar (Rip and Tear) | Obliteração espontânea | escopetas e metralhadoras | alternar escopeta e coronhada: +100% dano no próximo golpe |
| 20 | 1 | Massacre (Onslaught) | Obliteração espontânea | escopetas e metralhadoras | +20% munição por abate com metralhadora leve |
| 20 | 1 | Sacrifício e ganho (Pain to Gain) | Descarga de adrenalina | todas | com adrenalina: +20% recarga do ampliador de vida por abate |
| 20 | 1 | Finalizador: arremesso brutal (Finisher: Savage Sling) | Tremor | contundentes e braços de gorila | finalizador; cura 20% |

### Reflexos

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | Deltajock (Stuntjock) | — | todas | saltar do veículo atirando; -50% dispersão dirigindo |
| 4 | 1 | Escorregadio (Slippery) | — | todas | mais difícil de ser atingido em movimento |
| 4 | 1 | Super deslizada (Power Slide) | Escorregadio | todas | deslize mais longo |
| 4 | 1 | Memória muscular (Muscle Memory) | Escorregadio | todas | recarrega correndo, deslizando e saltando |
| 4 | 1 | Parkour! | Escorregadio | todas | salta obstáculos mais rápido |
| 4 | 1 | Multitarefa (Multitasker) | Escorregadio | todas | atira correndo, deslizando e saltando |
| 9 | 2 | Pronto, descansado, recarregado (Ready, Rested, Reloaded) | — | fuzis de assalto e submetralhadoras | N1 -10% vigor ao atirar; N2 +30% recarga acima de 50% de vigor |
| 9 | 1 | Gosto por variedade (Spice of Life) | Pronto, descansado, recarregado | fuzis de assalto e submetralhadoras | +15% troca de arma, -30% dispersão após trocar |
| 9 | 1 | Mente sobre matéria (Mind Over Matter) | Pronto, descansado, recarregado | fuzis de assalto e submetralhadoras | -25% recuo mirando |
| 9 | 1 | Visão concentrada (Tunnel Vision) | Pronto, descansado, recarregado | fuzis de assalto e submetralhadoras | +20% alcance efetivo e precisão |
| 9 | 2 | Avanço (Dash) | Escorregadio | todas | N1 -20% vigor de esquiva; N2 libera o Avanço |
| 9 | 1 | Avanço doido (Mad Dash) | Avanço | todas | +100% alcance do avanço na direção de inimigos |
| 9 | 1 | Comigo ninguém pode (Can't Touch This) | Avanço | todas | +100% chance de mitigação durante o Avanço |
| 9 | 1 | Sequência bruta (Mean Streak) | Avanço | todas | +40% vigor por abate avançando |
| 9 | 1 | Pulso firme (Steady Grip) | Avanço | todas | atira durante o Avanço |
| 9 | 1 | Flash e trovão (Flash and Thunderclap) | Avanço doido; Visão dobrada | lâminas | ataque forte salta até o alvo (até +50% dano) |
| 9 | 2 | Chumbo e aço (Lead and Steel) | Escorregadio | lâminas | N1 -15% vigor; N2 bloqueia balas |
| 9 | 1 | Reflexão de balas (Bullet Deflect) | Chumbo e aço | lâminas | devolve balas para a mira acima de 33% de vigor |
| 9 | 1 | Visão dobrada (Seeing Double) | Chumbo e aço | lâminas | contra-ataques mais fortes |
| 9 | 1 | Balas lentas (Bullet Time) | Reflexão de balas | lâminas | com tempo lento, deflexão não gasta vigor e acerta crítico |
| 15 | 3 | Atirador de elite (Sharpshooter) | Pronto, descansado, recarregado | fuzis de assalto e submetralhadoras | N3 acertos acumulam até 7 cargas (7% vigor cada) |
| 15 | 1 | Pistoleiro (Gundancer) | Atirador de elite | fuzis de assalto e submetralhadoras | mirar não reduz velocidade |
| 15 | 1 | Tiro ao vento (Spray and Pray) | Atirador de elite | fuzis de assalto e submetralhadoras | -10% vigor sem mirar |
| 15 | 1 | A prática leva à perfeição (Practice Makes Perfect) | Atirador de elite | fuzis de assalto e submetralhadoras | +7% chance e dano crítico por carga |
| 15 | 1 | Atirar para relaxar (Shoot to Chill) | Atirador de elite | fuzis de assalto e submetralhadoras | +4% penetração de armadura por carga |
| 15 | 1 | Kerenzikov aéreo (Air Kerenzikov) | Pistoleiro; Acrobacia aérea | fuzis de assalto e submetralhadoras | Kerenzikov no ar suspende V |
| 15 | 3 | Avanço aéreo (Air Dash) | Avanço | todas | N1 -20% vigor; N2 +20% velocidade; N3 avanço no ar |
| 15 | 1 | Acrobacia aérea (Aerial Acrobat) | Avanço aéreo | todas | melhor controle no ar |
| 15 | 1 | Aerodinâmica (Aerodynamic) | Avanço aéreo | todas | +30% força de mitigação no ar |
| 15 | 3 | Finalizador: espadachim (Finisher: Bladerunner) | Chumbo e aço | lâminas | N1 -15% vigor; N2 +20% velocidade; N3 finalizador, cura 25% |
| 15 | 1 | Clarão de aço (Flash of Steel) | Finalizador: espadachim | lâminas | +25% velocidade por 6 s após finalizador |
| 15 | 1 | Oportunista (Opportunist) | Finalizador: espadachim | lâminas | alvos atordoados ou sangrando são finalizados antes |
| 15 | 1 | Essa vai longe (Going the Distance) | Finalizador: espadachim | lâminas | +100% alcance do finalizador |
| 20 | 1 | Sal na ferida (Salt in the Wound) | Atirador de elite | fuzis de assalto e submetralhadoras | fuzil de assalto: 7 acertos seguidos causam bônus igual à soma |
| 20 | 1 | Submetraca (Submachine Fun) | Atirador de elite | fuzis de assalto e submetralhadoras | trocar submetralhadora recarrega; +22% cadência |
| 20 | 1 | Vento a favor (Tailwind) | Avanço aéreo | todas | +25 vigor por avanço aéreo ou pulo duplo |
| 20 | 1 | Sanguinário (Slaughterhouse) | Finalizador: espadachim | lâminas | todo golpe aplica sangramento; +25 vigor ao desmembrar |

### Inteligência

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | De olho em tudo (Eye in the Sky) | — | todas | realça câmeras; hacks por câmera custam -1 RAM e duram +50% |
| 4 | 1 | Aviso: perigo de explosão (Warning: Explosion Hazard) | De olho em tudo | todas | +40% explosão de dispositivos; +80% em alvos hackeados |
| 4 | 1 | Cypher_AbateForçado (ForceKill Cypher) | De olho em tudo | todas | -1 na sequência de invasão |
| 4 | 1 | Otimização (Optimization) | — | todas | +35% recuperação de RAM |
| 4 | 1 | Criptografia (Encryption) | Otimização | todas | -30% rastreabilidade |
| 4 | 1 | Propagação de proximidade (Proximate Propagation) | Otimização | todas | custo de RAM cai de perto (máx. -35%) |
| 4 | 1 | Subordinação (Subordination) | Otimização | todas | +100% duração de Controle em alvo com vida cheia |
| 4 | 1 | Hack automobilístico (Carhacker) | — | todas | hacks de veículos |
| 9 | 2 | Hack sequencial (Hack Queue) | De olho em tudo | todas | N1 +1 RAM; N2 fila de 2 hacks |
| 9 | 1 | Contra-hack (Counter-a-hack) | Hack sequencial | todas | revida trilha-rede através de paredes |
| 9 | 1 | Reciclagem de dados (Data Recycler) | Hack sequencial | todas | devolve 80% da RAM da fila ao abater |
| 9 | 1 | Copiar e colar (Copy-Paste) | Contra-hack | todas | hack no trilha-rede espalha aos aliados |
| 9 | 1 | Ciclo de resposta (Feedback Loop) | Hack sequencial | todas | +25% recuperação de RAM por hack na fila |
| 9 | 1 | Sifão (Siphon) | anti-CAI | todas | Monofio recupera 0,5 a 1 RAM por golpe |
| 9 | 2 | Exploração integrada (Embedded Exploit) | Otimização | todas | N1 +10% recuperação de RAM; N2 +60% dano de hack em alvo sob Controle, Discreto ou Distrair |
| 9 | 1 | Especulação (Speculation) | Exploração integrada | todas | abate por hack de Combate devolve 25% da RAM |
| 9 | 1 | anti-CAI (ICEpick) | Exploração integrada | todas | -1 RAM em Combate contra alvo já hackeado |
| 9 | 1 | Sobrecarga de sistema (System Overwhelm) | Exploração integrada | todas | +7% dano de hack por efeito único no alvo |
| 9 | 1 | Trilha-oculto (Shadowrunner) | Exploração integrada | todas | abate corpo a corpo zera o rastreio |
| 9 | 1 | Recirculação (Recirculation) | Especulação; Sub-rotinas de precisão | armas inteligentes | abate com arma inteligente: +2 RAM e 50% da RAM no alvo |
| 9 | 2 | Especialista em aquisição (Acquisition Specialist) | — | armas inteligentes | N1 +10% mira; N2 trava mais rápida e recarga não perde a trava |
| 9 | 1 | Sem escapatória (No Escape) | Especialista em aquisição | armas inteligentes | acertar renova a trava |
| 9 | 1 | Sub-rotinas de precisão (Precision Subroutines) | Especialista em aquisição | armas inteligentes | +2% precisão por RAM máxima |
| 15 | 3 | Aceleração sequencial (Queue Acceleration) | Hack sequencial | todas | N1 +1 RAM; N2 -1 RAM em dispositivos; N3 fila de 3 |
| 15 | 1 | Hack_raiz sequencial (Queue Hack_Root) | Aceleração sequencial | todas | -1 RAM no primeiro hack de cada categoria a partir do segundo da fila |
| 15 | 1 | Prioridade sequencial (Queue Prioritization) | Aceleração sequencial | todas | +50% carregamento do primeiro hack |
| 15 | 1 | Finalizador: eletrizante (Finisher: Live Wire) | Aceleração sequencial | todas | finalizador do Monofio: 15% vida e 5 RAM |
| 15 | 1 | Daemon sangrento (Blood Daemon) | Hack_raiz sequencial; Sublimação | todas | em Turbinagem: +40 vida por hack na fila ao abater |
| 15 | 3 | Turbinagem (Overclock) | Exploração integrada | todas | N1 +10% recuperação; N2 +10% dano de hack; N3 hackeia sem RAM por 14 s, pagando 10 de vida por RAM (recarga 30 s) |
| 15 | 1 | Corrida contra a mente (Race Against Mind) | Turbinagem | todas | até +50% dano de hack com vida baixa |
| 15 | 1 | Sublimação (Sublimation) | Turbinagem | todas | em Turbinagem, recuperar RAM cura |
| 15 | 1 | Pico de energia (Power Surge) | Turbinagem | todas | ativar Turbinagem cura 5x a RAM máxima |
| 15 | 3 | Transferência de mira (Target Lock Transfer) | Especialista em aquisição | armas inteligentes | trava preservada ao trocar de arma ou soltar a mira |
| 15 | 1 | Prisma de alvos (Targeting Prism) | Transferência de mira | armas inteligentes | +1 alvo simultâneo |
| 15 | 1 | Velocidade terminal (Terminal Velocity) | Transferência de mira | armas inteligentes | projétil mais rápido após abate |
| 20 | 1 | Domínio sequencial (Queue Mastery) | Aceleração sequencial | todas | fila de 4; último hack custa -50% RAM; +15% dano com fila travada |
| 20 | 1 | Transbordamento (Spillover) | Turbinagem | todas | em Turbinagem: 50% de chance de espalhar o hack |
| 20 | 1 | Sinergia inteligente (Smart Synergy) | Turbinagem; Transferência de mira | armas inteligentes | em Turbinagem: trava instantânea e +25% em alvo hackeado |

### Habilidade Técnica

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | Sede de guerra (Glutton for War) | — | todas | +5% recarga de ampliadores de vida e granadas por abate |
| 4 | 1 | Transfusão (Transfusion) | Sede de guerra | todas | +30% cura na última carga |
| 4 | 1 | Primeiros socorros (First Aid) | Sede de guerra | todas | +15% recarga com 1 carga gasta |
| 4 | 1 | Automaníaco (Gearhead) | — | todas | +33% vida do veículo; armas do veículo +25% |
| 9 | 2 | Aberração da vida (Health Freak) | Sede de guerra | todas | N1 +8% recarga; N2 +1 carga de ampliador de vida |
| 9 | 1 | Sobras de demolição (Demolitions Surplus) | Aberração da vida | todas | +1 carga de granada |
| 9 | 1 | Tempo emprestado (Borrowed Time) | Aberração da vida | todas | abate com menos de 25% de vida e sem cargas devolve 1 item |
| 9 | 1 | Médico de campo (Field Medic) | Aberração da vida | todas | cura 15% mais rápida |
| 9 | 1 | Vai com tudo (Coming in Hot) | Aberração da vida | todas | +50% recarga de granada sem cargas |
| 9 | 2 | Tudo cibernético (All Things Cyber) | — | todas | N1 +10% modificadores; N2 -20% custo em Esqueleto e Pele |
| 9 | 1 | Atualização de driver (Driver Update) | Tudo cibernético | todas | cada cibernética ganha 1 modificador |
| 9 | 1 | Punk revitalizado (Renaissance Punk) | Tudo cibernético | todas | +4 de capacidade por atributo em 9 ou mais |
| 9 | 1 | Dia de sorte (Lucky Day) | Tudo cibernético | todas | +25% componentes ao saquear |
| 9 | 1 | Constituição do cromo (Chrome Constitution) | Tudo cibernético | todas | -5% dano recebido com Esqueleto e Pele completos |
| 9 | 1 | Perícia em chips (Chipware Connoisseur) | Atualização de driver | todas | escolhe o modificador ao melhorar cibernética |
| 15 | 3 | Piromania (Pyromania) | Aberração da vida | todas | N3 explosões acumulam até 5 cargas de velocidade e dano |
| 15 | 1 | Fogo ainda mais amigo (Friendlier Fire) | Piromania | todas | +50% resistência às próprias explosões |
| 15 | 1 | Cidade para queimar (Burn This City) | Piromania | todas | 5 cargas de Piromania devolvem 1 granada |
| 15 | 1 | Promoção-relâmpago (Flash Sale) | Piromania | todas | dobra granadas de luz, fumaça e reconhecimento |
| 15 | 1 | Escudo de calor (Heat Shield) | Piromania | todas | +10% chance de mitigação por carga de Piromania |
| 15 | 1 | Lança-morte (Doomlauncher) | Fogo ainda mais amigo; Ambidestria | todas | +1 carga e recarga do lança-projéteis |
| 15 | 3 | Licença cromática (License to Chrome) | Tudo cibernético | todas | N1 +10% modificadores; N2 +40 armadura; N3 terceiro espaço de Esqueleto |
| 15 | 1 | Garantia estendida (Extended Warranty) | Licença cromática | todas | +15% duração de cibernéticas |
| 15 | 1 | Ambidestria (Ambidextrous) | Licença cromática | todas | segundo espaço de Mãos |
| 15 | 1 | Eu sou diferente (Built Different) | Licença cromática | todas | permite o Cellular Adapter |
| 15 | 1 | Ciborgue (Cyborg) | Licença cromática | todas | -15% recarga com todos os espaços preenchidos |
| 15 | 3 | Raio (Bolt) | — | armas tecnológicas | N1 +20% carga; N2 +15% dano carregado; N3 Raio: soltar pouco antes da carga total, +30% dano |
| 15 | 1 | Em carga (In Charge) | Raio | armas tecnológicas | arma carregada não dispara sozinha |
| 15 | 1 | Relógio interno (Internal Clock) | Raio | armas tecnológicas | janela maior para o Raio |
| 15 | 1 | Estado de choque (Shock Value) | Raio | armas tecnológicas | Raio ignora armadura |
| 15 | 1 | Tempestade de raios (Lightning Storm) | Raio | armas tecnológicas | +10% carga por Raio, até 3 vezes |
| 20 | 1 | Bomba relógio (Ticking Time Bomb) | Piromania; Licença cromática | todas | ativar sistema operacional solta PEM; -50% dano recebido carregando |
| 20 | 1 | Edgerunner | Licença cromática | todas | excede a capacidade em até 50 (-0,5% vida por ponto); Fúria: +10% dano, +30% chance e +50% dano crítico |
| 20 | 1 | Reação em cadeia (Chain Lightning) | Raio | armas tecnológicas | Raio elétrico atinge até 3 inimigos próximos |

### Moral

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | Guerreiro da estrada (Road Warrior) | — | todas | Sandevistan e Kerenzikov dirigindo |
| 4 | 1 | Perícia felina (Feline Footwork) | — | todas | agachado: +15% velocidade e +15% chance de mitigação |
| 4 | 1 | Acobertado (Unexposed) | Perícia felina | todas | +20% chance de mitigação mirando de cobertura |
| 4 | 1 | Alvo pequeno (Small Target) | Perícia felina | todas | +20% chance de mitigação agachado e parado |
| 4 | 1 | Ponto cego (Blind Spot) | Perícia felina | todas | quanto mais mitigação agachado, mais lenta a detecção |
| 4 | 1 | Instinto assassino (Killer Instinct) | — | todas | +25% dano fora de combate com facas, machados e armas silenciadas |
| 4 | 1 | Ordem de silêncio (Gag Order) | Instinto assassino | todas | acertar quem detectou atrasa os demais |
| 4 | 1 | Fuga rápida (Quick Getaway) | Instinto assassino | todas | +10% velocidade por abate sem ser visto |
| 9 | 2 | Foco (Focus) | — | pistolas e revólveres e fuzis de precisão | N1 +10% dano na cabeça; N2 mirar com vigor cheio: 2,5 s sem gastar vigor |
| 9 | 1 | Mano a mano (Head to Head) | Foco | pistolas e revólveres e fuzis de precisão | abate renova o Foco |
| 9 | 1 | Recarregue e repita (Rinse and Reload) | Foco | pistolas e revólveres e fuzis de precisão | abate mirando acelera a próxima recarga |
| 9 | 1 | Rojão! (Pull!) | Foco | pistolas e revólveres e fuzis de precisão | acertar granadas no ar |
| 9 | 1 | Molezinha (No Sweat) | Foco | pistolas e revólveres e fuzis de precisão | -50% do custo final do Foco por abate |
| 9 | 1 | Respiração profunda (Deep Breath) | Mano a mano | pistolas e revólveres e fuzis de precisão | tempo 25% mais lento em Foco |
| 9 | 2 | Treta em dobro (Double Trouble) | — | pistolas e revólveres | N1 duas pistolas ou revólveres de potência, -37,5% dano cada; N2 Furacão Heywood |
| 9 | 1 | Duas mãos direitas (Two Right Hands) | Treta em dobro | pistolas e revólveres | menos recuo, dispersão e vigor com duas armas |
| 9 | 1 | Tequila tripla (Triple Tequila) | Treta em dobro | pistolas e revólveres | +10% chance de mitigação por abate, até 3 vezes |
| 9 | 1 | Pitada de amor (Splash of Love) | Treta em dobro | pistolas e revólveres | rajada dupla +50% cadência |
| 9 | 1 | Desce dois, desce mais (Keep 'Em Comin') | Treta em dobro | pistolas e revólveres | vigor por abate com duas armas |
| 9 | 2 | Picada de escorpião (Scorpion Sting) | — | armas de arremesso | N1 -15% retorno; N2 crítico ou cabeça aplica veneno |
| 9 | 1 | Corrosão (Corrosion) | Picada de escorpião | armas de arremesso | veneno em robôs, drones e torretas |
| 9 | 1 | Neurotoxina (Neurotoxin) | Picada de escorpião | armas de arremesso | veneno também sangra e impede corrida |
| 9 | 1 | Absorção de toxina acelerada (Accelerated Toxin Absorption) | Picada de escorpião | armas de arremesso | consome o veneno em dano imediato |
| 9 | 1 | Parasita (Parasite) | Picada de escorpião | armas de arremesso | +15 vida em crítico ou cabeça |
| 15 | 3 | Mira certeira (Deadeye) | Foco | pistolas e revólveres e fuzis de precisão | N1 +10% cabeça; N2 -25% vigor; N3 acima de 85% de vigor: +25% cabeça e sem dispersão |
| 15 | 1 | Saque rápido (Quick Draw) | Mira certeira | pistolas e revólveres e fuzis de precisão | +30% troca de arma; +30% vigor ao trocar em combate |
| 15 | 1 | Matar ou morrer (High Noon) | Mira certeira | pistolas e revólveres e fuzis de precisão | abate na cabeça: +35% recarga e tempo lento recarregando |
| 15 | 1 | Disparo longo (Long Shot) | Mira certeira | pistolas e revólveres e fuzis de precisão | dano total a qualquer distância |
| 15 | 1 | Morte à distância (California Reaper) | Mira certeira | pistolas e revólveres e fuzis de precisão | +30% vigor por abate na cabeça |
| 15 | 1 | Sumiço (Vanishing Act) | Morte rasteira | todas | Camuflagem óptica ativa ao deslizar ou correr agachado |
| 15 | 3 | Ninjutsu | — | todas | N1 +15% velocidade agachado; N2 +15% chance de mitigação; N3 correr agachado |
| 15 | 1 | Serpentina (Serpentine) | Ninjutsu | todas | +30% chance de mitigação correndo agachado |
| 15 | 1 | Morte rasteira (Creeping Death) | Ninjutsu | todas | abate furtivo: +15% vida e vigor |
| 15 | 1 | Avanço shinobi (Shinobi Sprint) | Ninjutsu | todas | -75% vigor correndo agachado em combate |
| 15 | 1 | Salto de predador (Pounce) | Finalizador: misericórdia | armas de arremesso | finaliza de mais longe |
| 15 | 3 | Malabarista (Juggler) | Picada de escorpião | armas de arremesso | N2 +20% cabeça; N3 abate zera a recarga dos arremessos |
| 15 | 1 | Passar adiante (Pay It Forward) | Malabarista | armas de arremesso | +200% no primeiro golpe após recuperar a faca |
| 15 | 1 | Finalizador: misericórdia (Finisher: Act of Mercy) | Malabarista | armas de arremesso | finalizador; ativa Malabarista; cura 25% |
| 15 | 1 | Mão leve (Sleight of Hand) | Malabarista | armas de arremesso | +20% dano crítico por Malabarista, até 5 vezes |
| 20 | 1 | Nervos de tungstênio (Nerves of Tungsten-Steel) | Mira certeira | pistolas e revólveres e fuzis de precisão | crítico garantido na cabeça; até +25% com a distância (revólver e fuzis, não pistola) |
| 20 | 1 | Correr e atirar (Run 'N' Gun) | Mira certeira | pistolas e revólveres | pistola: atirar sem mirar não gasta vigor |
| 20 | 1 | Estilo acima de substância (Style Over Substance) | Ninjutsu; Malabarista | armas de arremesso | crítico garantido em arremesso correndo agachado, deslizando ou avançando |

### Relic

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| — | 1 (custa 3) | Furtividade emergencial (Emergency Cloaking) | — | todas | Camuflagem óptica em combate faz inimigos perderem V |
| — | 1 | Protocolo sensorial (Sensory Protocol) | Furtividade emergencial | todas | ser detectado agachado desacelera o tempo; sair da vista encerra o combate |
| — | 1 (custa 3) | Liberação (Jailbreak) | — | todas | habilidades extras das cibernéticas de braço |
| — | 1 | Mapeamento espacial (Spatial Mapping) | Liberação | todas | salto das Lâminas Louva-a-deus incapacita |
| — | 1 | Remoção de limitador (Limiter Removal) | Liberação | todas | onda de choque dos Braços de Gorila derruba |
| — | 1 | Adição de lançamentos (Launch Capacity Override) | Liberação | todas | +1 carga do lança-projéteis |
| — | 1 | Túnel de dados (Data Tunneling) | Liberação | todas | Monofio espalha o hack |
| — | 1 (custa 3) | Análise de vulnerabilidade (Vulnerability Analytics) | — | todas | pontos fracos: 100% crítico, +25% penetração e PEM |
| — | 1 | Aprendizado de IA (Machine Learning) | Análise de vulnerabilidade | todas | destruir pontos fracos aumenta frequência e dano crítico |


## 7. Cibernética

Custo de capacidade, igual em todos os tiers. * = icônica. † = tradução livre desta base, sem confirmação no jogo: cite sempre com o nome em inglês. Terceiro espaço de Esqueleto: Licença cromática 3/3. Segundo espaço de Mãos: Ambidestria.

| Espaço (quantidade) | Itens e custo de capacidade |
|---|---|
| Sistema operacional (1) | Arasaka Shadow 14; Frenesi BioDyne (BioDyne Berserk) 20; Biotech Σ 16; Compressor de cromo (Chrome Compressor)* 0; Sandevistan Dynalar (Dynalar Sandevistan) 18; Militech "Apogeu" Sandevistan (Militech Apogee)* 44; Frenesi Militech (Militech Berserk)* 35; Militech Canto* 33; Militech "Falcon" Sandevistan (Militech Falcon)* 39; Militech Paraline 14; Frenesi Moore Technologies (Moore Tech Berserk) 12; NetWatch Netdriver* 25; QianT "Warp Dancer" Sandevistan (QianT Warp Dancer) 14; Raven Microcyber 20; Tetratronic Rippler 16; Frenesi Zetatech (Zetatech Berserk) 16; Sandevistan Zetatech (Zetatech Sandevistan) 20 |
| Córtex frontal (3) | Axolotle (Axolotl)* 48; Biocondutor (Bioconductor) 16; Gerenciamento de RAM Camillo (Camillo RAM Manager) 8; Otimizador cibersomático COX-2 (COX-2 Cybersomatic Optimizer)* 50; Ex-disco (Ex-Disk) 10; Sistema de reforço Kerenzikov (Kerenzikov Boost System) 3; Núcleo mecatrônico (Mechatronic Core) 5; Estimulante de memória (Memory Boost) 18; Módulo Newton (Newton Module) 14; Ajustador quântico (Quantum Tuner)* 45; Realocador de RAM (RAM Reallocator)* 40; Melhoria de RAM (RAM Upgrade) 8; AutoCAI (Self-ICE) 5 |
| Braços (1) | Braços de gorila (Gorilla Arms) 8; Lâminas louva-a-deus (Mantis Blades) 8; Monofio (Monowire) 8; Sistema lança-projéteis (Projectile Launch System) 8; Monofio elétrico (Electrifying Monowire)† 8 |
| Esqueleto (2) | Juntas biônicas (Bionic Joints) 8; Medula densa (Dense Marrow) 16; Esqueleto epimórfico (Epimorphic Skeleton) 40; F-nix (Feen-X) 16; Moldura cinética (Kinetic Frame) 16; Parabelo (Para Bellum) 25; Recuperação de RAM (RAM Recoup) 14; Avis rara (Rara Avis)* 45; Cicatrizador (Scar Coalescer)† 20; Escaravelho (Scarab) 14; Juntas com molas (Spring Joints)† 16; Ossos de titânio (Titanium Bones)† 6; Estimulante universal (Universal Booster) 25 |
| Sistema nervoso (3) | Conversor de adrenalina (Adrenaline Converter)† 6; Adrenogatilho (Adreno-trigger)* 20; Sensores atômicos (Atomic Sensors) 5; Interface visual de profundidade de campo (Deep-field Visual Interface)* 40; Kerenzikov 12; NeoFibra (NeoFiber) 14; Ajustador de reflexo (Reflex Tuner) 5; Revulsor* 35; Apunhalador (Stabber)† 12; Acelerador sináptico (Synaptic Accelerator)† 5; Injetor de tirosina (Tyrosine Injector)† 8; Suporte do córtex visual (Visual Cortex Support)† 20 |
| Pele (3) | Carapaça (Carapace)† 16; Adaptador celular (Cellular Adapter) 10; Quitina (Chitin)* 50; Malha Cogito (Cogito Lattice) 12; Contracouraça (Countershell)† 12; Defenzikov 20; Nanorrevestimento (Nano-plating) 20; Camuflagem óptica (Optical Camo) 20; Editor de dor (Pain Editor)† 35; Converte-dor (Painducer) 30; Inversão periférica (Peripheral Inverse)* 30; Proxiescudo (ProxiShield) 10; Proteção de alcance (RangeGuard) 14; Shock-n-Awe 25; Armadura subdérmica (Subdermal Armor) 5 |
| Rosto (1) | Óptica Kiroshi "Clarividente" (Kiroshi Clairvoyant Optics) 8; Óptica Kiroshi "Cocatriz" (Kiroshi Cockatrice Optics)* 30; Óptica Kiroshi "Profeta" (Kiroshi Doomsayer Optics) 2; Óptica Kiroshi "Sentinela" (Kiroshi Sentry Optics) 2; Óptica Kiroshi "Espreitador" (Kiroshi Stalker Optics) 2; Óptica Kiroshi "Oráculo" (Kiroshi The Oracle Optics) 10 |
| Mãos (1) | Coprocessador balístico (Ballistic Coprocessor) 2; Trançado de cabo (Handle Wrap) 8; Força imutável (Immovable Force)* 35; Microgerador (Microgenerator) 9; Absorção de choque (Shock Absorber) 12; SmartLink (Smart Link) 4 |
| Circulatório (3) | Estimulante de adrenalina (Adrenaline Booster)† 14; Biomonitor 14; Mamba-negra (Black Mamba)† 16; Bomba de sangue (Blood Pump) 15; Revestimento de embreagem (Clutch Padding)† 12; Reciclador eletromagnético (Electromag Recycler)* 40; Circuito de retorno (Feedback Circuit)† 14; Cura ao matar (Heal-On-Kill) 10; Estabilizador isométrico (Isometric Stabilizer)* 40; Microrrotores (Microrotors)† 12; Segundo Fôlego (Second Heart) 30; Evasão de ameaças (ThreatEvac)† 5 |
| Pernas (1) | Tornozelos fortificados (Fortified Ankles) 6; Tendões de Jenkins (Jenkins' Tendons) 6; Sistema de ligamentos Leeroy (Leeroy Ligament System)* 8; Patas de lince (Lynx Paws) 5; Tendões reforçados (Reinforced Tendons) 8 |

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

| Arma | Tipo | Como obter | Disponibilidade |
|---|---|---|---|
| Sentinela (Overwatch) | Fuzil de alta precisão de potência, silenciado | Presente da Panam após “Colhendo tempestades” (Riders on the Storm) | não perdível |
| Rasetsu | Fuzil de alta precisão tecnológico | “Pense e Dance” (You Know My Name), no ninho de atirador do Black Sapphire | Phantom Liberty; não perdível |
| Descoberta (Breakthrough) | Fuzil de alta precisão tecnológico | Especificação de criação: Olga Longmead, atividade “Novo chefe, novas regras” (New Boss, New Rules) | não perdível |
| Zero-Cinco (O'Five) | Fuzil de alta precisão de potência explosivo | Fazer Buck apostá-lo em “Pé na porta, soco na cara” (Beat on the Brat: Arroyo) | não perdível |
| Borzaya | Fuzil de alta precisão de potência incendiário | Carga aérea perto do Brave Atlas, em Dogtown | Phantom Liberty |
| Faisqueira (Sparky) | Fuzil de alta precisão de potência elétrico | Base Scavenger com nave no telhado, em Terra Cognita | Phantom Liberty |
| Viuveiro (Widow Maker) | Fuzil de precisão tecnológico | Saquear Nash em “Encruzilhada” (Ghost Town) | não perdível |
| Sua Majestade (Her Majesty) | Pistola de potência silenciada | Alex entrega em “Agora só falta você” (Get It Together) | Phantom Liberty; durante a missão |
| Malorian Arms 3516 | Pistola de potência | Tirar de Grayson em “Chippin' In” | não perdível |
| La Chingona Dorada | Par de pistolas de potência | Ofrenda de Jackie após “Amigo é coisa pra se guardar” (Heroes); enviar Jackie para casa | depende de escolha; Herold vende |
| Orgulho (Pride) | Pistola de potência | Final da Rogue, “Batendo na porta do céu” (Knockin' on Heaven's Door) | só em final específico |
| Kongou | Pistola de potência | Criado-mudo de Yorinobu em “O roubo” (The Heist) | perdível; Herold vende |
| Noite Macabra (Dying Night) | Pistola de potência | Wilson, em “Tiro ao alvo” (The Gun) | não perdível |
| Genjiroh | Pistola inteligente | Andar 21 em “Eu quero é botar meu bloco na rua” (Play It Safe) (código 2906) ou Propriedade Arasaka | não perdível |
| Arcanjo (Archangel) | Revólver de potência | Presente do Kerry após “A Like Supreme” | não perdível |
| Anistia (Amnesty) | Revólver de potência | Desafio das garrafas do Cassidy em “Antes da chuva chegar” (We Gotta Live Together) | só no final da Panam |
| Fiel (Ol' Reliable) | Revólver de potência com mira | Ficar do lado de Bree e matar Dante em “Erva venenosa” (Shot by Both Sides) | Phantom Liberty; escolha |
| Martelo de Camarada (Comrade's Hammer) | Revólver tecnológico | Especificação de criação: Darius Miles, atividade na Hargreaves Street (Arroyo) | não perdível |
| Mancenilha (Mancinella) | Revólver de potência | Mr. Hands entrega em “O último julgamento” (Run This Town) | Phantom Liberty |
| Fenrir | Submetralhadora de potência incendiária | Esconderijo Maelstrom, missão dos monges (“Sacro profano” (Sacrum Profanum)) | não perdível |
| Protótipo: Shingen Mark V (Prototype: Shingen Mark V) | Submetralhadora inteligente | Contêiner 667 no Parque Industrial Arasaka | não perdível |
| Yinglong | Submetralhadora inteligente com PEM | Especificação de criação: Denzel Cryer, atividade em Wellsprings | não perdível |
| Pizdets | Submetralhadora inteligente | Boris Ribakov no trabalho O espião e o “jeitinho” (Spy in the Jungle) | Phantom Liberty |
| Chesapeake | Submetralhadora inteligente | Cargas aéreas de Dogtown a partir do nível 41 | Phantom Liberty |
| Resolvedora de Problemas (Problem Solver) | Submetralhadora de potência | Guarda Wraith no portão do acampamento, “Colhendo tempestades” (Riders on the Storm) | não perdível |
| Serra Circular (Buzzsaw) | Submetralhadora de potência | Especificação de criação: atividade atrás da medicânica de Northside | não perdível |
| Raiju | Submetralhadora tecnológica | Esconderijo de Ross Ulmer, atividade Kress Street | Phantom Liberty |
| Hércules 3AX (Hercules 3AX) | Fuzil de assalto inteligente | Depósito no trabalho “Jornada da redenção” (Roads to Redemption) | Phantom Liberty |
| Psalm 11:6 | Fuzil de assalto de potência | Especificação de criação: Tom Ayer, atividade “Só dizer não” (Just Say No) | não perdível |
| Carmen | Fuzil de assalto de potência | Ajudar Paco em “Entrei de gaiato no navio” (Balls to the Wall) | Phantom Liberty; escolha |
| Prejudice | Fuzil de assalto de potência | Arsenal do Afterlife em “Bota pra fudê” (For Whom the Bell Tolls) | só no final da Rogue |
| Ba Xing Chong | Escopeta inteligente | Especificação de criação no cofre de Adam Smasher, no Ebunike | pós-jogo |
| Tripa (Guts) | Escopeta de potência | Arbusto no Memorial Park | não perdível |
| Soberania (Sovereign) | Escopeta de potência de cano duplo | Especificação de criação: Shinobu Imai, atividade “Mercado de trabalho moderno” (Modern Labor Market) (Japantown) | não perdível |
| Ordem (Order) | Escopeta tecnológica de cano duplo | Herold Lowe, no Estádio da EBM Petrochem | Phantom Liberty |
| Bloody Maria | Escopeta de potência | Concluir todos os trabalhos de El Capitán | não perdível |
| Dezertora (Dezerter) | Escopeta de potência de cano duplo | Poupar Rinder em “Caubói fora da lei” (The Man Who Killed Jason Foreman); garagem 1975 | Phantom Liberty; escolha |
| O Carrasco (The Headsman) | Escopeta de potência | Especificação de criação: minotauro Militech, atividade em North Oak | não perdível |
| Byakko | Katana | Concluir todos os trabalhos da Wakako | não perdível |
| Errata | Katana térmica | Alto-forno em “Quem quer criar desordem?” (Disasterpiece) | não perdível |
| Satori | Katana | Veículo aéreo de Saburo, telhado do Konpeki, “O roubo” (The Heist) | perdível; Herold vende |
| Bisturi (Scalpel) | Katana | Recompensa de “Vamos virar japonês” (Big in Japan) | não perdível |
| Nehan | Faca | Corpo de Saburo em “O roubo” (The Heist) | perdível |
| Caça-cabeças (Headhunter) | Faca de arremesso | Vendedor corpo a corpo de West Wind Estate | não perdível |
| Presa-azul (Blue Fang) | Faca de arremesso | Vendedor corpo a corpo de Planícies de Jackson | não perdível |
| Martelo da Sasquatch (Sasquatch's Hammer) | Martelo | Sasquatch em “Chópis cêntis” (I Walk the Line) | não perdível |
| Taco de baseball banhado a ouro (Gold-Plated Baseball Bat) | Taco | Piscina do Denny em “Second Conflict” | perdível |
| Lei de Murphy (Murphy's Law) | Contundente de uma mão | Rota da Songbird: Albert Murphy em “Vai dar merda” (Firestarter) | Phantom Liberty; escolha |
| Aparição (Apparition) | Pistola tecnológica | “Homem primata” (War Pigs): Frank Nostra a solta; só com o passado Corporativo | só passado Corporativo; Herold vende |
| Caos (Chaos) | Pistola tecnológica | “Una chamba pro Dex” (The Pickup): Royce a solta se for neutralizado | perdível; Herold vende |
| Morte e juros (Death and Taxes) | Pistola de potência | “Mulher de fases” (Ex-Factor): escritório de Maiko, no Clouds | perdível; Herold vende |
| Lexington x-MOD2 | Pistola de potência | “Tiro ao álvaro” (Shoot To Thrill): prêmio de primeiro lugar no concurso de tiro de Robert Wilson | perdível |
| Lizzie | Pistola tecnológica | “Boneca cibernética” (Automatic Love): sala privada do Lizzie’s Bar | perdível; Herold vende |
| Plano B (Plan B) | Pistola de potência | Corpo de Dexter DeShawn no Lixão municipal, depois do ato 1 | não perdível; Herold vende |
| Serafim (Seraph) | Pistola de potência | “Deus abençoe esta bagunça” (God Bless This Mess): chega ao estoque depois dos serviços de Sebastian “Padre” Ibarra | não perdível |
| Capanga (Skippy) | Pistola inteligente | Ao lado de um corpo num beco de Vista del Rey, em Heywood, depois de “Da lama ao caos” (Playing for Time); missão “Capanga” (Machine Gun) | não perdível |
| Pane (Crash) | Revólver de potência | “Um certo alguém” (Following the River): River entrega | não perdível |
| Doom Doom | Revólver de potência | “Second Conflict” (Second Conflict): Dum Dum a solta | perdível; Herold vende |
| Coroação (Coronation) | Revólver tecnológico | “Repressão” (Clampdown): recompensa da missão de Wakako | depende de completar a missão |
| Separados, fracassaremos (Divided We Stand) | Fuzil de assalto inteligente | “Um lugar do caralho” (Stadium Love): superar a pontuação de Walker ou enfrentar a 6th Street | não perdível |
| Supercrítico (Hypercritical) | Fuzil de precisão de potência | Serviço “Armadilha na gaiola de concreto” (Concrete Cage Trap): Mike Pequeno entrega | durante o serviço |
| Moron Labe | Fuzil de assalto de potência | Especificação de criação: Anton Kolev, Atividade suspeita de crime organizado em West Wind Estate | não perdível |
| Mox | Escopeta de potência | “Pyramid Song” (Pyramid Song): Judy deixa a arma no apartamento dela | não perdível |
| Unicórnio Preto (Black Unicorn) | Katana | Esconderijo, como recompensa da GOG | recompensa da GOG |
| Faca de açougueiro (Butcher's Cleaver) | Faca | “Welcome to terreiro” (M'ap Tann Pèlen): açougue de Rolland | perdível; Herold vende |
| Palito de coquetel (Cocktail Stick) | Katana | “Boneca cibernética” (Automatic Love): camarim do Clouds | perdível; Herold vende |
| Pá de zelador (Caretaker's Spade) | Martelo | “Batendo na porta do céu” (Knockin' on Heaven's Door): selva da Torre Arasaka | perdível; volta após o final |
| Boca-de-algodão (Cottonmouth) | Contundente de uma mão | “Garota de aluguel” (The Space in Between): clínica do Dedos | perdível |
| Jinchu-maru | Katana | “Eu quero é botar meu bloco na rua” (Play It Safe): espólio de Sandayu Oda | perdível; Herold vende |
| Aguilhão (Stinger) | Faca de arremesso | “Vida passageira” (I'll Fly Away): Mitch entrega | não perdível |
| Sininho (Tinker Bell) | Contundente de uma mão | “The Hunt” (The Hunt): sala de controle da Fazenda Edgewood | perdível; Herold vende |
| Tsumetogi | Katana | “Teto de vidro” (Pisces): cobertura de Hiromi Sato, no Megaprédio H8 | perdível; Herold vende |
| Sir John Phallustiff | Contundente de uma mão | “Vênus de peles” (Venus in Furs): Meredith Stout deixa na cama | perdível; Herold vende |
| GBA 9000 (BFC 9000) | Contundente de uma mão | VA caído em Rancho Coronado, perto do Mirante da represa | perdível; Herold vende |
| Pária (Pariah) | Pistola tecnológica | “Não olhe pra trás” (The Killing Moon): Reed a solta se você o enfrentar | Phantom Liberty; escolha |
| Cremadora (Scorch) | Pistola tecnológica | Esconderijo, como recompensa da GOG (GWENT e Phantom Liberty) | Phantom Liberty; recompensa da GOG |
| Catahoula | Pistola tecnológica | Cargas aéreas repetíveis de Dogtown, em nível alto (quinta da série, depois da Chinook) | Phantom Liberty; não perdível |
| Ambição (Ambition) | Pistola tecnológica | “Recomeçar” (Go Your Own Way): presente de Hasan Demir, se você o salvou | Phantom Liberty; escolha |
| Guepardo (Cheetah) | Pistola de potência | “A vida é desafio” (No Easy Way Out): Angelica Whelan a solta se for neutralizada | Phantom Liberty; escolha |
| Anti-crime (Crimestopper) | Pistola inteligente | Serviço “O coração mais pesado” (Heaviest of Hearts): maleta da sala VIP 06 do Heavy Hearts | Phantom Liberty; Herold vende |
| Ogou | Pistola inteligente | Serviço “Tratamento dos sintomas” (Treating Symptoms): robô de elite do final | Phantom Liberty; não perdível |
| Riskit | Pistola de potência | “Erva venenosa” (Shot by Both Sides): Bree Whitney a solta se neutralizada; se sobreviver, deixa a arma por perto | Phantom Liberty; conforme o desfecho |
| Rook | Pistola de potência | Esconderijo do Slider, sob a Agulha, código 941229 (“Presente de um Beija-Flor” — Voodoo Treasure) | Phantom Liberty; não perdível |
| Kappa x-MOD2 | Pistola inteligente | Restaurante abandonado ao sul de Tranquil Terrace, depois de “O espião e o “jeitinho”” (Spy in the Jungle); a passagem exige Corpo | Phantom Liberty; não perdível |
| Águia de aço (Bald Eagle) | Revólver de potência | “Vai dar merda” (Firestarter): corpo de Kurt Hansen, com qualquer lado | Phantom Liberty; Herold vende |
| Gris-Gris | Revólver tecnológico | Esconderijo do Slider, sala fechada; a chave sai do serviço “Tratamento dos sintomas” (Treating Symptoms) | Phantom Liberty; não perdível |
| Rosco | Revólver de potência | Serviço “Aguardando Dodger” (Waiting for Dodger): Dodger o solta | Phantom Liberty; não perdível |
| Laika | Revólver tecnológico | Carga aérea única na piscina do motel Los Osos, em Dogtown | Phantom Liberty; Herold vende |
| Taigan | Revólver de potência | Carga aérea única na torre mais ao norte do restaurante Capitán Caliente, em Dogtown | Phantom Liberty; Herold vende |
| NDI Osprey (Nokota Osprey) | Fuzil de alta precisão de potência | “Apostas & Certezas” (Birds with Broken Wings): arsenal do refúgio de Alex | Phantom Liberty; Herold vende |
| Falcão (Hawk) | Fuzil de assalto de potência | “Estado violência” (Lucretia My Reflection): Rosalind Myers a deixa | Phantom Liberty; não perdível |
| Yasha | Fuzil de alta precisão inteligente | Herold Lowe vende, no estádio da EBM Petrochem, depois de “Boas-vindas ao Paraíso” (Welcome to Paradise) | Phantom Liberty; Herold vende |
| Foxhound | Fuzil de alta precisão tecnológico | Cargas aéreas repetíveis de Dogtown, em nível alto (última da série de seis) | Phantom Liberty; não perdível |
| Chinook | Fuzil de assalto de potência | Cargas aéreas repetíveis de Dogtown, em nível alto (quarta da série, depois da AmStaff) | Phantom Liberty; não perdível |
| Pit Bull | Fuzil de assalto de potência | Cargas aéreas repetíveis de Dogtown, em nível alto (segunda da série, depois da Chesapeake) | Phantom Liberty; não perdível |
| Achilles x-MOD2 | Fuzil de precisão tecnológico | Quarto secreto ao lado de um quebra-mar em ruínas, em frente ao Black Sapphire | Phantom Liberty; não perdível |
| Kyubi x-MOD2 | Fuzil de assalto de potência | No fundo de um fosso com água, em frente ao terminal de dados do Golden Pacific | Phantom Liberty; não perdível |
| Umbra x-MOD2 | Fuzil de assalto de potência | Hotel Wild Blue, em Terra Cognita, 24 horas depois da primeira carga aérea de “Estado violência” (Lucretia My Reflection) | Phantom Liberty; não perdível |
| AmStaff (Amstaff) | Escopeta de potência | Cargas aéreas repetíveis de Dogtown, em nível alto (terceira da série, depois da Pit Bull) | Phantom Liberty; não perdível |
| Alabai | Escopeta de potência | Carga aérea única em frente ao Brave Atlas, depois da primeira carga | Phantom Liberty; Herold vende |
| Pozhar x-MOD2 | Escopeta de potência | Quarto secreto de um prédio em ruínas ao lado da rua Elizabeth Kress; a porta só abre de 1:00 às 5:00 | Phantom Liberty; não perdível |
| Cão Selvagem (Wild Dog) | Metralhadora leve de potência | “Vai dar merda” (Firestarter): corpo de Kurt Hansen, com qualquer lado | Phantom Liberty; Herold vende |
| Guilhotina x-MOD2 (Guillotine x-MOD2) | Submetralhadora de potência | Casa de contêiner de Longshore Stacks; exige 10 de Corpo ou de Habilidade técnica, ou quebre a janela | Phantom Liberty; não perdível |
| MA70 HB x-MOD2 | Metralhadora leve de potência | Valgus acidentado ao lado do Centro de Spa e Bem-estar Luxor High; exige 10 de Corpo | Phantom Liberty; não perdível |
| Erebus | Submetralhadora de potência | Especificação em “Phantom self” (Somewhat Damaged), setor 2 do Cynosure; fabricada após “Que país é esse?” (This Corrosion) | Phantom Liberty; caminho de Reed |
| Dente de sabre (Fang) | Faca de arremesso | “Vai dar merda” (Firestarter): Kurt Hansen a solta, se você ajudar Reed | Phantom Liberty; escolha |
| Pé de cabra (Crowbar) | Contundente de uma mão | “Phantom self” (Somewhat Damaged): caixa atrás de uma porta com teste de Corpo | Phantom Liberty; caminho de Reed |
| Agaou | Machado de arremesso | Atividade criminosa intensificada dos Garotos Vodus: Ayo Zarin a solta | Phantom Liberty; durante a atividade |
| Volkodav | Facão | Serviço “Aguardando Dodger” (Waiting for Dodger): delegacia abandonada de Pacifica | Phantom Liberty; Herold vende |
| Espanca-neném (Baby Boomer) | Taco | “Maluco beleza” (Dazed and Confused): Lina a deixa no balcão | Phantom Liberty; escolha |
| Gwynbleidd | Espada | Esconderijo, como recompensa da GOG (The Witcher 3 e Phantom Liberty) | Phantom Liberty; recompensa da GOG |
| Taco de baseball xMOD2 (Baseball Bat x-MOD2) | Taco | Num quebra-mar perto do Black Sapphire | Phantom Liberty; não perdível |
| Claw x-MOD2 | Machado de arremesso | No alto do clube Heavy Hearts | Phantom Liberty; não perdível |
| Laminomática x-MOD2 (Cut-o-Matic x-MOD2) | Espada serrilhada | Cravada na cabeça de um corpo entre o Explorador da CEE e Digimortal, em Terra Cognita | Phantom Liberty; não perdível |
| Boar Carver | Faca de arremesso | Mensagens de Ariadne, no apartamento de V (2.5) | não perdível |
| Sihil | Espada | Mensagens de Ariadne, no apartamento de V (2.5) | não perdível |

Sentinela (Overwatch) e Sua Majestade (Her Majesty) já vêm silenciadas: ativam Instinto assassino. Herold Lowe, em Dogtown, vende várias icônicas perdidas (Phantom Liberty).

## 10. Veículos

Velocidade medida em reta na versão 2.3, sem medir curva. Dirigibilidade é relato de jogadores e varia; opiniões anteriores à 2.0 sobre Javelina e Coyote não valem mais sem teste.

| Veículo | Final (mph) | Dirigibilidade relatada | Obtenção |
|---|---|---|---|
| Yaiba ARV-Q340 "Semimaru" | 210 | rápido e de reação direta; bom para derrapar | Atualização 2.3; missão “Máquina” (Motorbreath), depois de “The Hunt” e “Velozes e furiosos” (The Beast in Me) |
| Rayfield Caliburn | 210 | maior final e aceleração; freios criticados por parte dos jogadores | Compra na Autofixer por €$135.000, com 50 de credibilidade; versões grátis em Rayfield Caliburn "Murkmobile" e "Mordred" |
| Rayfield Aerondight "Guinevere" | 191 | direção e freios elogiados; costuma ser vista como mais controlável que o Caliburn | Compra |
| Quadra Type-66 "Javelina" | 196 | preferida antiga; parte dos jogadores relata piora no asfalto após a 2.0 | Compra; forte em terra |
| Mizutani Shion "Coyote" | 187 | mesma ressalva da Javelina após a 2.0 | Compra; forte em terra |
| Herrera Outlaw / Weiler | 183 | citado por várias fontes como o melhor controle na cidade | Compra; Weiler na missão “Baby Let Me Take You” |
| Mizutani Shion MZ2 | 175 | direção elogiada por uma fonte; barato | Compra |
| Quadra Turbo-R V-Tech | 173 | sem relato nas fontes consultadas | Missão “Sexo em quatro rodas” (Sex on Wheels), liberada depois do serviço “Trabalho da vida” (Life's Work) |
| Quadra Type-66 640 TS | 158 | sem relato nas fontes consultadas | Compra |
| Porsche 911 Turbo (930) | 155 | comportamento previsível, final menor | Grátis em “Chippin' In” |
| Mizutani Shion "Bonewrecker" | — | nômade de tração integral, 464 cv, com CrystalDome; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Amigo estou aqui” (With a Little Help from My Friends), só se você avisar o Saul sobre o plano da Panam |
| Thorton Galena GA40xt "Rattler" | — | nômade de tração integral, 294 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Banditismo por uma questão de classe” (These Boots Are Made for Walkin'), só com o passado nômade |
| Delamain no. 21 | — | Villefort Cortes com IA a bordo, 333 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Vou de táxi: reanimação” (Don't Lose Your Mind), com qualquer um dos três desfechos |
| Quadra Type-66 "Hoon" | — | tração integral, 845 cv, CrystalDome e duas metralhadoras; a traseira derrapa com facilidade; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Eu amo o meu carro” (I'm in Love with My Car), num galpão no nordeste da Zona Norte, depois de “Da lama ao caos” (Playing for Time) |
| Thorton Colby CX410 "Gran Butte" | 102 | picape de 235 cv; velocidade máxima da wiki | Grátis em “Vestida para matar” (Dressed to Kill), no set de filmagem do deserto perto de Rocky Ridge |
| Rayfield Caliburn "Murkmobile" | 209 | mesmas especificações do Caliburn (1.660 cv); não aceita CrystalCoat | Grátis em “Homem das trevas volta de uma vez por todas” (Murk Man Returns Again Once More Forever), depois de “Encruzilhada” (Ghost Town) e com 40 de credibilidade |
| Villefort Alvarado "Vato" | — | limusine de 407 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Recompensa opcional de “Pé na porta, soco na cara” (Beat on the Brat: The Glen), ao vencer o César no Glen |
| Thorton Mackinaw "Demiurge" | — | caminhão monstro de 1.022 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Segredo da Planície da Biotechnica, nas Terras Baldias (atualização 2.0) |
| Quadra Type-66 "BULITT" | — | tração traseira, 555 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “’Celera, ’celera muito” (Gas Gas Gas), ao terminar os cinco serviços do Dino Dinovic no Centro da cidade |
| Thorton Mackinaw "Saguaro" | — | picape nômade de tração integral, 560 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Todos os grãos de areia” (Every Grain of Sand), ao terminar os nove serviços da Dakota Smith nas Terras Baldias |
| Thorton Mackinaw "Beast" | — | picape de tração integral, 560 cv, vidro à prova de balas; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Velozes e furiosos” (The Beast in Me), se você seguir o Sampson para fora da corrida final |
| Quadra Type-66 "Cthulhu" | — | tração traseira, 666 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Velozes e furiosos” (The Beast in Me) se a Claire não matar o Sampson; senão, Autofixer por €$67.000 |
| Archer Quartz "Bandit" | — | tração traseira, 364 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Grátis em “Encruzilhada” (Ghost Town) se você recusar ajudar a Panam contra o Nash; senão, Autofixer por €$69.000 |
| Rayfield Caliburn "Mordred" | — | Caliburn de 1.660 cv blindado e com armas integradas; aceita CrystalCoat; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Atualização 2.3; grátis em “Nome aos bois” (Freedom), se você roubá-lo contra o pedido do Muamar |
| Quadra Sport R-7 "Sterling" | — | tração traseira, 537 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; grátis em “Décadence avec élégance” (Hi Ho Silver Lining), ao terminar todos os serviços do Sr. Hands |
| Quadra Sport R-7 "Charon" | — | tração traseira, 480 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; grátis em “Agora eu fiquei doce” (Moving Heat), de Ashlay, depois de “Vai dar merda” (Firestarter) |
| Makigai Tanishi T400 | — | picape de 230 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; grátis na principal “Estado violência” (Lucretia My Reflection), entregue pelo Sr. Hands |
| Porsche 911 Turbo Cabriolet (930) | 149 | conversível de 296 cv; velocidade máxima da wiki | Atualização 2.1; comprado na Autofixer por €$73.000 (credibilidade 26), o que abre “Desejo possante” (Shape of a Pony) para recuperá-lo |
| Quadra Sport R-7 "Vigilante" | — | protótipo de tração traseira, 723 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; Autofixer por €$86.000, ou grátis para quem reservou a expansão |
| Archer Hella EC-D i360 (V's) | 102 | sedã de tração dianteira, 225 cv; carro inicial de V; velocidade máxima da wiki | Carro inicial de V; no ato 2, “Natureza humana” (Human Nature) e “Vou de táxi” (Tune Up) o devolvem consertado |
| Thorton Colby BARGHEST | 101 | 280 cv, blindado, com CrystalDome; velocidade máxima da wiki | Phantom Liberty; liberado na Autofixer (€$29.000) ao completar 1 contrato de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Makigai Tanishi "Kuma" | — | 275 cv, 4×4 para cruzar rios; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$35.000) ao completar 2 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Villefort Deleon "Vindicator" | — | 456 cv, V410-S customizado; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$36.000) ao completar 3 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Mizutani Hozuki "Hoseki" | — | 362 cv, MH2 customizado; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$37.000) ao completar 4 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Villefort Alvarado V4FH 570 Herman | — | 407 cv, perua familiar; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$39.000) ao completar 5 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Thorton Merrimac "Warlock" | 121 | 633 cv; velocidade máxima da wiki | Phantom Liberty; liberado na Autofixer (€$43.000) ao completar 6 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Thorton Colby "Vulture" | 148 | 369 cv, metralhadora e lança-mísseis; velocidade máxima da wiki | Phantom Liberty; liberado na Autofixer (€$56.000) ao completar 7 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Thorton Galena "Locust" | — | 365 cv, metralhadora e lança-mísseis; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$60.000) ao completar 8 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Mizutani Shion "Samum" | — | 464 cv, metralhadora e lança-mísseis; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$87.000) ao completar 9 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Archer Quartz "Sidewinder" | — | 520 cv, metralhadora e lança-mísseis; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$90.000) ao completar 10 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Mahir Supron "Trailbruiser" | — | 349 cv, blindagem de 360 graus, metralhadora e lança-mísseis; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$94.000) ao completar 11 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Quadra Type-66 "Wingate" | 185 | 1000 cv, tração integral, CrystalDome e metralhadoras; velocidade máxima da wiki | Phantom Liberty; liberado na Autofixer (€$99.000) ao completar 12 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Quadra Sport R-7 "Chiaroscuro" | — | 723 cv; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$81.000) ao completar 13 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |
| Herrera Riptide "Terrier" | — | 789 cv, edição limitada; velocidade máxima não informada nas fontes consultadas (0 = desconhecida) | Phantom Liberty; liberado na Autofixer (€$108.000) ao completar 14 contratos de veículo “O puxa carro” (Just Another Story) do Muamar Reyes |

| Moto | Potência (cv) | Preço | Obtenção |
|---|---|---|---|
| Yaiba Kusanagi CT-3X | 183 | 66000 | Autofixer |
| Yaiba ASM-R250 Muramasa | 187 | 95000 | Compra na loja Nitro, durante a missão “Vital e sua moto” (Nitro (Youth Energy)); atualização 2.3 |
| ARCH Nazaré | 170 | 71000 | Autofixer |
| ARCH Nazaré "Racer" | 170 | 74000 | Autofixer |
| ARCH Nazaré "Itsumade" | 170 | grátis | Missão “Homem na estrada” (The Highwayman): garagem ao lado da All Foods, em Northside, código 0214 |
| ARCH do Jackie | 170 | grátis | Mamá Welles entrega a chave em “Amigo é coisa pra se guardar” (Heroes); já vem no início pela opção Phantom Liberty |
| Brennan Apollo 650-S | 99 | 36000 | Autofixer |
| Brennan Apollo | 94 | 30000 | Autofixer; feita para terra |
| Apollo do Scorpion | 94 | grátis | Presente da Panam ao fim da missão “Peguem o pombo!” (Life During Wartime) |
| Jackie's Tuned ARCH | 185 | grátis | Só com V nômade: sugerir a troca do escapamento ao Jackie em “Una chamba pro Dex” (The Pickup), com 7 de Habilidade técnica; a chave vem em “Amigo é coisa pra se guardar” (Heroes) |
| Malina-mobile | 170 | grátis | Phantom Liberty; grátis em “Maluco beleza” (Dazed and Confused), se a Lina Malina convencer o Tool de que é irmã dele |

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

- Engineer 30 na progressão de habilidades dá 15 de capacidade de cibernética de graça; a Gamestegy trata isso como quase obrigatório em todo build.
- Habilidade Técnica sustenta a capacidade: All Things Cyber, Renaissance Punk, License to Chrome e Edgerunner aparecem em quase todos os builds de Gamestegy e G2A.
- Pontos de vantagem podem ser redistribuídos fora de combate; atributos são bem mais restritos, então decida a distribuição de atributos com cuidado.
- Sem Phantom Liberty, use a distribuição de nível 50 de cada build (o teto do jogo base); sem Relic o build continua funcionando.
- A 2.5 adicionou o ramo Double Trouble (duas pistolas ou revólveres de potência) sem rebalancear o resto da árvore, segundo a G2A; builds antigos seguem válidos.
- Visite os ripperdocs a cada 10 níveis: o estoque é renovado com cibernética de nível maior; no nível 10 já dá para comprar o sistema operacional.
- Sobrevivência de referência no nível 60 (Gamestegy): 800+ de armadura, NeoFiber e Spring Joints no mínimo, Countershell como terceira peça e Dorph-head com Can't Touch This para mitigação fácil.
- Burn This City, Heat Shield e Pyromania juntos chegam a 50–90% de chance de mitigação jogando granadas em si mesmo.
- Driver Update dá o terceiro atributo bônus das cibernéticas e Chipware Connoisseur permite rolar de novo; priorize força de mitigação, RAM por abate, recarga de item de cura e dano de hack.
- Trilha-rede: o Overclock troca vida por RAM; Adrenaline Rush, Blood Pump, Biomonitor, Heal-On-Kill e Health Freak seguram a vida enquanto ele está ativo.
- No ciberdeque, a ordem dos hacks no scanner segue os slots de baixo para cima na coluna da direita e depois na da esquerda; planeje a ordem ao instalar.
- Matar com um hack encoberto seguido de Synapse Burnout não inicia o rastreio; Encryption ajuda a adiar a entrada em combate.
- Memory Wipe no nível 4 já resolve quase tudo; o nível 5 custa muita RAM e é situacional.
- Começo de jogo em qualquer build: arranje uma boa arma (a Dying Night é barata e forte), use granadas para atordoar grupos e faça abates furtivos antes de cada luta.
- Optical Camo com Emergency Cloaking (Relic) tira V do combate para recomeçar a abordagem furtiva.
- Com o lança-projéteis, mire no chão ou na parede perto do inimigo: a explosão costuma matar mesmo sem acerto direto.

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

- **Interface:** Build planner = Planejador de build; attribute points = pontos de atributo; perk points = pontos de vantagem; relic points = pontos do Relic; Level = Nível; Requires = Requer; Buy = Comprar; Refund = Reembolsar; Reset = Redefinir; Share build = Compartilhar build.
- **Atributos:** Body = Corpo; Reflexes = Reflexos; Intelligence = Inteligência; Technical Ability = Habilidade técnica; Cool = Moral; Relic = Relic.
- **Armas:** Pistols, Handguns = pistolas; Precision Rifles = fuzis de precisão; Sniper Rifles = fuzis de alta precisão; Assault Rifles = fuzis de assalto; Submachine Guns = submetralhadoras; Shotguns = escopetas; Light Machine Guns = metralhadoras leves; Heavy Machine Guns = metralhadoras pesadas; Blunt Weapons = armas contundentes; Blades = lâminas; Throwable Weapons = armas de arremesso; Tech weapons = armas tecnológicas; Smart weapons = armas inteligentes; Dual wield = empunhadura dupla; Power weapons = armas de potência; Iconic weapon = arma icônica.
- **Cibernética:** Cyberware = cibernética; Cyberware Capacity = capacidade de cibernética; stat modifier = modificador de atributo; Ripperdoc = medicânico; Operating System = sistema operacional; Skeleton = esqueleto; Integumentary System = pele; Hands = mãos; Arm cyberware = cibernéticas de braços; Combat Gadget = acessório de combate; Cyberdeck = ciberdeque; Berserk = Frenesi; Sandevistan = Sandevistan; Kerenzikov = Kerenzikov; Blood Pump = Bomba de sangue; Optical Camo = Camuflagem óptica; Cellular Adapter = adaptador celular; Mantis Blades = lâminas louva-a-deus; Gorilla Arms = braços de gorila; Projectile Launch System = sistema lança-projéteis; Monowire = monofio; Frontal Cortex = córtex frontal; Face = rosto; Nervous System = sistema nervoso; Circulatory System = sistema circulatório; Legs = pernas.
- **Hacks:** Netrunner = trilha-rede; Quickhack = hack rápido; Combat quickhack = hack rápido de combate; Control quickhack = hack rápido de controle; Covert quickhack = hack rápido discreto; Distract Enemies = Distrair inimigos; Vehicle quickhack = hack rápido de veículo; quickhack queue = hacks rápidos sequenciais; Access Point = ponto de acesso; Max RAM = máximo de RAM; RAM recovery rate = taxa de recuperação de RAM; traceability = rastreabilidade; trace progress = progresso de rastreamento; target lock = travamento no alvo; Overclock = Turbinagem.
- **Combate:** Stamina = vigor; Health Item = ampliador de vida; Health Regen = regeneração de vida; Mitigation Chance = chance de mitigação; Mitigation Strength = força de mitigação; Armor penetration = penetração de armadura; Crit Chance = chance de crítico; Crit Damage = dano de acerto crítico; Headshot = tiro na cabeça; Weak spot = ponto fraco; Vulnerability = vulnerabilidade; Takedown = abate; Neutralize = neutralizar; Finisher = finalizador; Quick Melee Attack = ataque corpo a corpo rápido; Strong Attack = ataque forte; Leap Attack = ataque de salto; Counterattack = contra-ataque; Defensive Attack = ataque defensivo; Hip-fire = atirar sem mirar; Reload speed = velocidade de recarga; Fire rate = cadência de tiro; Recoil = recuo; Bullet spread = dispersão de balas; Effective range = alcance efetivo; Heywood Hurricane = Furacão Heywood; Bolt shot = disparo de Raio; Fury = Fúria; Obliterate = Obliteração; Grenades (Flash, Smoke, Recon) = granadas (luz, fumaça, reconhecimento); Crafting components = componentes de criação.
- **Estados e movimento:** Bleeding = sangramento; Poison = veneno; Stun = atordoamento; Blinding = ofuscamento; Knockdown = derrubada; Stagger = desnorteio; Dismemberment = desmembramento; EMP = PEM; Damage over time = dano contínuo; Electrical damage = dano elétrico; Dash = Avanço; Dodge = esquiva; Slide = deslizada; Vault = salto; Crouch-sprint = correr agachado; Midair = no ar; Cooldown = recarga; Duration = duração.
- **Hacks rápidos:** Overheat = Superaquecer; Short Circuit = Curto-circuito; Contagion = Contágio; Synapse Burnout = Esgotamento de sinapse; Reboot Optics = Reiniciar ópticas; Cyberware Malfunction = Erro de cibernética; Cripple Movement = Prejudicar movimento; Weapon Glitch = Travar arma; Ping = Ping; Bait = Isca; Request Backup = Pedir reforços (tradução livre); Memory Wipe = Memória formatada; Sonic Shock = Choque sônico; Cyberpsychosis = Ciberpsicose; Suicide = Suicida; System Collapse = Colapso de sistema; Detonate Grenade = Detonar granada; Blackwall Gateway = Portal da barreira negra; Blackwall = barreira negra.
- **Missões citadas nas rotas:** Riders on the Storm = Colhendo tempestades; You Know My Name = Pense e Dance; New Boss, New Rules = Novo chefe, novas regras; Beat on the Brat: Arroyo = Pé na porta, soco na cara; Get It Together = Agora só falta você; Heroes = Amigo é coisa pra se guardar; Knockin' on Heaven's Door = Batendo na porta do céu; The Heist = O roubo; The Gun = Tiro ao alvo; Play It Safe = Eu quero é botar meu bloco na rua; We Gotta Live Together = Antes da chuva chegar; Shot by Both Sides = Erva venenosa; Run This Town = O último julgamento; Losing My Religion = Sacro profano; Spy in the Jungle = O espião e o “jeitinho”; Roads to Redemption = Jornada da redenção; Just Say No = Só dizer não; Balls to the Wall = Entrei de gaiato no navio; For Whom the Bell Tolls = Bota pra fudê; Modern Labor Market = Mercado de trabalho moderno; The Man Who Killed Jason Foreman = Caubói fora da lei; Disasterpiece = Quem quer criar desordem?; Big in Japan = Vamos virar japonês; I Walk the Line = Chópis cêntis; Firestarter = Vai dar merda; Chippin' In = Chippin' In; A Like Supreme = A Like Supreme; Second Conflict = Second Conflict.
