# Base de conhecimento — builds de Cyberpunk 2077

> Jogo na versão 2.51 com Phantom Liberty. Pesquisa de 2026-12-25. 193 vantagens, 61 builds de fontes diferentes (31 decodificadas de links do planejador oficial, todas sem violar a árvore), 143 URLs em `bibliografia.md`.
> Arquivo gerado. Não edite aqui: altere `fontes/` e rode `python3 conhecimento/gerar.py`. O processo está em `metodo.md`.

## 1. Instruções para o agente

**Entrada.** Leia `data/perfil.json`:

| Campo | Significado |
|---|---|
| `perfil.nivel`, `perfil.credibilidade` | 1 a 60, 1 a 50 |
| `perfil.atributos` | valor atual dos 5 atributos (3 a 20) |
| `perfil.pontosAtributo`, `pontosVantagem`, `pontosRelic` | pontos disponíveis para gastar |
| `perfil.capacidade` | capacidade cibernética máxima; `null` = desconhecida |
| `perfil.reset` | `available`, `used` ou `unknown` |
| `estilo` | uma das chaves da seção 5 |
| `concluidos` | passos que o jogador já marcou como feitos |

**Procedimento**

1. Confira se falta dado obrigatório: nível, cinco atributos, pontos e estilo. Se faltar, peça só o que falta.
2. Trate os atributos atuais como piso. Com `reset` igual a `used` ou `unknown`, nunca proponha reduzir um atributo. Vantagens podem ser redistribuídas.
3. Distribua os pontos de atributo pelos marcos do estilo, na ordem listada, pulando os já atingidos.
4. Com os atributos resultantes, ordene as vantagens pela fórmula da seção 4 até acabar os pontos. Confira cada pré-requisito na seção 6.
5. Gaste os pontos Relic na ordem do estilo. Marcos do Relic custam 3 de uma vez.
6. Monte a cibernética pela lista de prioridade até a capacidade informada. Sem capacidade informada, estime pela seção 2 e avise que é estimativa.
7. Indique armas checando disponibilidade: perdível, escolha de missão, final específico ou Phantom Liberty.
8. Entregue: atributos, vantagens em ordem com rank, Relic, cibernética com soma de custo, armas com rota, hacks em fila, ciclo de combate e o que depende de confirmação no jogo.

**Regras**

- Só cite vantagens, itens e custos que estejam neste arquivo. Se não estiver, diga que não está na base.
- Use o nome em pt-BR das vantagens (oficial, do planejador da CD PROJEKT RED). Armas, cibernéticas e hacks estão em inglês porque o nome em pt-BR não foi confirmado; não traduza por conta própria.
- Cada nó só abre quando o anterior está no **último rank**. Nunca liste um filho antes disso.
- Explique o motivo de cada escolha em uma linha e informe a adoção entre as fontes quando ela for menor que 70%.
- Quando as fontes divergirem, mostre as opções e o que cada uma troca. Não apresente gosto como fato.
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
| Tudo cibernético 2/2 | −20% no custo de Esqueleto e Tegumentar | A |
| Tier por nível | T1 1–9, T2 10–19, T3 20–29, T4 30–39, T5 40+ | B |

Três atributos em 20 custam 51 pontos; no nível 60 sobram 15 para os outros dois. Atributo parado entre faixas (10 a 14, 16 a 19) só rende o bônus passivo.

**Bônus por ponto de atributo (A):** Corpo +2 vida; Reflexos +0,5% chance crítica; Habilidade Técnica +2 armadura; Inteligência +1 RAM a cada 4; Moral +1,25% dano crítico.

**Habilidades (sobem com uso):** Atirador (Moral) +10% e +15% de dano na cabeça nos níveis 10 e 30; Trilha-rede +1 RAM nos níveis 10 e 30 e +40% de duração de Turbinagem no 50; Engenheiro +15 e +25 de armadura nos níveis 5 e 25 e capacidade nos 10 e 30; Shinobi e Solo reforçam mobilidade e corpo a corpo. Todas dão 1 ponto de vantagem nos níveis 15 e 35.

## 3. Fórmulas de combate

**Dano médio com crítico (C, sobre valores B):** `dano × (1 + chance crítica × dano crítico)`. Base: 5% de chance e +50% de dano. Exemplo: 40% de chance e +150% → ×1,60. Chance acima de 100% é desperdício; com crítico garantido (Nervos de tungstênio, pontos fracos, Camuflagem com Her Majesty), invista em dano crítico.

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
adoção(v, estilo)  = parcela das builds completas do estilo que usam v no último rank
                     (várias builds da mesma fonte valem 1 voto)
identidade(v)      = max(0, adoção no estilo − adoção média em todos os estilos)
nota(v)            = adoção + 0,1 × citações parciais (máx. 3) + 0,6 × identidade + 0,4 se fundação
nota × 0,5         se a vantagem é de uma classe de arma que o estilo não usa
estilo híbrido     soma parte da adoção do outro estilo (fantasma = +35% de precisão)
fundação           = Analgésico, Avanço, Tudo cibernético, Punk revitalizado

repita até acabar os pontos:
  para cada vantagem com atributo suficiente, monte o pacote = ela + pré-requisitos que faltam
  compre o pacote de maior nota média por ponto que caiba no orçamento
```

Visualizações e likes **não** entram na nota: favorecem vídeos antigos. Servem para escolher o que pesquisar.

## 5. Estilos

- `ghost`: Atirador fantasma — furtividade, longa distância e hacks
- `netrunner`: Trilha-rede — controle e dano por hacks rápidos
- `precision`: Atirador de precisão — fuzis de precisão, um tiro por alvo
- `tech`: Engenheiro Tech — tiros carregados que atravessam cobertura
- `gunslinger`: Pistoleiro — pistolas e revólveres, tiros na cabeça
- `ninja`: Ninja de lâminas — katana, mobilidade e tempo lento
- `assassin`: Assassino furtivo — facas de arremesso e abates sem alarme
- `brawler`: Brutamontes — punhos, armas contundentes e berserk
- `shotgun`: Tanque de escopeta — resistência e dano de perto
- `smart`: Armas inteligentes — mira automática com suporte de hacks
- `assault`: Assalto — fuzis e submetralhadoras em movimento
- `monowire`: Samurai da rede — monofio e hacks a curta distância

### Vantagens adotadas em quase todos os estilos

Analgésico (Painkiller) 100%; Escorregadio (Slippery) 100%; Tudo cibernético (All Things Cyber) 100%; Punk revitalizado (Renaissance Punk) 98%; Duro na queda (Comeback Kid) 97%; Avanço (Dash) 94%; Licença cromática (License to Chrome) 94%; Avanço aéreo (Air Dash) 93%; Atualização de driver (Driver Update) 93%; Garantia estendida (Extended Warranty) 91%; Edgerunner 90%; Vício em endorfina (Dorph-head) 90%; Constituição do cromo (Chrome Constitution) 88%; Vício em velocidade (Speed Junkie) 87%; Exército de uma pessoa só (Army of One) 87%; Acrobacia aérea (Aerial Acrobat) 84%; Sede de guerra (Glutton for War) 83%; Aberração da vida (Health Freak) 83%; Análise de vulnerabilidade (Vulnerability Analytics) 79%; Comigo ninguém pode (Can't Touch This) 78%; Aprendizado de IA (Machine Learning) 78%; Ciborgue (Cyborg) 77%; Descarga de adrenalina (Adrenaline Rush) 77%; Jamanta (Juggernaut) 77%; Parkour! 73%; Aerodinâmica (Aerodynamic) 73%; Memória muscular (Muscle Memory) 72%; Mente calma (Calm Mind) 71%; Multitarefa (Multitasker) 71%; Força irrefreável (Unstoppable Force) 71%.

### Atirador fantasma — `ghost`

Furtividade, longa distância e hacks. Sistema operacional: Ciberdeque. Dificuldade: média.
Evidência: 3 fontes com build completa e 0 parciais. Confiança média.

**Atributos no nível 60:** Corpo 6, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 20.
**Mediana das fontes:** Corpo 6, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 20.
**Marcos, em ordem:** Inteligência 9 → Moral 9 → Habilidade Técnica 9 → Inteligência 15 → Moral 15 → Inteligência 20 → Moral 20 → Habilidade Técnica 15 → Reflexos 9 → Habilidade Técnica 20 → Reflexos 15 → Corpo 6.

**Núcleo (adoção nas builds completas):** Daemon sangrento (Blood Daemon) 100%; Hack_raiz sequencial (Queue Hack_Root) 100%; Avanço shinobi (Shinobi Sprint) 100%; anti-CAI (ICEpick) 100%; Ciclo de resposta (Feedback Loop) 100%; Prioridade sequencial (Queue Prioritization) 100%; Reciclagem de dados (Data Recycler) 100%; Aceleração sequencial (Queue Acceleration) 100%; Avanço (Dash) 67%; Hack sequencial (Hack Queue) 100%; Especulação (Speculation) 100%; Punk revitalizado (Renaissance Punk) 100%; Sublimação (Sublimation) 100%; Pico de energia (Power Surge) 100%; De olho em tudo (Eye in the Sky) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Otimização (Optimization) 100%.

**Ordem de referência com 80 pontos:** De olho em tudo 1/1 → Hack sequencial 2/2 → Aceleração sequencial 3/3 → Hack_raiz sequencial 1/1 → Ciclo de resposta 1/1 → Prioridade sequencial 1/1 → Reciclagem de dados 1/1 → Otimização 1/1 → Exploração integrada 2/2 → anti-CAI 1/1 → Turbinagem 3/3 → Sublimação 1/1 → Daemon sangrento 1/1 → Especulação 1/1 → Pico de energia 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Ninjutsu 3/3 → Avanço shinobi 1/1 → Morte rasteira 1/1 → Foco 2/2 → Mira certeira 3/3 → Nervos de tungstênio 1/1 → Molezinha 1/1 → Matar ou morrer 1/1 → Disparo longo 1/1 → Mano a mano 1/1 → Perícia felina 1/1 → Escorregadio 1/1 → Avanço 2/2 → Pulso firme 1/1 → Sumiço 1/1 → Ponto cego 1/1 → Memória muscular 1/1 → Parkour! 1/1 → Instinto assassino 1/1 → Ordem de silêncio 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Tempo emprestado 1/1 → Vício em velocidade 1/1 → Constituição do cromo 1/1 → Vício em endorfina 1/1 → Atualização de driver 1/1 → Avanço aéreo 3/3 → Licença cromática 3/3 → Edgerunner 1/1 → Garantia estendida 1/1 → Duro na queda 1/1 → Criptografia 1/1 → Contra-hack 1/1 → Copiar e colar 1/1 → Hack automobilístico 1/1 → Subordinação 1/1 → Corrida contra a mente 1/1 → Sobrecarga de sistema 1/1 → Domínio sequencial 1/1 → Propagação de proximidade 1/1 → Respiração profunda 1/1 → Recarregue e repita 1/1 → Saque rápido 1/1.

**Fontes divergem sobre:** Exército de uma pessoa só 33%; Descarga de adrenalina 33%; Mente calma 33%; Jamanta 33%; Força irrefreável 33%; Multitarefa 33%; Comigo ninguém pode 33%; Acrobacia aérea 33%; Transfusão 33%; Primeiros socorros 33%.

**Relic, em ordem:** Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Tetratronic Rippler | Sistema operacional | 16 | 16 | mais RAM; +15% dano de arma em alvo sob hack que não seja de Combate |
| Kiroshi The Oracle Optics | Rosto | 10 | 26 | mostra inimigos atrás de cobertura |
| Optical Camo | Tegumentar | 16 | 42 | -90% de visibilidade por alguns segundos |
| Ex-Disk | Córtex frontal | 10 | 52 | +6 RAM e carregamento mais rápido |
| Reinforced Tendons | Pernas | 8 | 60 | pulo duplo |
| Biomonitor | Circulatório | 14 | 74 | cura automática com vida baixa |
| Camillo RAM Manager | Córtex frontal | 8 | 82 | recupera RAM quando fica baixa |
| Kerenzikov | Sistema nervoso | 12 | 94 | tempo lento ao mirar no avanço |
| Subdermal Armor | Tegumentar | 4 | 98 | armadura barata |
| Synaptic Accelerator | Sistema nervoso | 5 | 103 | tempo lento ao ser detectado |
| Reflex Tuner | Sistema nervoso | 5 | 108 | tempo lento com vida baixa |
| Electrifying Monowire | Braços | 8 | 116 | — |
| Ballistic Coprocessor | Mãos | 2 | 118 | melhora ricochete de armas Power |
| Heal-On-Kill | Circulatório | 10 | 128 | cura por abate |
| Bionic Joints | Esqueleto | 6 | 134 | armadura; preenche espaço barato |
| Titanium Bones | Esqueleto | 5 | 139 | carga; preenche espaço barato |
| Blood Pump | Circulatório | 15 | 154 | cura instantânea; ativa Descarga de adrenalina |
| Epimorphic Skeleton | Esqueleto | 32 | 186 | vida percentual |
| Defenzikov | Tegumentar | 16 | 202 | defesa após Kerenzikov |
| Microgenerator | Mãos | 9 | 211 | — |
| COX-2 Cybersomatic Optimizer* | Córtex frontal | 50 | 261 | hacks sempre críticos; -4 RAM |

**Armas:** Overwatch (fuzil de alta precisão power, silenciado); Her Majesty (pistola power silenciada); Rasetsu (fuzil de alta precisão tech); Breakthrough (fuzil de alta precisão tech); Ol' Reliable (revólver power com mira); Archangel (revólver power).
**Hacks:** Fila furtiva: Memory Wipe T4 → Reboot Optics T5 → Sonic Shock T5+ (desmaia o alvo sem rastreio; exige fila de 3). Fila de combate: Cyberware Malfunction → Short Circuit → Reboot Optics → Synapse Burnout (fila de 4, com o hack mais caro por último). Reconhecimento: Ping T3+ (revela rede e dispositivos).

**Ciclo de combate:** Reconhecer do alto com Ping → isolar com a fila furtiva → primeiro tiro silenciado na cabeça → mudar de posição agachado → Turbinagem só se detectado → Camuflagem para sair do combate.
**Ponto fraco:** Fraco depois de detectado, em chefes e em salas pequenas; vida baixa.
**Variações:** Sem os pontos para tudo: hacks primeiro (Int 20) mantém dano constante; Moral 20 primeiro favorece tiro único.

### Trilha-rede — `netrunner`

Controle e dano por hacks rápidos. Sistema operacional: Ciberdeque. Dificuldade: alta.
Evidência: 5 fontes com build completa e 4 parciais. Confiança alta.

**Atributos no nível 60:** Corpo 15, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 9; 2 pontos livres.
**Mediana das fontes:** Corpo 16, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 11.
**Marcos, em ordem:** Inteligência 9 → Habilidade Técnica 9 → Inteligência 15 → Inteligência 20 → Reflexos 9 → Corpo 15 → Habilidade Técnica 15 → Reflexos 15 → Habilidade Técnica 20 → Moral 9.

**Núcleo (adoção nas builds completas):** Domínio sequencial (Queue Mastery) 100%; Reciclagem de dados (Data Recycler) 100%; Hack sequencial (Hack Queue) 100%; Sublimação (Sublimation) 100%; Pico de energia (Power Surge) 100%; Otimização (Optimization) 100%; Turbinagem (Overclock) 100%; Exploração integrada (Embedded Exploit) 100%; Corrida contra a mente (Race Against Mind) 100%; Ciclo de resposta (Feedback Loop) 100%; Avanço (Dash) 100%; De olho em tudo (Eye in the Sky) 100%; Analgésico (Painkiller) 100%; Hack_raiz sequencial (Queue Hack_Root) 100%; anti-CAI (ICEpick) 100%; Prioridade sequencial (Queue Prioritization) 100%; Transbordamento (Spillover) 80%; Finalizador: eletrizante (Finisher: Live Wire) 96%.

**Ordem de referência com 80 pontos:** Otimização 1/1 → De olho em tudo 1/1 → Hack sequencial 2/2 → Reciclagem de dados 1/1 → Exploração integrada 2/2 → Turbinagem 3/3 → Sublimação 1/1 → Pico de energia 1/1 → Corrida contra a mente 1/1 → Ciclo de resposta 1/1 → Aceleração sequencial 3/3 → Domínio sequencial 1/1 → Analgésico 1/1 → Hack_raiz sequencial 1/1 → anti-CAI 1/1 → Prioridade sequencial 1/1 → Transbordamento 1/1 → Finalizador: eletrizante 1/1 → Especulação 1/1 → Tudo cibernético 2/2 → Propagação de proximidade 1/1 → Escorregadio 1/1 → Avanço 2/2 → Daemon sangrento 1/1 → Punk revitalizado 1/1 → Hack automobilístico 1/1 → Sobrecarga de sistema 1/1 → Sifão 1/1 → Avanço aéreo 3/3 → Comigo ninguém pode 1/1 → Licença cromática 3/3 → Garantia estendida 1/1 → Constituição do cromo 1/1 → Descarga de adrenalina 3/3 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Atualização de driver 1/1 → Acrobacia aérea 1/1 → Multitarefa 1/1 → Vício em endorfina 1/1 → Parkour! 1/1 → Edgerunner 1/1 → Criptografia 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Duro na queda 1/1 → Memória muscular 1/1 → Subordinação 1/1 → Trilha-oculto 1/1 → Cypher_AbateForçado 1/1 → Pulso firme 1/1 → Perícia em chips 1/1 → Jamanta 1/1 → Transfusão 1/1 → Primeiros socorros 1/1 → Ciborgue 1/1 → Super deslizada 1/1 → Aerodinâmica 1/1 → Perícia felina 1/1 → Contra-hack 1/1 → Copiar e colar 1/1 → Avanço doido 1/1 → Mente calma 1/1 → Força irrefreável 1/1 → Ambidestria 1/1.

**Fontes divergem sobre:** Sede de guerra 60%; Aberração da vida 60%; Memória muscular 56%; Pulso firme 56%; Perícia em chips 56%; Descarga de adrenalina 52%; Transfusão 52%; Primeiros socorros 52%; Ciborgue 52%; Recirculação 52%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Tetratronic Rippler | Sistema operacional | 16 | 16 | mais RAM; +15% dano de arma em alvo sob hack que não seja de Combate |
| Ex-Disk | Córtex frontal | 10 | 26 | +6 RAM e carregamento mais rápido |
| RAM Upgrade | Córtex frontal | 8 | 34 | aumenta recuperação de RAM |
| Kiroshi Sentry Optics | Rosto | 2 | 36 | opção barata |
| Camillo RAM Manager | Córtex frontal | 8 | 44 | recupera RAM quando fica baixa |
| Biomonitor | Circulatório | 14 | 58 | cura automática com vida baixa |
| Reinforced Tendons | Pernas | 8 | 66 | pulo duplo |
| Smart Link | Mãos | 4 | 70 | obrigatório para armas inteligentes |
| Subdermal Armor | Tegumentar | 4 | 74 | armadura barata |
| Cogito Lattice | Tegumentar | 10 | 84 | armadura com RAM baixa |
| Feen-X | Esqueleto | 13 | 97 | recuperação de RAM de emergência |
| Electrifying Monowire | Braços | 8 | 105 | — |
| Heal-On-Kill | Circulatório | 10 | 115 | cura por abate |
| NeoFiber | Sistema nervoso | 14 | 129 | chance e força de mitigação |
| Reflex Tuner | Sistema nervoso | 5 | 134 | tempo lento com vida baixa |
| Countershell | Tegumentar | 10 | 144 | +50% chance de mitigação após golpe forte |
| Titanium Bones | Esqueleto | 5 | 149 | carga; preenche espaço barato |
| Synaptic Accelerator | Sistema nervoso | 5 | 154 | tempo lento ao ser detectado |
| Blood Pump | Circulatório | 15 | 169 | cura instantânea; ativa Descarga de adrenalina |
| RAM Recoup | Esqueleto | 11 | 180 | — |
| COX-2 Cybersomatic Optimizer* | Córtex frontal | 50 | 230 | hacks sempre críticos; -4 RAM |

**Armas:** Prototype: Shingen Mark V (submetralhadora smart); Fenrir (submetralhadora power incendiária); Yinglong (submetralhadora smart com pem); Genjiroh (pistola smart).
**Hacks:** Alvo único: Cyberware Malfunction → Short Circuit → Synapse Burnout (Malfunction acumula e multiplica o resto). Grupo: Contagion → Overheat (veneno se espalha e explode com fogo). Chefe: Cyberware Malfunction → 3x Contagion, depois Malfunction → 3x Synapse Burnout (exige Domínio sequencial).

**Ciclo de combate:** Marcar por câmera → Controle primeiro, Combate depois → Turbinagem com RAM baixa → encerrar a fila com o hack mais caro.
**Ponto fraco:** Início lento; gasta vida em Turbinagem; depende de RAM.
**Variações:** Paraline no lugar do Rippler se usar Monofio e armas inteligentes; Netdriver para hackear por câmeras.

### Atirador de precisão — `precision`

Fuzis de precisão, um tiro por alvo. Sistema operacional: Sandevistan. Dificuldade: média.
Evidência: 2 fontes com build completa e 1 parciais. Confiança baixa.

**Atributos no nível 60:** Corpo 15, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 18, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos, em ordem:** Moral 9 → Habilidade Técnica 9 → Moral 15 → Reflexos 9 → Moral 20 → Habilidade Técnica 15 → Corpo 15 → Habilidade Técnica 20 → Reflexos 15 → Reflexos 20.

**Núcleo (adoção nas builds completas):** Respiração profunda (Deep Breath) 100%; Morte à distância (California Reaper) 100%; Nervos de tungstênio (Nerves of Tungsten-Steel) 100%; Disparo longo (Long Shot) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Sobras de demolição (Demolitions Surplus) 100%; Vai com tudo (Coming in Hot) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Recarregue e repita (Rinse and Reload) 100%; Saque rápido (Quick Draw) 100%; Molezinha (No Sweat) 100%; Matar ou morrer (High Noon) 100%; Mano a mano (Head to Head) 100%; Avanço doido (Mad Dash) 100%.

**Ordem de referência com 80 pontos:** Foco 2/2 → Mira certeira 3/3 → Morte à distância 1/1 → Nervos de tungstênio 1/1 → Disparo longo 1/1 → Mano a mano 1/1 → Respiração profunda 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Recarregue e repita 1/1 → Saque rápido 1/1 → Molezinha 1/1 → Matar ou morrer 1/1 → Escorregadio 1/1 → Avanço 2/2 → Avanço doido 1/1 → Super deslizada 1/1 → Pulso firme 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Sobras de demolição 1/1 → Vai com tudo 1/1 → Médico de campo 1/1 → Piromania 3/3 → Transfusão 1/1 → Primeiros socorros 1/1 → Tempo emprestado 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Parkour! 1/1 → Descarga de adrenalina 3/3 → Força irrefreável 1/1 → Jamanta 1/1 → Comigo ninguém pode 1/1 → Licença cromática 3/3 → Ambidestria 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Avanço aéreo 3/3 → Aerodinâmica 1/1 → Acrobacia aérea 1/1 → Vício em endorfina 1/1 → Edgerunner 1/1 → Garantia estendida 1/1 → Atualização de driver 1/1 → Duro na queda 1/1 → Promoção-relâmpago 1/1 → Rojão! 1/1 → Perícia felina 1/1 → Alvo pequeno 1/1 → Acobertado 1/1 → Ponto cego 1/1 → Instinto assassino 1/1 → Fuga rápida 1/1 → Ordem de silêncio 1/1 → Ninjutsu 3/3 → Serpentina 1/1 → Avanço shinobi 1/1 → Morte rasteira 1/1 → Sumiço 1/1 → Cidade para queimar 1/1 → Fogo ainda mais amigo 1/1.

**Fontes divergem sobre:** Mente calma 50%; Sequência bruta 50%; Vento a favor 50%; Fogo ainda mais amigo 50%; Cidade para queimar 50%; Promoção-relâmpago 50%; Escudo de calor 50%; Ciborgue 50%; De olho em tudo 50%; Perícia felina 50%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Apogee* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Kiroshi The Oracle Optics | Rosto | 10 | 54 | mostra inimigos atrás de cobertura |
| Optical Camo | Tegumentar | 16 | 70 | -90% de visibilidade por alguns segundos |
| Kerenzikov | Sistema nervoso | 12 | 82 | tempo lento ao mirar no avanço |
| Kerenzikov Boost System | Córtex frontal | 3 | 85 | melhora o Kerenzikov por custo mínimo |
| Shock Absorber | Mãos | 12 | 97 | reduz recuo |
| Reinforced Tendons | Pernas | 8 | 105 | pulo duplo |
| Biomonitor | Circulatório | 14 | 119 | cura automática com vida baixa |
| Subdermal Armor | Tegumentar | 4 | 123 | armadura barata |
| Epimorphic Skeleton | Esqueleto | 32 | 155 | vida percentual |
| Synaptic Accelerator | Sistema nervoso | 5 | 160 | tempo lento ao ser detectado |
| Blood Pump | Circulatório | 15 | 175 | cura instantânea; ativa Descarga de adrenalina |
| Self-ICE | Córtex frontal | 5 | 180 | bloqueia hack inimigo |
| Ballistic Coprocessor | Mãos | 2 | 182 | melhora ricochete de armas Power |
| Spring Joints | Esqueleto | 13 | 195 | força de mitigação |
| Countershell | Tegumentar | 10 | 205 | +50% chance de mitigação após golpe forte |
| Kinetic Frame | Esqueleto | 13 | 218 | — |
| Heal-On-Kill | Circulatório | 10 | 228 | cura por abate |

**Armas:** Overwatch (fuzil de alta precisão power, silenciado); O'Five (fuzil de alta precisão power explosivo); Rasetsu (fuzil de alta precisão tech); Breakthrough (fuzil de alta precisão tech); Sparky (fuzil de alta precisão power elétrico); Borzaya (fuzil de alta precisão power incendiário).

**Ciclo de combate:** Subir com pulo duplo → marcar alvos → primeiro tiro silenciado fora de combate → Sandevistan ao ser visto → reposicionar.
**Ponto fraco:** Curta distância e grupos grandes; troca de tiros prolongada.
**Variações:** Trocar o Sandevistan por ciberdeque mantém Ping e Reboot Optics; veja Atirador fantasma.

### Engenheiro Tech — `tech`

Tiros carregados que atravessam cobertura. Sistema operacional: Sandevistan ou Chrome Compressor. Dificuldade: alta.
Evidência: 2 fontes com build completa e 1 parciais. Confiança baixa.

**Atributos no nível 60:** Corpo 15, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 18, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos, em ordem:** Habilidade Técnica 9 → Moral 9 → Habilidade Técnica 15 → Moral 15 → Reflexos 9 → Habilidade Técnica 20 → Moral 20 → Corpo 15 → Reflexos 15 → Reflexos 20.

**Núcleo (adoção nas builds completas):** Raio (Bolt) 100%; Reação em cadeia (Chain Lightning) 100%; Estado de choque (Shock Value) 100%; Em carga (In Charge) 100%; Relógio interno (Internal Clock) 100%; Tempestade de raios (Lightning Storm) 100%; Acobertado (Unexposed) 100%; Ponto cego (Blind Spot) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Respiração profunda (Deep Breath) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Morte rasteira (Creeping Death) 100%; Recarregue e repita (Rinse and Reload) 100%; Saque rápido (Quick Draw) 100%; Morte à distância (California Reaper) 100%; Nervos de tungstênio (Nerves of Tungsten-Steel) 100%.

**Ordem de referência com 80 pontos:** Raio 3/3 → Reação em cadeia 1/1 → Estado de choque 1/1 → Em carga 1/1 → Relógio interno 1/1 → Tempestade de raios 1/1 → Perícia felina 1/1 → Acobertado 1/1 → Ponto cego 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Ninjutsu 3/3 → Morte rasteira 1/1 → Foco 2/2 → Mano a mano 1/1 → Respiração profunda 1/1 → Recarregue e repita 1/1 → Molezinha 1/1 → Mira certeira 3/3 → Saque rápido 1/1 → Morte à distância 1/1 → Nervos de tungstênio 1/1 → Matar ou morrer 1/1 → Disparo longo 1/1 → Escorregadio 1/1 → Avanço 2/2 → Licença cromática 3/3 → Eu sou diferente 1/1 → Ambidestria 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Edgerunner 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Sede de guerra 1/1 → Primeiros socorros 1/1 → Ciborgue 1/1 → Comigo ninguém pode 1/1 → Aberração da vida 2/2 → Tempo emprestado 1/1 → Avanço aéreo 3/3 → Vento a favor 1/1 → Aerodinâmica 1/1 → Constituição do cromo 1/1 → Vício em endorfina 1/1 → Garantia estendida 1/1 → Duro na queda 1/1 → Automaníaco 1/1 → Estrada da fúria 1/1 → Rojão! 1/1 → Serpentina 1/1 → Alvo pequeno 1/1 → Avanço shinobi 1/1 → Sumiço 1/1 → Piromania 3/3 → Cidade para queimar 1/1 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Parkour! 1/1 → Transfusão 1/1 → Pulso firme 1/1.

**Fontes divergem sobre:** Vício em velocidade 50%; Exército de uma pessoa só 50%; Estrada da fúria 50%; Descarga de adrenalina 50%; Mente calma 50%; Jamanta 50%; Força irrefreável 50%; Parkour! 50%; Pronto, descansado, recarregado 50%; Pulso firme 50%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Apogee* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Kiroshi The Oracle Optics | Rosto | 10 | 54 | mostra inimigos atrás de cobertura |
| Cellular Adapter | Tegumentar | 8 | 62 | armadura e bônus Tech; exige Eu sou diferente |
| Shock Absorber | Mãos | 12 | 74 | reduz recuo |
| Microgenerator | Mãos | 9 | 83 | — |
| Optical Camo | Tegumentar | 16 | 99 | -90% de visibilidade por alguns segundos |
| Fortified Ankles | Pernas | 6 | 105 | melhor armadura por ponto de capacidade |
| Feedback Circuit | Circulatório | 14 | 119 | — |
| NeoFiber | Sistema nervoso | 14 | 133 | chance e força de mitigação |
| Newton Module | Córtex frontal | 14 | 147 | — |
| Kinetic Frame | Esqueleto | 13 | 160 | — |
| Subdermal Armor | Tegumentar | 4 | 164 | armadura barata |
| Epimorphic Skeleton | Esqueleto | 32 | 196 | vida percentual |
| Visual Cortex Support | Sistema nervoso | 20 | 216 | — |
| Heal-On-Kill | Circulatório | 10 | 226 | cura por abate |
| Clutch Padding | Circulatório | 12 | 238 | — |
| Mechatronic Core | Córtex frontal | 5 | 243 | dano contra máquinas |
| Reflex Tuner | Sistema nervoso | 5 | 248 | tempo lento com vida baixa |

**Armas:** Breakthrough (fuzil de alta precisão tech); Rasetsu (fuzil de alta precisão tech); Widow Maker (fuzil de precisão tech); Comrade's Hammer (revólver tech); Order (escopeta tech de cano duplo); Raiju (submetralhadora tech).

**Ciclo de combate:** Marcar inimigos atrás da parede → carregar → soltar um instante antes da carga total (Raio) → repetir para acumular Tempestade de raios.
**Ponto fraco:** Exige ritmo para acertar o Raio; mais lento contra grupos.
**Variações:** Escopeta Order leva o mesmo núcleo para curta distância.

### Pistoleiro — `gunslinger`

Pistolas e revólveres, tiros na cabeça. Sistema operacional: Sandevistan. Dificuldade: média.
Evidência: 6 fontes com build completa e 1 parciais. Confiança alta.

**Atributos no nível 60:** Corpo 15, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 18, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos, em ordem:** Moral 9 → Reflexos 9 → Habilidade Técnica 9 → Moral 15 → Corpo 15 → Habilidade Técnica 15 → Moral 20 → Reflexos 15 → Habilidade Técnica 20 → Reflexos 20.

**Núcleo (adoção nas builds completas):** Saque rápido (Quick Draw) 100%; Morte à distância (California Reaper) 100%; Matar ou morrer (High Noon) 100%; Disparo longo (Long Shot) 100%; Mira certeira (Deadeye) 100%; Foco (Focus) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Respiração profunda (Deep Breath) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Recarregue e repita (Rinse and Reload) 100%; Correr e atirar (Run 'N' Gun) 83%; Molezinha (No Sweat) 100%; Mano a mano (Head to Head) 100%; Sequência bruta (Mean Streak) 100%; Perícia em chips (Chipware Connoisseur) 100%; Super deslizada (Power Slide) 100%.

**Ordem de referência com 80 pontos:** Foco 2/2 → Mira certeira 3/3 → Saque rápido 1/1 → Morte à distância 1/1 → Matar ou morrer 1/1 → Disparo longo 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Recarregue e repita 1/1 → Mano a mano 1/1 → Respiração profunda 1/1 → Correr e atirar 1/1 → Molezinha 1/1 → Escorregadio 1/1 → Avanço 2/2 → Sequência bruta 1/1 → Super deslizada 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Parkour! 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Descarga de adrenalina 3/3 → Força irrefreável 1/1 → Mente calma 1/1 → Jamanta 1/1 → Dia de sorte 1/1 → Comigo ninguém pode 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Avanço aéreo 3/3 → Aerodinâmica 1/1 → Acrobacia aérea 1/1 → Vício em endorfina 1/1 → Licença cromática 3/3 → Ciborgue 1/1 → Edgerunner 1/1 → Avanço doido 1/1 → Garantia estendida 1/1 → Duro na queda 1/1 → Rojão! 1/1 → Ambidestria 1/1 → Pulso firme 1/1 → Nervos de tungstênio 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Eu sou diferente 1/1 → Piromania 3/3 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Guerreiro da estrada 1/1 → Médico de campo 1/1 → Transfusão 1/1 → Tempo emprestado 1/1 → Cidade para queimar 1/1 → Treta em dobro 2/2 → Bomba relógio 1/1 → Escudo de calor 1/1 → Vento a favor 1/1 → Primeiros socorros 1/1 → Duas mãos direitas 1/1 → Tequila tripla 1/1 → Pitada de amor 1/1.

**Fontes divergem sobre:** Vento a favor 50%; Primeiros socorros 50%; Cidade para queimar 50%; Escudo de calor 50%; Bomba relógio 50%; Guerreiro da estrada 50%; Sacrifício e ganho 33%; Deltajock 33%; Sobras de demolição 33%; Vai com tudo 33%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Falcon* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Kiroshi Cockatrice Optics* | Rosto | 30 | 69 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 81 | tempo lento ao mirar no avanço |
| Kerenzikov Boost System | Córtex frontal | 3 | 84 | melhora o Kerenzikov por custo mínimo |
| Shock Absorber | Mãos | 12 | 96 | reduz recuo |
| Ballistic Coprocessor | Mãos | 2 | 98 | melhora ricochete de armas Power |
| Reinforced Tendons | Pernas | 8 | 106 | pulo duplo |
| Blood Pump | Circulatório | 15 | 121 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 135 | cura automática com vida baixa |
| Subdermal Armor | Tegumentar | 4 | 139 | armadura barata |
| Epimorphic Skeleton | Esqueleto | 32 | 171 | vida percentual |
| NeoFiber | Sistema nervoso | 14 | 185 | chance e força de mitigação |
| Projectile Launch System | Braços | 8 | 193 | — |
| Self-ICE | Córtex frontal | 5 | 198 | bloqueia hack inimigo |
| Mechatronic Core | Córtex frontal | 5 | 203 | dano contra máquinas |
| Spring Joints | Esqueleto | 13 | 216 | força de mitigação |
| Countershell | Tegumentar | 10 | 226 | +50% chance de mitigação após golpe forte |
| Heal-On-Kill | Circulatório | 10 | 236 | cura por abate |

**Armas:** Malorian Arms 3516 (pistola power); La Chingona Dorada (par de pistolas power); Pride (pistola power); Amnesty (revólver power); Ol' Reliable (revólver power com mira); Archangel (revólver power).

**Ciclo de combate:** Vigor cheio → mirar (Foco) → cabeça → abate devolve vigor → avanço com Kerenzikov → trocar de arma em vez de recarregar.
**Ponto fraco:** Munição limitada e queda de dano quando erra a cabeça.
**Variações:** Duas armas (Treta em dobro) só funciona com pistolas e revólveres Power, com -37,5% de dano por arma. Nervos de tungstênio não vale para pistolas; Correr e atirar só vale para pistolas.

### Ninja de lâminas — `ninja`

Katana, mobilidade e tempo lento. Sistema operacional: Sandevistan. Dificuldade: média.
Evidência: 3 fontes com build completa e 1 parciais. Confiança média.

**Atributos no nível 60:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 15; 3 pontos livres.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos, em ordem:** Reflexos 9 → Habilidade Técnica 9 → Reflexos 15 → Corpo 15 → Reflexos 20 → Habilidade Técnica 15 → Habilidade Técnica 20 → Corpo 20 → Moral 15.

**Núcleo (adoção nas builds completas):** Finalizador: espadachim (Finisher: Bladerunner) 100%; Sanguinário (Slaughterhouse) 100%; Chumbo e aço (Lead and Steel) 100%; Flash e trovão (Flash and Thunderclap) 100%; Visão dobrada (Seeing Double) 100%; Clarão de aço (Flash of Steel) 100%; Oportunista (Opportunist) 100%; Essa vai longe (Going the Distance) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Instinto assassino (Killer Instinct) 100%; Sacrifício e ganho (Pain to Gain) 100%; Avanço doido (Mad Dash) 100%; Sequência bruta (Mean Streak) 100%; Perícia em chips (Chipware Connoisseur) 100%; Super deslizada (Power Slide) 100%.

**Ordem de referência com 80 pontos:** Escorregadio 1/1 → Chumbo e aço 2/2 → Finalizador: espadachim 3/3 → Sanguinário 1/1 → Visão dobrada 1/1 → Clarão de aço 1/1 → Oportunista 1/1 → Essa vai longe 1/1 → Avanço 2/2 → Avanço doido 1/1 → Flash e trovão 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Instinto assassino 1/1 → Sequência bruta 1/1 → Super deslizada 1/1 → Descarga de adrenalina 3/3 → Sacrifício e ganho 1/1 → Força irrefreável 1/1 → Mente calma 1/1 → Parkour! 1/1 → Atualização de driver 1/1 → Perícia em chips 1/1 → Avanço aéreo 3/3 → Aerodinâmica 1/1 → Jamanta 1/1 → Comigo ninguém pode 1/1 → Reflexão de balas 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Acrobacia aérea 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Licença cromática 3/3 → Edgerunner 1/1 → Ciborgue 1/1 → Vício em endorfina 1/1 → Garantia estendida 1/1 → Duro na queda 1/1 → Fuga rápida 1/1 → Ordem de silêncio 1/1 → Dia de sorte 1/1 → Eu sou diferente 1/1 → Vento a favor 1/1 → Picada de escorpião 2/2 → Malabarista 3/3 → Finalizador: misericórdia 1/1 → Salto de predador 1/1 → Mão leve 1/1 → Piromania 3/3 → Fogo ainda mais amigo 1/1 → Escudo de calor 1/1 → Ambidestria 1/1 → Médico de campo 1/1 → Pulso firme 1/1 → Tempo emprestado 1/1 → Balas lentas 1/1 → Passar adiante 1/1 → Parasita 1/1 → Estrada da fúria 1/1 → Deltajock 1/1.

**Fontes divergem sobre:** Estrada da fúria 33%; Deltajock 33%; Memória muscular 33%; Multitarefa 33%; Balas lentas 33%; Transfusão 33%; Primeiros socorros 33%; Cidade para queimar 33%; Lança-morte 33%; Bomba relógio 33%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Mapeamento espacial (Spatial Mapping) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Apogee* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Kiroshi Cockatrice Optics* | Rosto | 30 | 74 | chance crítica alta |
| Dense Marrow | Esqueleto | 13 | 87 | +dano corpo a corpo, +custo de vigor |
| Microrotors | Circulatório | 12 | 99 | velocidade de ataque corpo a corpo |
| Handle Wrap | Mãos | 8 | 107 | — |
| Stabber | Sistema nervoso | 12 | 119 | crítico com lâminas e arremesso |
| Reinforced Tendons | Pernas | 8 | 127 | pulo duplo |
| Subdermal Armor | Tegumentar | 4 | 131 | armadura barata |
| Epimorphic Skeleton | Esqueleto | 32 | 163 | vida percentual |
| Adrenaline Booster | Circulatório | 14 | 177 | — |
| Bionic Joints | Esqueleto | 6 | 183 | armadura; preenche espaço barato |
| Cellular Adapter | Tegumentar | 8 | 191 | armadura e bônus Tech; exige Eu sou diferente |
| Reflex Tuner | Sistema nervoso | 5 | 196 | tempo lento com vida baixa |
| Mechatronic Core | Córtex frontal | 5 | 201 | dano contra máquinas |
| Second Heart | Circulatório | 30 | 231 | revive uma vez por recarga |
| Shock-n-Awe | Tegumentar | 20 | 251 | — |
| Axolotl* | Córtex frontal | 48 | 299 | abates reduzem recargas |

**Armas:** Byakko (katana); Errata (katana térmica); Satori (katana); Nehan (faca); Scalpel (katana).

**Ciclo de combate:** Sandevistan → ataque forte salta até o alvo → finalizar com vida baixa (cura) → encadear antes de acabar o tempo lento.
**Ponto fraco:** Sem Sandevistan ou contra alvos voando perde força.
**Variações:** Lâminas Louva-a-deus usam o mesmo núcleo com Liberação no Relic. Dense Marrow aumenta dano, mas também o custo de vigor.

### Assassino furtivo — `assassin`

Facas de arremesso e abates sem alarme. Sistema operacional: Sandevistan ou ciberdeque Arasaka. Dificuldade: média.
Evidência: 3 fontes com build completa e 1 parciais. Confiança média.

**Atributos no nível 60:** Corpo 20, Reflexos 15, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 12, Reflexos 18, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos, em ordem:** Moral 4 → Moral 9 → Moral 15 → Reflexos 9 → Habilidade Técnica 9 → Moral 20 → Habilidade Técnica 15 → Corpo 15 → Reflexos 15 → Habilidade Técnica 20 → Corpo 20.

**Núcleo (adoção nas builds completas):** Finalizador: misericórdia (Finisher: Act of Mercy) 100%; Picada de escorpião (Scorpion Sting) 100%; Malabarista (Juggler) 100%; Parasita (Parasite) 100%; Ordem de silêncio (Gag Order) 100%; Instinto assassino (Killer Instinct) 100%; Salto de predador (Pounce) 100%; Mão leve (Sleight of Hand) 100%; Fuga rápida (Quick Getaway) 100%; Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Médico de campo (Field Medic) 100%; Transfusão (Transfusion) 100%; Tempo emprestado (Borrowed Time) 100%; Sede de guerra (Glutton for War) 100%; Aberração da vida (Health Freak) 100%.

**Ordem de referência com 80 pontos:** Picada de escorpião 2/2 → Malabarista 3/3 → Finalizador: misericórdia 1/1 → Parasita 1/1 → Instinto assassino 1/1 → Ordem de silêncio 1/1 → Salto de predador 1/1 → Mão leve 1/1 → Fuga rápida 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Sede de guerra 1/1 → Transfusão 1/1 → Aberração da vida 2/2 → Médico de campo 1/1 → Tempo emprestado 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Escorregadio 1/1 → Avanço 2/2 → Licença cromática 3/3 → Garantia estendida 1/1 → Corrosão 1/1 → Neurotoxina 1/1 → Absorção de toxina acelerada 1/1 → Duro na queda 1/1 → Passar adiante 1/1 → Deltajock 1/1 → Ninjutsu 3/3 → Estilo acima de substância 1/1 → Morte rasteira 1/1 → Sumiço 1/1 → Perícia felina 1/1 → Avanço doido 1/1 → Sequência bruta 1/1 → Super deslizada 1/1 → Piromania 3/3 → Bomba relógio 1/1 → Descarga de adrenalina 3/3 → Sacrifício e ganho 1/1 → Pulso firme 1/1 → Vício em endorfina 1/1 → Memória muscular 1/1 → Parkour! 1/1 → Multitarefa 1/1 → Primeiros socorros 1/1 → Comigo ninguém pode 1/1 → Atualização de driver 1/1 → Constituição do cromo 1/1 → Mente calma 1/1 → Jamanta 1/1 → Força irrefreável 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Aerodinâmica 1/1 → Ciborgue 1/1 → Edgerunner 1/1 → Serpentina 1/1 → Vai com tudo 1/1 → Dia de sorte 1/1 → Perícia em chips 1/1 → Ambidestria 1/1 → Eu sou diferente 1/1.

**Fontes divergem sobre:** Demolição 33%; Descoberta 33%; Tremor 33%; Epicentro 33%; Pós-choque 33%; Finalizador: arremesso brutal 33%; Vento a favor 33%; Vai com tudo 33%; Dia de sorte 33%; Perícia em chips 33%.

**Relic, em ordem:** Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Apogee* | Sistema operacional | 44 | 44 | tempo 85% mais lento; abates prolongam |
| Kiroshi Clairvoyant Optics | Rosto | 8 | 52 | realça inimigos |
| Optical Camo | Tegumentar | 16 | 68 | -90% de visibilidade por alguns segundos |
| Handle Wrap | Mãos | 8 | 76 | — |
| Stabber | Sistema nervoso | 12 | 88 | crítico com lâminas e arremesso |
| Kerenzikov | Sistema nervoso | 12 | 100 | tempo lento ao mirar no avanço |
| Blood Pump | Circulatório | 15 | 115 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 129 | cura automática com vida baixa |
| Reinforced Tendons | Pernas | 8 | 137 | pulo duplo |
| Lynx Paws | Pernas | 5 | 142 | passos silenciosos |
| Subdermal Armor | Tegumentar | 4 | 146 | armadura barata |
| Epimorphic Skeleton | Esqueleto | 32 | 178 | vida percentual |
| Spring Joints | Esqueleto | 13 | 191 | força de mitigação |
| Reflex Tuner | Sistema nervoso | 5 | 196 | tempo lento com vida baixa |
| Self-ICE | Córtex frontal | 5 | 201 | bloqueia hack inimigo |
| Ballistic Coprocessor | Mãos | 2 | 203 | melhora ricochete de armas Power |
| Heal-On-Kill | Circulatório | 10 | 213 | cura por abate |
| Gorilla Arms | Braços | 8 | 221 | — |

**Armas:** Headhunter (faca de arremesso); Blue Fang (faca de arremesso); Nehan (faca); Her Majesty (pistola power silenciada); Overwatch (fuzil de alta precisão power, silenciado).
**Hacks:** Com ciberdeque: Ping → Reboot Optics → Sonic Shock (controle antes da faca).

**Ciclo de combate:** Aproximar agachado → faca na cabeça zera a recarga → deslizar e arremessar para crítico garantido → sair da vista.
**Ponto fraco:** Lutas longas contra chefes; exige acertar a cabeça.
**Variações:** Início eficiente: Killer Instinct 4 → Picada de escorpião 9 → Malabarista 15.

### Brutamontes — `brawler`

Punhos, armas contundentes e Berserk. Sistema operacional: Berserk. Dificuldade: baixa.
Evidência: 3 fontes com build completa e 2 parciais. Confiança média.

**Atributos no nível 60:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 15; 3 pontos livres.
**Mediana das fontes:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos, em ordem:** Corpo 9 → Corpo 15 → Habilidade Técnica 9 → Reflexos 9 → Corpo 20 → Habilidade Técnica 15 → Reflexos 15 → Habilidade Técnica 20 → Reflexos 20 → Moral 15.

**Núcleo (adoção nas builds completas):** Demolição (Wrecking Ball) 100%; Tremor (Quake) 100%; Epicentro (Epicenter) 100%; Finalizador: arremesso brutal (Finisher: Savage Sling) 100%; Bomba relógio (Ticking Time Bomb) 100%; Sacrifício e ganho (Pain to Gain) 100%; Mata-moscas (Fly Swatter) 100%; Absorção cinética (Kinetic Absorption) 100%; Bate-volta (Clapback) 100%; Efeito cascata (Ripple Effect) 100%; Descoberta (Breakthrough) 100%; Pós-choque (Aftershock) 100%; Avanço (Dash) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Punk revitalizado (Renaissance Punk) 100%; Sobras de demolição (Demolitions Surplus) 100%; Cidade para queimar (Burn This City) 100%.

**Ordem de referência com 80 pontos:** Demolição 2/2 → Tremor 3/3 → Epicentro 1/1 → Finalizador: arremesso brutal 1/1 → Mata-moscas 1/1 → Absorção cinética 1/1 → Bate-volta 1/1 → Descoberta 1/1 → Pós-choque 1/1 → Analgésico 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Descarga de adrenalina 3/3 → Sacrifício e ganho 1/1 → Mente calma 1/1 → Efeito cascata 1/1 → Escorregadio 1/1 → Avanço 2/2 → Super deslizada 1/1 → Licença cromática 3/3 → Edgerunner 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Bomba relógio 1/1 → Sobras de demolição 1/1 → Cidade para queimar 1/1 → Escudo de calor 1/1 → Tempo emprestado 1/1 → Médico de campo 1/1 → Transfusão 1/1 → Primeiros socorros 1/1 → Força irrefreável 1/1 → Vício em endorfina 1/1 → Garantia estendida 1/1 → Avanço aéreo 3/3 → Aerodinâmica 1/1 → Jamanta 1/1 → Duro na queda 1/1 → Acrobacia aérea 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Atualização de driver 1/1 → Promoção-relâmpago 1/1 → Estrada da fúria 1/1 → Vai com tudo 1/1 → Fogo ainda mais amigo 1/1 → Eu sou diferente 1/1 → Vento a favor 1/1 → Avanço doido 1/1 → Sequência bruta 1/1 → Parkour! 1/1 → Comigo ninguém pode 1/1 → Perícia em chips 1/1 → Ciborgue 1/1 → Ambidestria 1/1 → Dia de sorte 1/1.

**Fontes divergem sobre:** Morre! Morre! Morre! 33%; Balé de balas 33%; Não para, não para, não 33%; Como uma pena 33%; Obliteração espontânea 33%; Descarga de sangue 33%; Rompe-crânio 33%; Sinistro 33%; Carnificina cara a cara 33%; Lacerar e rasgar 33%.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| BioDyne Berserk | Sistema operacional | 20 | 20 | Berserk para corpo a corpo |
| Gorilla Arms | Braços | 8 | 28 | — |
| Kiroshi Cockatrice Optics* | Rosto | 30 | 58 | chance crítica alta |
| Dense Marrow | Esqueleto | 13 | 71 | +dano corpo a corpo, +custo de vigor |
| Microrotors | Circulatório | 12 | 83 | velocidade de ataque corpo a corpo |
| Blood Pump | Circulatório | 15 | 98 | cura instantânea; ativa Descarga de adrenalina |
| Subdermal Armor | Tegumentar | 4 | 102 | armadura barata |
| Cellular Adapter | Tegumentar | 8 | 110 | armadura e bônus Tech; exige Eu sou diferente |
| Fortified Ankles | Pernas | 6 | 116 | melhor armadura por ponto de capacidade |
| NeoFiber | Sistema nervoso | 14 | 130 | chance e força de mitigação |
| Spring Joints | Esqueleto | 13 | 143 | força de mitigação |
| Heal-On-Kill | Circulatório | 10 | 153 | cura por abate |
| Reflex Tuner | Sistema nervoso | 5 | 158 | tempo lento com vida baixa |
| Mechatronic Core | Córtex frontal | 5 | 163 | dano contra máquinas |
| Epimorphic Skeleton | Esqueleto | 32 | 195 | vida percentual |
| Handle Wrap | Mãos | 8 | 203 | — |
| Chitin* | Tegumentar | 40 | 243 | — |

**Armas:** Sasquatch's Hammer (martelo); Gold-Plated Baseball Bat (taco); Murphy's Law (contundente de uma mão); Guts (escopeta power).

**Ciclo de combate:** Avançar bloqueando → Berserk → Tremor no grupo → arremessar um inimigo no outro → item de vida para renovar adrenalina.
**Ponto fraco:** Inimigos voando ou distantes; pouca pressão à distância.
**Variações:** Uma escopeta de apoio cobre a distância sem gastar vantagens.

### Tanque de escopeta — `shotgun`

Resistência e dano de perto. Sistema operacional: Chrome Compressor, Berserk ou Sandevistan. Dificuldade: baixa.
Evidência: 2 fontes com build completa e 1 parciais. Confiança baixa.

**Atributos no nível 60:** Corpo 20, Reflexos 15, Inteligência 3, Habilidade Técnica 20, Moral 20; 3 pontos livres.
**Mediana das fontes:** Corpo 20, Reflexos 18, Inteligência 3, Habilidade Técnica 20, Moral 20.
**Marcos, em ordem:** Corpo 9 → Corpo 15 → Habilidade Técnica 9 → Reflexos 9 → Corpo 20 → Habilidade Técnica 15 → Reflexos 15 → Habilidade Técnica 20 → Moral 15 → Moral 20.

**Núcleo (adoção nas builds completas):** Obliteração espontânea (Spontaneous Obliteration) 100%; Sinistro (Dread) 100%; Lacerar e rasgar (Rip and Tear) 100%; Morre! Morre! Morre! (Die! Die! Die!) 100%; Sede de sangue (Bloodlust) 100%; Balé de balas (Bullet Ballet) 100%; Não para, não para, não (Don't Stop Me Now) 100%; Como uma pena (Like a Feather) 100%; Descarga de sangue (Rush of Blood) 100%; Rompe-crânio (Skullcracker) 100%; Carnificina cara a cara (Close-quarters Carnage) 100%; Sacrifício e ganho (Pain to Gain) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Dia de sorte (Lucky Day) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Jamanta (Juggernaut) 100%.

**Ordem de referência com 80 pontos:** Morre! Morre! Morre! 2/2 → Obliteração espontânea 3/3 → Sinistro 1/1 → Lacerar e rasgar 1/1 → Balé de balas 1/1 → Não para, não para, não 1/1 → Como uma pena 1/1 → Descarga de sangue 1/1 → Rompe-crânio 1/1 → Carnificina cara a cara 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Dia de sorte 1/1 → Analgésico 1/1 → Descarga de adrenalina 3/3 → Jamanta 1/1 → Sede de sangue 1/1 → Sacrifício e ganho 1/1 → Escorregadio 1/1 → Avanço 2/2 → Pulso firme 1/1 → Força irrefreável 1/1 → Multitarefa 1/1 → Mente calma 1/1 → Memória muscular 1/1 → Parkour! 1/1 → Comigo ninguém pode 1/1 → Licença cromática 3/3 → Ambidestria 1/1 → Ciborgue 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Vício em endorfina 1/1 → Edgerunner 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Garantia estendida 1/1 → Atualização de driver 1/1 → Duro na queda 1/1 → Raio 3/3 → Estado de choque 1/1 → Em carga 1/1 → Relógio interno 1/1 → Tempestade de raios 1/1 → Reação em cadeia 1/1 → Eu sou diferente 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Sobras de demolição 1/1 → Vai com tudo 1/1 → Cidade para queimar 1/1 → Bomba relógio 1/1 → Escudo de calor 1/1 → Sequência bruta 1/1 → Super deslizada 1/1 → Transfusão 1/1 → Primeiros socorros 1/1 → Tempo emprestado 1/1 → Médico de campo 1/1 → Perícia em chips 1/1.

**Fontes divergem sobre:** Super deslizada 50%; Sequência bruta 50%; Aerodinâmica 50%; Sede de guerra 50%; Transfusão 50%; Primeiros socorros 50%; Aberração da vida 50%; Sobras de demolição 50%; Tempo emprestado 50%; Médico de campo 50%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Remoção de limitador (Limiter Removal) [1] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Chrome Compressor* | Sistema operacional | 0 | 0 | +40 a +70 de capacidade; ocupa o sistema operacional |
| Kiroshi Sentry Optics | Rosto | 2 | 2 | opção barata |
| Blood Pump | Circulatório | 15 | 17 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 31 | cura automática com vida baixa |
| Subdermal Armor | Tegumentar | 4 | 35 | armadura barata |
| Cellular Adapter | Tegumentar | 8 | 43 | armadura e bônus Tech; exige Eu sou diferente |
| Epimorphic Skeleton | Esqueleto | 32 | 75 | vida percentual |
| NeoFiber | Sistema nervoso | 14 | 89 | chance e força de mitigação |
| Reinforced Tendons | Pernas | 8 | 97 | pulo duplo |
| Spring Joints | Esqueleto | 13 | 110 | força de mitigação |
| Microgenerator | Mãos | 9 | 119 | — |
| Shock Absorber | Mãos | 12 | 131 | reduz recuo |
| Heal-On-Kill | Circulatório | 10 | 141 | cura por abate |
| Reflex Tuner | Sistema nervoso | 5 | 146 | tempo lento com vida baixa |
| Gorilla Arms | Braços | 8 | 154 | — |
| Para Bellum | Esqueleto | 20 | 174 | — |
| ProxiShield | Tegumentar | 8 | 182 | — |
| Second Heart | Circulatório | 30 | 212 | revive uma vez por recarga |

**Armas:** Guts (escopeta power); Sovereign (escopeta power de cano duplo); Order (escopeta tech de cano duplo); Bloody Maria (escopeta power); Dezerter (escopeta power de cano duplo); The Headsman (escopeta power).

**Ciclo de combate:** Avanço até o alvo → tiro → coronhada (Lacerar e rasgar) → desmembrar para espalhar Sinistro → item de vida mantém a adrenalina.
**Ponto fraco:** Longa distância e recarga lenta.
**Variações:** Dano escala com vigor baixo: não persiga vigor cheio como nas builds de Moral.

### Armas inteligentes — `smart`

Mira automática com suporte de hacks. Sistema operacional: Ciberdeque. Dificuldade: baixa.
Evidência: 3 fontes com build completa e 1 parciais. Confiança média.

**Atributos no nível 60:** Corpo 15, Reflexos 20, Inteligência 20, Habilidade Técnica 20, Moral 3; 3 pontos livres.
**Mediana das fontes:** Corpo 16.5, Reflexos 20, Inteligência 20, Habilidade Técnica 20, Moral 4.5.
**Marcos, em ordem:** Reflexos 9 → Inteligência 9 → Habilidade Técnica 9 → Reflexos 15 → Inteligência 15 → Corpo 15 → Habilidade Técnica 15 → Inteligência 20 → Reflexos 20 → Habilidade Técnica 20.

**Núcleo (adoção nas builds completas):** Especialista em aquisição (Acquisition Specialist) 100%; Atirador de elite (Sharpshooter) 100%; Sem escapatória (No Escape) 100%; Velocidade terminal (Terminal Velocity) 100%; Sub-rotinas de precisão (Precision Subroutines) 100%; Transferência de mira (Target Lock Transfer) 100%; Otimização (Optimization) 100%; Turbinagem (Overclock) 100%; Pronto, descansado, recarregado (Ready, Rested, Reloaded) 100%; Avanço (Dash) 100%; Punk revitalizado (Renaissance Punk) 100%; Sublimação (Sublimation) 100%; Pico de energia (Power Surge) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Exploração integrada (Embedded Exploit) 100%; Piromania (Pyromania) 100%; Transfusão (Transfusion) 100%.

**Ordem de referência com 80 pontos:** Especialista em aquisição 2/2 → Sem escapatória 1/1 → Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → Transferência de mira 3/3 → Velocidade terminal 1/1 → Sub-rotinas de precisão 1/1 → Otimização 1/1 → Exploração integrada 2/2 → Turbinagem 3/3 → Sublimação 1/1 → Pico de energia 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Escorregadio 1/1 → Avanço 2/2 → Multitarefa 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Transfusão 1/1 → Primeiros socorros 1/1 → Atirar para relaxar 1/1 → A prática leva à perfeição 1/1 → Exército de uma pessoa só 1/1 → Vício em endorfina 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Atualização de driver 1/1 → Licença cromática 3/3 → Edgerunner 1/1 → Duro na queda 1/1 → Prisma de alvos 1/1 → Tiro ao vento 1/1 → Sinergia inteligente 1/1 → Especulação 1/1 → Recirculação 1/1 → Visão concentrada 1/1 → Pistoleiro 1/1 → Submetraca 1/1 → Subordinação 1/1 → Transbordamento 1/1 → De olho em tudo 1/1 → Hack sequencial 2/2 → Escudo de calor 1/1 → Pulso firme 1/1 → Vício em velocidade 1/1 → Memória muscular 1/1 → Comigo ninguém pode 1/1 → Constituição do cromo 1/1 → Descarga de adrenalina 3/3 → Mente calma 1/1 → Jamanta 1/1 → Aerodinâmica 1/1 → Garantia estendida 1/1 → Ciborgue 1/1 → Gosto por variedade 1/1 → Sal na ferida 1/1.

**Fontes divergem sobre:** Morre! Morre! Morre! 33%; Força irrefreável 33%; Super deslizada 33%; Parkour! 33%; Gosto por variedade 33%; Sequência bruta 33%; Sal na ferida 33%; Vento a favor 33%; Tempo emprestado 33%; Médico de campo 33%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1] → Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Paraline | Sistema operacional | 14 | 14 | versátil e barato; bom com Monofio e armas inteligentes |
| Smart Link | Mãos | 4 | 18 | obrigatório para armas inteligentes |
| Kiroshi Clairvoyant Optics | Rosto | 8 | 26 | realça inimigos |
| RAM Upgrade | Córtex frontal | 8 | 34 | aumenta recuperação de RAM |
| Memory Boost | Córtex frontal | 18 | 52 | RAM ao abater |
| Biomonitor | Circulatório | 14 | 66 | cura automática com vida baixa |
| Blood Pump | Circulatório | 15 | 81 | cura instantânea; ativa Descarga de adrenalina |
| Reinforced Tendons | Pernas | 8 | 89 | pulo duplo |
| Subdermal Armor | Tegumentar | 4 | 93 | armadura barata |
| Spring Joints | Esqueleto | 13 | 106 | força de mitigação |
| RAM Recoup | Esqueleto | 11 | 117 | — |
| NeoFiber | Sistema nervoso | 14 | 131 | chance e força de mitigação |
| Electrifying Monowire | Braços | 8 | 139 | — |
| Heal-On-Kill | Circulatório | 10 | 149 | cura por abate |
| Ex-Disk | Córtex frontal | 10 | 159 | +6 RAM e carregamento mais rápido |
| Titanium Bones | Esqueleto | 5 | 164 | carga; preenche espaço barato |
| Reflex Tuner | Sistema nervoso | 5 | 169 | tempo lento com vida baixa |
| Epimorphic Skeleton | Esqueleto | 32 | 201 | vida percentual |

**Armas:** Prototype: Shingen Mark V (submetralhadora smart); Yinglong (submetralhadora smart com pem); Pizdets (submetralhadora smart); Chesapeake (submetralhadora smart); Hercules 3AX (fuzil de assalto smart); Ba Xing Chong (escopeta smart).
**Hacks:** Abertura: Weapon Glitch → Cyberware Malfunction (Glitch dá crítico para arma inteligente a partir do T5).

**Ciclo de combate:** Marcar o grupo → travar alvos → trocar entre duas submetralhadoras em vez de recarregar → Turbinagem para trava instantânea.
**Ponto fraco:** Atraso de trava e gasto de munição.
**Variações:** Smart Link é obrigatório; sem ele a trava não funciona.

### Assalto — `assault`

Fuzis e submetralhadoras em movimento. Sistema operacional: Sandevistan. Dificuldade: baixa.
Evidência: 5 fontes com build completa e 1 parciais. Confiança alta.

**Atributos no nível 60:** Corpo 20, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 15; 3 pontos livres.
**Mediana das fontes:** Corpo 19, Reflexos 20, Inteligência 3, Habilidade Técnica 20, Moral 18.
**Marcos, em ordem:** Reflexos 9 → Habilidade Técnica 9 → Reflexos 15 → Corpo 15 → Habilidade Técnica 15 → Reflexos 20 → Habilidade Técnica 20 → Corpo 20 → Moral 9 → Moral 15.

**Núcleo (adoção nas builds completas):** Sal na ferida (Salt in the Wound) 100%; A prática leva à perfeição (Practice Makes Perfect) 100%; Atirador de elite (Sharpshooter) 100%; Kerenzikov aéreo (Air Kerenzikov) 100%; Gosto por variedade (Spice of Life) 100%; Avanço (Dash) 100%; Visão concentrada (Tunnel Vision) 100%; Pistoleiro (Gundancer) 100%; Pronto, descansado, recarregado (Ready, Rested, Reloaded) 100%; Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Escudo de calor (Heat Shield) 100%; Vento a favor (Tailwind) 100%; Atirar para relaxar (Shoot to Chill) 80%; Submetraca (Submachine Fun) 80%; Mente sobre matéria (Mind Over Matter) 80%; Médico de campo (Field Medic) 100%.

**Ordem de referência com 80 pontos:** Pronto, descansado, recarregado 2/2 → Atirador de elite 3/3 → Sal na ferida 1/1 → A prática leva à perfeição 1/1 → Gosto por variedade 1/1 → Visão concentrada 1/1 → Pistoleiro 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Escorregadio 1/1 → Avanço 2/2 → Atirar para relaxar 1/1 → Submetraca 1/1 → Mente sobre matéria 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Kerenzikov aéreo 1/1 → Vento a favor 1/1 → Pulso firme 1/1 → Tiro ao vento 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Escudo de calor 1/1 → Médico de campo 1/1 → Multitarefa 1/1 → Memória muscular 1/1 → Aerodinâmica 1/1 → Descarga de adrenalina 3/3 → Força irrefreável 1/1 → Mente calma 1/1 → Jamanta 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Atualização de driver 1/1 → Licença cromática 3/3 → Edgerunner 1/1 → Garantia estendida 1/1 → Duro na queda 1/1 → Super deslizada 1/1 → Ambidestria 1/1 → Transfusão 1/1 → Primeiros socorros 1/1 → Tempo emprestado 1/1 → Parkour! 1/1 → Ciborgue 1/1 → Comigo ninguém pode 1/1 → Vício em endorfina 1/1 → Sobras de demolição 1/1 → Vai com tudo 1/1 → Cidade para queimar 1/1 → Bomba relógio 1/1 → Avanço doido 1/1 → Sequência bruta 1/1 → Deltajock 1/1 → Fogo ainda mais amigo 1/1 → Lança-morte 1/1 → Dia de sorte 1/1 → Eu sou diferente 1/1 → Sacrifício e ganho 1/1.

**Fontes divergem sobre:** Avanço doido 60%; Sequência bruta 60%; Sobras de demolição 60%; Vai com tudo 60%; Cidade para queimar 60%; Bomba relógio 60%; Sacrifício e ganho 40%; Deltajock 40%; Dia de sorte 40%; Fogo ainda mais amigo 40%.

**Relic, em ordem:** Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Liberação (Jailbreak) [3] → Adição de lançamentos (Launch Capacity Override) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Militech Falcon* | Sistema operacional | 39 | 39 | Sandevistan alternativo ao Apogee |
| Kiroshi Cockatrice Optics* | Rosto | 30 | 69 | chance crítica alta |
| Kerenzikov | Sistema nervoso | 12 | 81 | tempo lento ao mirar no avanço |
| Kerenzikov Boost System | Córtex frontal | 3 | 84 | melhora o Kerenzikov por custo mínimo |
| Shock Absorber | Mãos | 12 | 96 | reduz recuo |
| Ballistic Coprocessor | Mãos | 2 | 98 | melhora ricochete de armas Power |
| Reinforced Tendons | Pernas | 8 | 106 | pulo duplo |
| Blood Pump | Circulatório | 15 | 121 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 135 | cura automática com vida baixa |
| Subdermal Armor | Tegumentar | 4 | 139 | armadura barata |
| Cellular Adapter | Tegumentar | 8 | 147 | armadura e bônus Tech; exige Eu sou diferente |
| Epimorphic Skeleton | Esqueleto | 32 | 179 | vida percentual |
| NeoFiber | Sistema nervoso | 14 | 193 | chance e força de mitigação |
| Microgenerator | Mãos | 9 | 202 | — |
| Reflex Tuner | Sistema nervoso | 5 | 207 | tempo lento com vida baixa |
| Spring Joints | Esqueleto | 13 | 220 | força de mitigação |
| Heal-On-Kill | Circulatório | 10 | 230 | cura por abate |
| Projectile Launch System | Braços | 8 | 238 | — |

**Armas:** Psalm 11:6 (fuzil de assalto power); Carmen (fuzil de assalto power); Fenrir (submetralhadora power incendiária); Problem Solver (submetralhadora power); Buzzsaw (submetralhadora power); Prejudice (fuzil de assalto power).

**Ciclo de combate:** Manter acertos seguidos para 7 cargas de Atirador de elite → avanço para reposicionar → trocar submetralhadora com o pente vazio.
**Ponto fraco:** Dano por tiro menor; fontes divergem se o fuzil está em nível alto ou baixo.
**Variações:** Sal na ferida vale só para fuzil de assalto; Submetraca só para submetralhadora.

### Samurai da rede — `monowire`

Monofio e hacks a curta distância. Sistema operacional: Ciberdeque. Dificuldade: alta.
Evidência: 5 fontes com build completa e 1 parciais. Confiança alta.

**Atributos no nível 60:** Corpo 20, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 3; 3 pontos livres.
**Mediana das fontes:** Corpo 15, Reflexos 15, Inteligência 20, Habilidade Técnica 20, Moral 15.
**Marcos, em ordem:** Inteligência 9 → Habilidade Técnica 9 → Inteligência 15 → Reflexos 9 → Corpo 15 → Habilidade Técnica 15 → Reflexos 15 → Inteligência 20 → Habilidade Técnica 20 → Corpo 20.

**Núcleo (adoção nas builds completas):** Otimização (Optimization) 100%; Turbinagem (Overclock) 100%; Avanço (Dash) 100%; Especulação (Speculation) 100%; Punk revitalizado (Renaissance Punk) 100%; Analgésico (Painkiller) 100%; Tudo cibernético (All Things Cyber) 100%; Exploração integrada (Embedded Exploit) 100%; Finalizador: eletrizante (Finisher: Live Wire) 80%; Transbordamento (Spillover) 80%; Reciclagem de dados (Data Recycler) 80%; Hack sequencial (Hack Queue) 80%; Sublimação (Sublimation) 80%; Pico de energia (Power Surge) 80%; Corrida contra a mente (Race Against Mind) 80%; Sobrecarga de sistema (System Overwhelm) 80%; Propagação de proximidade (Proximate Propagation) 80%; anti-CAI (ICEpick) 80%.

**Ordem de referência com 80 pontos:** Otimização 1/1 → Exploração integrada 2/2 → Turbinagem 3/3 → Especulação 1/1 → Tudo cibernético 2/2 → Punk revitalizado 1/1 → Analgésico 1/1 → Escorregadio 1/1 → Avanço 2/2 → Transbordamento 1/1 → Sublimação 1/1 → Pico de energia 1/1 → De olho em tudo 1/1 → Hack sequencial 2/2 → Reciclagem de dados 1/1 → Aceleração sequencial 3/3 → Finalizador: eletrizante 1/1 → Corrida contra a mente 1/1 → Sobrecarga de sistema 1/1 → Propagação de proximidade 1/1 → anti-CAI 1/1 → Atualização de driver 1/1 → Duro na queda 1/1 → Sifão 1/1 → Perícia em chips 1/1 → Trilha-oculto 1/1 → Hack automobilístico 1/1 → Subordinação 1/1 → Hack_raiz sequencial 1/1 → Domínio sequencial 1/1 → Ciclo de resposta 1/1 → Prioridade sequencial 1/1 → Licença cromática 3/3 → Ciborgue 1/1 → Vício em velocidade 1/1 → Exército de uma pessoa só 1/1 → Constituição do cromo 1/1 → Avanço aéreo 3/3 → Acrobacia aérea 1/1 → Garantia estendida 1/1 → Edgerunner 1/1 → Descarga de adrenalina 3/3 → Vício em endorfina 1/1 → Jamanta 1/1 → Cypher_AbateForçado 1/1 → Contra-hack 1/1 → Copiar e colar 1/1 → Daemon sangrento 1/1 → Sede de guerra 1/1 → Aberração da vida 2/2 → Piromania 3/3 → Bomba relógio 1/1 → Memória muscular 1/1 → Parkour! 1/1 → Multitarefa 1/1 → Transfusão 1/1 → Primeiros socorros 1/1 → Avanço doido 1/1 → Comigo ninguém pode 1/1 → Tempo emprestado 1/1 → Médico de campo 1/1 → Mente calma 1/1 → Aerodinâmica 1/1.

**Fontes divergem sobre:** Vício em endorfina 60%; Descarga de adrenalina 60%; Jamanta 60%; Subordinação 60%; Hack automobilístico 60%; Ciclo de resposta 60%; Sifão 60%; Trilha-oculto 60%; Hack_raiz sequencial 60%; Prioridade sequencial 60%.

**Relic, em ordem:** Liberação (Jailbreak) [3] → Túnel de dados (Data Tunneling) [1] → Análise de vulnerabilidade (Vulnerability Analytics) [3] → Aprendizado de IA (Machine Learning) [1] → Furtividade emergencial (Emergency Cloaking) [3] → Protocolo sensorial (Sensory Protocol) [1].

**Cibernética por prioridade** (custo já com -20% em Esqueleto e Tegumentar; * icônica):

| Item | Espaço | Custo | Acumulado | Função |
|---|---|---|---|---|
| Tetratronic Rippler | Sistema operacional | 16 | 16 | mais RAM; +15% dano de arma em alvo sob hack que não seja de Combate |
| Electrifying Monowire | Braços | 8 | 24 | — |
| Kiroshi Sentry Optics | Rosto | 2 | 26 | opção barata |
| Ex-Disk | Córtex frontal | 10 | 36 | +6 RAM e carregamento mais rápido |
| Smart Link | Mãos | 4 | 40 | obrigatório para armas inteligentes |
| Dense Marrow | Esqueleto | 13 | 53 | +dano corpo a corpo, +custo de vigor |
| Feen-X | Esqueleto | 13 | 66 | recuperação de RAM de emergência |
| Blood Pump | Circulatório | 15 | 81 | cura instantânea; ativa Descarga de adrenalina |
| Biomonitor | Circulatório | 14 | 95 | cura automática com vida baixa |
| Reinforced Tendons | Pernas | 8 | 103 | pulo duplo |
| NeoFiber | Sistema nervoso | 14 | 117 | chance e força de mitigação |
| Subdermal Armor | Tegumentar | 4 | 121 | armadura barata |
| Countershell | Tegumentar | 10 | 131 | +50% chance de mitigação após golpe forte |
| Titanium Bones | Esqueleto | 5 | 136 | carga; preenche espaço barato |
| Reflex Tuner | Sistema nervoso | 5 | 141 | tempo lento com vida baixa |
| Synaptic Accelerator | Sistema nervoso | 5 | 146 | tempo lento ao ser detectado |
| Heal-On-Kill | Circulatório | 10 | 156 | cura por abate |
| Camillo RAM Manager | Córtex frontal | 8 | 164 | recupera RAM quando fica baixa |
| Shock-n-Awe | Tegumentar | 20 | 184 | — |

**Armas:** Monofio (cibernética de braço); Prototype: Shingen Mark V (submetralhadora smart); Fenrir (submetralhadora power incendiária).
**Hacks:** No Monofio: Cyberware Malfunction (carregar o golpe envia de graça com Liberação). Fila: Cyberware Malfunction → Synapse Burnout (finaliza elites).

**Ciclo de combate:** Golpe carregado envia Malfunction → golpes normais espalham com Túnel de dados → fila de Combate → finalizador devolve vida e RAM.
**Ponto fraco:** Fica no meio do combate; precisa de Phantom Liberty para o núcleo do Relic.
**Variações:** Militech Paraline troca efeitos do Rippler por dano elétrico em Turbinagem.


## 6. Árvores de vantagens

Nomes em pt-BR extraídos do planejador oficial. "Requer" exige o último rank do nó anterior.

### Corpo

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | Analgésico (Painkiller) | — | todas | regenera vida lentamente em combate |
| 4 | 1 | Vício em velocidade (Speed Junkie) | Analgésico | todas | +60% regeneração correndo |
| 4 | 1 | Duro na queda (Comeback Kid) | Analgésico | todas | +1% regeneração por 1% de vida faltante |
| 4 | 1 | Exército de uma pessoa só (Army of One) | Analgésico | todas | +10% regeneração por inimigo próximo |
| 4 | 1 | Vício em endorfina (Dorph-head) | Analgésico | todas | item de vida ou Bomba de sangue dá +100% chance de mitigação por 2 s |
| 4 | 1 | Estrada da fúria (Fury Road) | — | todas | colisão: +50% dano ao alvo, -50% ao seu carro |
| 9 | 2 | Morre! Morre! Morre! (Die! Die! Die!) | — | escopetas e metralhadoras | N1 +12,5% crítico com vigor baixo; N2 cadência e manejo melhoram sem vigor |
| 9 | 1 | Balé de balas (Bullet Ballet) | Morre! Morre! Morre! | escopetas e metralhadoras | -25% dispersão em movimento |
| 9 | 1 | Não para, não para, não (Don't Stop Me Now) | Morre! Morre! Morre! | escopetas e metralhadoras | abaixo de 33% de vigor: +15% chance e +5% força de mitigação |
| 9 | 1 | Como uma pena (Like a Feather) | Morre! Morre! Morre! | escopetas e metralhadoras | sem penalidade de movimento com armas pesadas |
| 9 | 2 | Demolição (Wrecking Ball) | — | contundentes | N1 -15% vigor; N2 investida bloqueando |
| 9 | 1 | Mata-moscas (Fly Swatter) | Demolição | contundentes | -40% dano à distância ao bloquear |
| 9 | 1 | Absorção cinética (Kinetic Absorption) | Demolição | contundentes | bloquear dá +10% vigor e +30% dano por 5 s |
| 9 | 1 | Bate-volta (Clapback) | Demolição | contundentes | contra-ataques derrubam ou atordoam |
| 9 | 1 | Descoberta (Breakthrough) | Demolição | contundentes | ataque forte: -40% armadura do alvo por 7 s |
| 15 | 3 | Obliteração espontânea (Spontaneous Obliteration) | Morre! Morre! Morre! | escopetas e metralhadoras | N1 +12,5% crítico sem vigor; N2 +10% dano perto; N3 chance de obliterar (máx. 20%) |
| 15 | 1 | Descarga de sangue (Rush of Blood) | Obliteração espontânea | escopetas e metralhadoras | +20% recarga por 8 s após desmembrar |
| 15 | 1 | Rompe-crânio (Skullcracker) | Obliteração espontânea | escopetas e metralhadoras | coronhada até +200% sem vigor |
| 15 | 1 | Sinistro (Dread) | Obliteração espontânea | escopetas e metralhadoras | -15% armadura inimiga; desmembrar espalha |
| 15 | 1 | Carnificina cara a cara (Close-quarters Carnage) | Obliteração espontânea | escopetas e metralhadoras | +chance de obliterar de perto (máx. 10%) |
| 15 | 1 | Sede de sangue (Bloodlust) | Descarga de sangue; Jamanta | escopetas e metralhadoras | +50 adrenalina ao desmembrar |
| 15 | 3 | Descarga de adrenalina (Adrenaline Rush) | Analgésico | todas | N1 +35 vida; N2 +20% regeneração; N3 itens de vida e Bomba de sangue dão adrenalina de 30% da vida (teto 50%) |
| 15 | 1 | Mente calma (Calm Mind) | Descarga de adrenalina | todas | adrenalina demora +3 s para cair |
| 15 | 1 | Jamanta (Juggernaut) | Descarga de adrenalina | todas | com adrenalina: +20% velocidade e +10% dano |
| 15 | 1 | Força irrefreável (Unstoppable Force) | Descarga de adrenalina | todas | com adrenalina: imune a derrubada, cegueira e lentidão |
| 15 | 1 | Efeito cascata (Ripple Effect) | Mente calma; Pós-choque | contundentes | +15% vida por inimigo atingido pelo Tremor |
| 15 | 3 | Tremor (Quake) | Demolição | contundentes | N1 -15% vigor; N2 +20% velocidade; N3 golpe no chão em área |
| 15 | 1 | Epicentro (Epicenter) | Tremor | contundentes | Tremor no ar escala com a queda |
| 15 | 1 | Pós-choque (Aftershock) | Tremor | contundentes | +30 vigor por inimigo atingido |
| 20 | 1 | Lacerar e rasgar (Rip and Tear) | Obliteração espontânea | escopetas e metralhadoras | alternar escopeta e coronhada: +100% dano no próximo golpe |
| 20 | 1 | Massacre (Onslaught) | Obliteração espontânea | escopetas e metralhadoras | +20% munição por abate com metralhadora leve |
| 20 | 1 | Sacrifício e ganho (Pain to Gain) | Descarga de adrenalina | todas | com adrenalina: +20% recarga do item de vida por abate |
| 20 | 1 | Finalizador: arremesso brutal (Finisher: Savage Sling) | Tremor | contundentes | finalizador; cura 20% |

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
| 9 | 1 | Trilha-oculto (Shadowrunner) | Exploração integrada | todas | neutralização corpo a corpo zera o rastreio |
| 9 | 1 | Recirculação (Recirculation) | Especulação; Sub-rotinas de precisão | inteligentes | abate com arma inteligente: +2 RAM e 50% da RAM no alvo |
| 9 | 2 | Especialista em aquisição (Acquisition Specialist) | — | inteligentes | N1 +10% mira; N2 trava mais rápida e recarga não perde a trava |
| 9 | 1 | Sem escapatória (No Escape) | Especialista em aquisição | inteligentes | acertar renova a trava |
| 9 | 1 | Sub-rotinas de precisão (Precision Subroutines) | Especialista em aquisição | inteligentes | +2% precisão por RAM máxima |
| 15 | 3 | Aceleração sequencial (Queue Acceleration) | Hack sequencial | todas | N1 +1 RAM; N2 -1 RAM em dispositivos; N3 fila de 3 |
| 15 | 1 | Hack_raiz sequencial (Queue Hack_Root) | Aceleração sequencial | todas | -1 RAM no primeiro hack de cada categoria a partir do segundo da fila |
| 15 | 1 | Prioridade sequencial (Queue Prioritization) | Aceleração sequencial | todas | +50% carregamento do primeiro hack |
| 15 | 1 | Finalizador: eletrizante (Finisher: Live Wire) | Aceleração sequencial | todas | finalizador do Monofio: 15% vida e 5 RAM |
| 15 | 1 | Daemon sangrento (Blood Daemon) | Hack_raiz sequencial; Sublimação | todas | em Turbinagem: +40 vida por hack na fila ao abater |
| 15 | 3 | Turbinagem (Overclock) | Exploração integrada | todas | N1 +10% recuperação; N2 +10% dano de hack; N3 hackeia sem RAM por 14 s, pagando 10 de vida por RAM (recarga 30 s) |
| 15 | 1 | Corrida contra a mente (Race Against Mind) | Turbinagem | todas | até +50% dano de hack com vida baixa |
| 15 | 1 | Sublimação (Sublimation) | Turbinagem | todas | em Turbinagem, recuperar RAM cura |
| 15 | 1 | Pico de energia (Power Surge) | Turbinagem | todas | ativar Turbinagem cura 5x a RAM máxima |
| 15 | 3 | Transferência de mira (Target Lock Transfer) | Especialista em aquisição | inteligentes | trava preservada ao trocar de arma ou soltar a mira |
| 15 | 1 | Prisma de alvos (Targeting Prism) | Transferência de mira | inteligentes | +1 alvo simultâneo |
| 15 | 1 | Velocidade terminal (Terminal Velocity) | Transferência de mira | inteligentes | projétil mais rápido após abate |
| 20 | 1 | Domínio sequencial (Queue Mastery) | Aceleração sequencial | todas | fila de 4; último hack custa -50% RAM; +15% dano com fila travada |
| 20 | 1 | Transbordamento (Spillover) | Turbinagem | todas | em Turbinagem: 50% de chance de espalhar o hack |
| 20 | 1 | Sinergia inteligente (Smart Synergy) | Turbinagem; Transferência de mira | inteligentes | em Turbinagem: trava instantânea e +25% em alvo hackeado |

### Habilidade Técnica

| Atrib. | Ranks | Vantagem | Requer (no último rank) | Vale para | Efeito |
|---|---|---|---|---|---|
| 4 | 1 | Sede de guerra (Glutton for War) | — | todas | +5% recarga de itens de vida e granadas por abate |
| 4 | 1 | Transfusão (Transfusion) | Sede de guerra | todas | +30% cura na última carga |
| 4 | 1 | Primeiros socorros (First Aid) | Sede de guerra | todas | +15% recarga com 1 carga gasta |
| 4 | 1 | Automaníaco (Gearhead) | — | todas | +33% vida do veículo; armas do veículo +25% |
| 9 | 2 | Aberração da vida (Health Freak) | Sede de guerra | todas | N1 +8% recarga; N2 +1 carga de item de vida |
| 9 | 1 | Sobras de demolição (Demolitions Surplus) | Aberração da vida | todas | +1 carga de granada |
| 9 | 1 | Tempo emprestado (Borrowed Time) | Aberração da vida | todas | abate com menos de 25% de vida e sem cargas devolve 1 item |
| 9 | 1 | Médico de campo (Field Medic) | Aberração da vida | todas | cura 15% mais rápida |
| 9 | 1 | Vai com tudo (Coming in Hot) | Aberração da vida | todas | +50% recarga de granada sem cargas |
| 9 | 2 | Tudo cibernético (All Things Cyber) | — | todas | N1 +10% modificadores; N2 -20% custo em Esqueleto e Tegumentar |
| 9 | 1 | Atualização de driver (Driver Update) | Tudo cibernético | todas | cada cibernética ganha 1 modificador |
| 9 | 1 | Punk revitalizado (Renaissance Punk) | Tudo cibernético | todas | +4 de capacidade por atributo em 9 ou mais |
| 9 | 1 | Dia de sorte (Lucky Day) | Tudo cibernético | todas | +25% componentes ao saquear |
| 9 | 1 | Constituição do cromo (Chrome Constitution) | Tudo cibernético | todas | -5% dano recebido com Esqueleto e Tegumentar completos |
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
| 15 | 3 | Raio (Bolt) | — | Tech | N1 +20% carga; N2 +15% dano carregado; N3 Raio: soltar pouco antes da carga total, +30% dano |
| 15 | 1 | Em carga (In Charge) | Raio | Tech | arma carregada não dispara sozinha |
| 15 | 1 | Relógio interno (Internal Clock) | Raio | Tech | janela maior para o Raio |
| 15 | 1 | Estado de choque (Shock Value) | Raio | Tech | Raio ignora armadura |
| 15 | 1 | Tempestade de raios (Lightning Storm) | Raio | Tech | +10% carga por Raio, até 3 vezes |
| 20 | 1 | Bomba relógio (Ticking Time Bomb) | Piromania; Licença cromática | todas | ativar sistema operacional solta PEM; -50% dano recebido carregando |
| 20 | 1 | Edgerunner | Licença cromática | todas | excede a capacidade em até 50 (-0,5% vida por ponto); Fúria: +10% dano, +30% chance e +50% dano crítico |
| 20 | 1 | Reação em cadeia (Chain Lightning) | Raio | Tech | Raio elétrico atinge até 3 inimigos próximos |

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
| 9 | 2 | Foco (Focus) | — | pistolas, revólveres e fuzis de precisão | N1 +10% dano na cabeça; N2 mirar com vigor cheio: 2,5 s sem gastar vigor |
| 9 | 1 | Mano a mano (Head to Head) | Foco | pistolas, revólveres e fuzis de precisão | abate renova o Foco |
| 9 | 1 | Recarregue e repita (Rinse and Reload) | Foco | pistolas, revólveres e fuzis de precisão | abate mirando acelera a próxima recarga |
| 9 | 1 | Rojão! (Pull!) | Foco | pistolas, revólveres e fuzis de precisão | acertar granadas no ar |
| 9 | 1 | Molezinha (No Sweat) | Foco | pistolas, revólveres e fuzis de precisão | -50% do custo final do Foco por abate |
| 9 | 1 | Respiração profunda (Deep Breath) | Mano a mano | pistolas, revólveres e fuzis de precisão | tempo 25% mais lento em Foco |
| 9 | 2 | Treta em dobro (Double Trouble) | — | pistolas/revólveres | N1 duas pistolas ou revólveres Power, -37,5% dano cada; N2 rajada dupla |
| 9 | 1 | Duas mãos direitas (Two Right Hands) | Treta em dobro | pistolas/revólveres | menos recuo, dispersão e vigor com duas armas |
| 9 | 1 | Tequila tripla (Triple Tequila) | Treta em dobro | pistolas/revólveres | +10% chance de mitigação por abate, até 3 vezes |
| 9 | 1 | Pitada de amor (Splash of Love) | Treta em dobro | pistolas/revólveres | rajada dupla +50% cadência |
| 9 | 1 | Desce dois, desce mais (Keep 'Em Comin') | Treta em dobro | pistolas/revólveres | vigor por abate com duas armas |
| 9 | 2 | Picada de escorpião (Scorpion Sting) | — | arremesso | N1 -15% retorno; N2 crítico ou cabeça aplica veneno |
| 9 | 1 | Corrosão (Corrosion) | Picada de escorpião | arremesso | veneno em robôs, drones e torretas |
| 9 | 1 | Neurotoxina (Neurotoxin) | Picada de escorpião | arremesso | veneno também sangra e impede corrida |
| 9 | 1 | Absorção de toxina acelerada (Accelerated Toxin Absorption) | Picada de escorpião | arremesso | consome o veneno em dano imediato |
| 9 | 1 | Parasita (Parasite) | Picada de escorpião | arremesso | +15 vida em crítico ou cabeça |
| 15 | 3 | Mira certeira (Deadeye) | Foco | pistolas, revólveres e fuzis de precisão | N1 +10% cabeça; N2 -25% vigor; N3 acima de 85% de vigor: +25% cabeça e sem dispersão |
| 15 | 1 | Saque rápido (Quick Draw) | Mira certeira | pistolas, revólveres e fuzis de precisão | +30% troca de arma; +30% vigor ao trocar em combate |
| 15 | 1 | Matar ou morrer (High Noon) | Mira certeira | pistolas, revólveres e fuzis de precisão | abate na cabeça: +35% recarga e tempo lento recarregando |
| 15 | 1 | Disparo longo (Long Shot) | Mira certeira | pistolas, revólveres e fuzis de precisão | dano total a qualquer distância |
| 15 | 1 | Morte à distância (California Reaper) | Mira certeira | pistolas, revólveres e fuzis de precisão | +30% vigor por abate na cabeça |
| 15 | 1 | Sumiço (Vanishing Act) | Morte rasteira | todas | Camuflagem óptica ativa ao deslizar ou correr agachado |
| 15 | 3 | Ninjutsu | — | todas | N1 +15% velocidade agachado; N2 +15% chance de mitigação; N3 correr agachado |
| 15 | 1 | Serpentina (Serpentine) | Ninjutsu | todas | +30% chance de mitigação correndo agachado |
| 15 | 1 | Morte rasteira (Creeping Death) | Ninjutsu | todas | abate furtivo: +15% vida e vigor |
| 15 | 1 | Avanço shinobi (Shinobi Sprint) | Ninjutsu | todas | -75% vigor correndo agachado em combate |
| 15 | 1 | Salto de predador (Pounce) | Finalizador: misericórdia | arremesso | finaliza de mais longe |
| 15 | 3 | Malabarista (Juggler) | Picada de escorpião | arremesso | N2 +20% cabeça; N3 abate zera a recarga dos arremessos |
| 15 | 1 | Passar adiante (Pay It Forward) | Malabarista | arremesso | +200% no primeiro golpe após recuperar a faca |
| 15 | 1 | Finalizador: misericórdia (Finisher: Act of Mercy) | Malabarista | arremesso | finalizador; ativa Malabarista; cura 25% |
| 15 | 1 | Mão leve (Sleight of Hand) | Malabarista | arremesso | +20% dano crítico por Malabarista, até 5 vezes |
| 20 | 1 | Nervos de tungstênio (Nerves of Tungsten-Steel) | Mira certeira | pistolas, revólveres e fuzis de precisão | crítico garantido na cabeça; até +25% com a distância (revólver e fuzis, não pistola) |
| 20 | 1 | Correr e atirar (Run 'N' Gun) | Mira certeira | pistolas/revólveres | pistola: atirar sem mirar não gasta vigor |
| 20 | 1 | Estilo acima de substância (Style Over Substance) | Ninjutsu; Malabarista | arremesso | crítico garantido em arremesso correndo agachado, deslizando ou avançando |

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

Custo de capacidade, igual em todos os tiers. * = icônica. Terceiro espaço de Esqueleto: Licença cromática 3/3. Segundo espaço de Mãos: Ambidestria.

| Espaço (quantidade) | Itens e custo de capacidade |
|---|---|
| Sistema operacional (1) | Arasaka Shadow 14; BioDyne Berserk 20; Biotech Σ 16; Chrome Compressor* 0; Dynalar Sandevistan 18; Militech Apogee* 44; Militech Berserk* 35; Militech Canto* 33; Militech Falcon* 39; Militech Paraline 14; Moore Tech Berserk 12; NetWatch Netdriver* 25; QianT Warp Dancer 14; Raven Microcyber 20; Tetratronic Rippler 16; Zetatech Berserk 16; Zetatech Sandevistan 20 |
| Córtex frontal (3) | Axolotl* 48; Bioconductor 16; Camillo RAM Manager 8; COX-2 Cybersomatic Optimizer* 50; Ex-Disk 10; Kerenzikov Boost System 3; Mechatronic Core 5; Memory Boost 18; Newton Module 14; Quantum Tuner* 45; RAM Reallocator* 40; RAM Upgrade 8; Self-ICE 5 |
| Braços (1) | Gorilla Arms 8; Mantis Blades 8; Monowire 8; Projectile Launch System 8; Electrifying Monowire 8 |
| Esqueleto (2) | Bionic Joints 8; Dense Marrow 16; Epimorphic Skeleton 40; Feen-X 16; Kinetic Frame 16; Para Bellum 25; RAM Recoup 14; Rara Avis* 45; Scar Coalescer 20; Scarab 14; Spring Joints 16; Titanium Bones 6; Universal Booster 25 |
| Sistema nervoso (3) | Adrenaline Converter 6; Adreno-trigger* 20; Atomic Sensors 5; Deep-field Visual Interface* 40; Kerenzikov 12; NeoFiber 14; Reflex Tuner 5; Revulsor* 35; Stabber 12; Synaptic Accelerator 5; Tyrosine Injector 8; Visual Cortex Support 20 |
| Tegumentar (3) | Carapace 16; Cellular Adapter 10; Chitin* 50; Cogito Lattice 12; Countershell 12; Defenzikov 20; Nano-plating 20; Optical Camo 20; Pain Editor 35; Painducer 30; Peripheral Inverse* 30; ProxiShield 10; RangeGuard 14; Shock-n-Awe 25; Subdermal Armor 5 |
| Rosto (1) | Kiroshi Clairvoyant Optics 8; Kiroshi Cockatrice Optics* 30; Kiroshi Doomsayer Optics 2; Kiroshi Sentry Optics 2; Kiroshi Stalker Optics 2; Kiroshi The Oracle Optics 10 |
| Mãos (1) | Ballistic Coprocessor 2; Handle Wrap 8; Immovable Force* 35; Microgenerator 9; Shock Absorber 12; Smart Link 4 |
| Circulatório (3) | Adrenaline Booster 14; Biomonitor 14; Black Mamba 16; Blood Pump 15; Clutch Padding 12; Electromag Recycler* 40; Feedback Circuit 14; Heal-On-Kill 10; Isometric Stabilizer* 40; Microrotors 12; Second Heart 30; ThreatEvac 5 |
| Pernas (1) | Fortified Ankles 6; Jenkins' Tendons 6; Leeroy Ligament System* 8; Lynx Paws 5; Reinforced Tendons 8 |

**Ciberdeques no tier máximo:** Tetratronic Rippler 20 de RAM e 8 espaços; NetWatch Netdriver 13 e 8; Militech Canto 10 e 4 (libera Blackwall Gateway); Arasaka Shadow, Biotech Σ, Militech Paraline e Raven Microcyber 9 e 8. A RAM do Rippler diverge entre fontes: 13 no T5 e 20 no T5++, já com o bônus próprio.

## 8. Hacks rápidos

RAM por tier. T5+ = variante icônica.

| Hack | Categoria | RAM | Efeito que importa |
|---|---|---|---|
| Overheat | Combate | T1 3, T2 4, T3 6, T4 7, T5 9 | fogo; derrete armadura a partir do T4 |
| Short Circuit | Combate | T1 3, T2 4, T3 5, T4 7, T5 10 | elétrico; forte contra máquinas; escala com Cyberware Malfunction |
| Contagion | Combate | T2 5, T3 6, T4 9, T5 12 | veneno que se espalha; explode com fogo; inútil em máquinas |
| Synapse Burnout | Combate | T3 10, T4 14, T5 16 | +10% por RAM gasta; dobra em Turbinagem |
| Reboot Optics | Controle | T1–2 2, T3 5, T4–5 7 | cega; +15% a +30% de dano na cabeça a partir do T3 |
| Cyberware Malfunction | Controle | T2 3, T3–5 4 | desliga cibernética; aumenta todo dano por carga |
| Cripple Movement | Controle | T2 3, T3 4, T4–5 6 | imobiliza |
| Weapon Glitch | Controle | T2 3, T3 4, T4–5 6 | trava ou destrói a arma |
| Ping | Discreto | T1–2 4, T3–4 5, T5 7, T5+ 4 | revela rede; T5 permite hackear dispositivos através de paredes |
| Bait | Discreto | T1 2, T2–3 3, T4–5 4 | atrai o alvo |
| Request Backup | Discreto | T2–3 3, T4 4, T5 6, T5+ 3 | chama aliados do alvo |
| Memory Wipe | Discreto | T3 8, T4 10, T5 32 | **fique no T4**: torna a fila irrastreável; o T5 triplica o custo |
| Sonic Shock | Discreto | T2 3, T3 4, T4 5, T5 6, T5+ 2 | T5: desmaia alvo sob Memory Wipe e Reboot Optics |
| Cyberpsychosis | Supremo | 22 | alvo ataca aliados; custo cai com Cyberware Malfunction |
| Suicide | Supremo | 24 | custo cai após finalizador corpo a corpo |
| System Collapse | Supremo | 28 | silencioso e sem rastreio |
| Detonate Grenade | Supremo | 24 | explode a granada do alvo |
| Blackwall Gateway | Supremo | 12 | só com Militech Canto |

## 9. Armas icônicas

| Arma | Tipo | Como obter | Disponibilidade |
|---|---|---|---|
| Overwatch | Fuzil de alta precisão Power, silenciado | Presente da Panam após Riders on the Storm | não perdível |
| Rasetsu | Fuzil de alta precisão Tech | You Know My Name, no ninho de atirador do Black Sapphire | Phantom Liberty; não perdível |
| Breakthrough | Fuzil de alta precisão Tech | Projeto de fabricação: Olga Longmead, atividade New Boss, New Rules | não perdível |
| O'Five | Fuzil de alta precisão Power explosivo | Fazer Buck apostá-lo em Beat on the Brat: Arroyo | não perdível |
| Borzaya | Fuzil de alta precisão Power incendiário | Suprimento aéreo perto do Brave Atlas, em Dogtown | Phantom Liberty |
| Sparky | Fuzil de alta precisão Power elétrico | Base Scavenger com nave no telhado, em Terra Cognita | Phantom Liberty |
| Widow Maker | Fuzil de precisão Tech | Saquear Nash em Ghost Town ou Queen of the Highway | não perdível |
| Her Majesty | Pistola Power silenciada | Alex entrega em Get It Together | Phantom Liberty; durante a missão |
| Malorian Arms 3516 | Pistola Power | Tirar de Grayson em Chippin' In | não perdível |
| La Chingona Dorada | Par de pistolas Power | Ofrenda de Jackie após Heroes; enviar Jackie para casa | depende de escolha; Herold vende |
| Pride | Pistola Power | Final da Rogue, Knockin' on Heaven's Door | só em final específico |
| Kongou | Pistola Power | Criado-mudo de Yorinobu em The Heist | perdível; Herold vende |
| Dying Night | Pistola Power | Wilson, em The Gun | não perdível |
| Genjiroh | Pistola Smart | Andar 21 em Play It Safe (código 2906) ou Arasaka Estate | não perdível |
| Archangel | Revólver Power | Presente do Kerry após A Like Supreme | não perdível |
| Amnesty | Revólver Power | Desafio das garrafas do Cassidy em We Gotta Live Together | só no final da Panam |
| Ol' Reliable | Revólver Power com mira | Ficar do lado de Bree e matar Dante em Shot by Both Sides | Phantom Liberty; escolha |
| Comrade's Hammer | Revólver Tech | Projeto de fabricação: Darius Miles, atividade na Hargreaves Street (Arroyo) | não perdível |
| Mancinella | Revólver Power | Mr. Hands entrega em Run This Town | Phantom Liberty |
| Fenrir | Submetralhadora Power incendiária | Esconderijo Maelstrom, missão dos monges (Losing My Religion) | não perdível |
| Prototype: Shingen Mark V | Submetralhadora Smart | Contêiner 667 no Arasaka Industrial Park | não perdível |
| Yinglong | Submetralhadora Smart com PEM | Projeto de fabricação: Denzel Cryer, atividade em Wellsprings | não perdível |
| Pizdets | Submetralhadora Smart | Boris Ribakov no trabalho Spy in the Jungle | Phantom Liberty |
| Chesapeake | Submetralhadora Smart | Suprimentos aéreos de Dogtown a partir do nível 41 | Phantom Liberty |
| Problem Solver | Submetralhadora Power | Guarda Wraith no portão do acampamento, Riders on the Storm | não perdível |
| Buzzsaw | Submetralhadora Power | Projeto: atividade atrás da medicânica de Northside | não perdível |
| Raiju | Submetralhadora Tech | Esconderijo de Ross Ulmer, atividade Kress Street | Phantom Liberty |
| Hercules 3AX | Fuzil de assalto Smart | Depósito no trabalho Roads to Redemption | Phantom Liberty |
| Psalm 11:6 | Fuzil de assalto Power | Projeto: Tom Ayer, atividade Just Say No | não perdível |
| Carmen | Fuzil de assalto Power | Ajudar Paco em Balls to the Wall | Phantom Liberty; escolha |
| Prejudice | Fuzil de assalto Power | Arsenal do Afterlife em For Whom the Bell Tolls | só no final da Rogue |
| Ba Xing Chong | Escopeta Smart | Projeto no cofre de Adam Smasher, no Ebunike | pós-jogo |
| Guts | Escopeta Power | Arbusto no Memorial Park | não perdível |
| Sovereign | Escopeta Power de cano duplo | Projeto: Shinobu Imai, atividade Modern Labor Market (Japantown) | não perdível |
| Order | Escopeta Tech de cano duplo | Herold Lowe, no EBM Petrochem Stadium | Phantom Liberty |
| Bloody Maria | Escopeta Power | Concluir todos os trabalhos de El Capitán | não perdível |
| Dezerter | Escopeta Power de cano duplo | Poupar Rinder em The Man Who Killed Jason Foreman; garagem 1975 | Phantom Liberty; escolha |
| The Headsman | Escopeta Power | Projeto: minotauro Militech, atividade em North Oak | não perdível |
| Byakko | Katana | Concluir todos os trabalhos da Wakako | não perdível |
| Errata | Katana térmica | Alto-forno em Disasterpiece | não perdível |
| Satori | Katana | Veículo aéreo de Saburo, telhado do Konpeki, The Heist | perdível; Herold vende |
| Scalpel | Katana | Recompensa de Big in Japan | não perdível |
| Nehan | Faca | Corpo de Saburo em The Heist | perdível |
| Headhunter | Faca de arremesso | Vendedor corpo a corpo de West Wind Estate | não perdível |
| Blue Fang | Faca de arremesso | Vendedor corpo a corpo de Jackson Plains | não perdível |
| Sasquatch's Hammer | Martelo | Sasquatch em I Walk the Line | não perdível |
| Gold-Plated Baseball Bat | Taco | Piscina do Denny em Second Conflict | perdível |
| Murphy's Law | Contundente de uma mão | Rota da Songbird: Albert Murphy em Firestarter | Phantom Liberty; escolha |

Overwatch e Her Majesty já vêm silenciadas: ativam Instinto assassino. Herold Lowe, em Dogtown, vende várias icônicas perdidas (Phantom Liberty).

## 10. Veículos

Velocidade medida em reta na versão 2.3, sem medir curva. Dirigibilidade é relato de jogadores e varia; opiniões anteriores à 2.0 sobre Javelina e Coyote não valem mais sem teste.

| Veículo | Final (mph) | Dirigibilidade relatada | Obtenção |
|---|---|---|---|
| Yaiba ARV-Q340 "Semimaru" | 210 | rápido e de reação direta; bom para derrapar | Atualização 2.3; missão após The Hunt e The Beast in Me |
| Rayfield Caliburn (e Murkmobile, Mordred) | 210 | maior final e aceleração; freios criticados por parte dos jogadores | Murkmobile grátis após Ghost Town; Mordred na missão Freedom |
| Rayfield Aerondight "Guinevere" | 191 | direção e freios elogiados; costuma ser vista como mais controlável que o Caliburn | Compra |
| Quadra Type-66 "Javelina" | 196 | preferida antiga; parte dos jogadores relata piora no asfalto após a 2.0 | Compra; forte em terra |
| Mizutani Shion "Coyote" | 187 | mesma ressalva da Javelina após a 2.0 | Compra; forte em terra |
| Herrera Outlaw / Weiler | 183 | citado por várias fontes como o melhor controle na cidade | Compra; Weiler na missão Baby Let Me Take You |
| Mizutani Shion MZ2 | 175 | direção elogiada por uma fonte; barato | Compra |
| Quadra Turbo-R V-Tech | 173 | sem relato nas fontes consultadas | Sex on Wheels |
| Quadra Type-66 640 TS | 158 | sem relato nas fontes consultadas | Compra |
| Porsche 911 Turbo (930) | 155 | comportamento previsível, final menor | Grátis em Chippin' In |

Para quem prioriza controle: teste primeiro Herrera Outlaw, Rayfield Guinevere e Mizutani Shion MZ2.

## 11. Boas práticas

**Começo e progressão**
- Leve um atributo a 9 e depois a 15 antes de espalhar pontos; o segundo destino mais citado é Habilidade Técnica 9 (Tudo cibernético e Punk revitalizado).
- Vantagens são redistribuíveis fora de combate; atributos, só uma vez. Teste com vantagens, decida com atributos.
- Suba as cinco habilidades ao nível 35: são 10 pontos de vantagem.
- Invada todo ponto de acesso: rende componentes e hacks.
- Compre Memory Wipe entre os níveis 30 e 39, enquanto os vendedores oferecem o T4.

**Cibernética**
- Melhore a cada troca de tier (10, 20, 30, 40): a armadura perde efeito com o nível.
- Preencha espaços vazios com itens baratos (Subdermal Armor, Titanium Bones, Reflex Tuner, Synaptic Accelerator) para ativar Ciborgue e Constituição do cromo.
- Edgerunner antes do nível 60 cobra vida; compense com Epimorphic Skeleton.

**Combate**
- Mira certeira só vale acima de 85% de vigor: recupere com Morte à distância e Saque rápido, e atire menos vezes.
- Builds de escopeta funcionam ao contrário: ganham com vigor baixo.
- Nervos de tungstênio não vale para pistola; Correr e atirar só vale para pistola.
- Treta em dobro só aceita pistolas e revólveres Power e reduz o dano de cada arma em 37,5%.

## 12. Divergências e lacunas

| Tema | O que as fontes dizem | Uso nesta base |
|---|---|---|
| Fragmentos de vantagem | 13 ou 14 | aceitar o número que o jogador informar |
| Atirador de precisão no ranking | Alcast A, Gamestegy B, G2A 8º de 10 | não ranquear; explicar limites |
| Fuzil de assalto | Alcast A, Gamestegy C | mostrar as duas leituras |
| Teto da armadura | 50% ou 59% | 59%, com ressalva |
| Escopeta, precisão e Tech | só 2 fontes completas cada | confiança baixa; buscar mais fontes primeiro |

Não confirmados: nomes em pt-BR de armas, cibernéticas e hacks; custo por tier de melhorias; dirigibilidade medida; conteúdo falado dos vídeos; Reddit (bloqueado para leitura automática); Instagram e TikTok (não pesquisados).

**Correções sobre o DRAFT.md:** Raio (Bolt) tem 3 ranks e só depois abre Em carga, Relógio interno, Estado de choque e Tempestade de raios; a sequência antiga comprava 1. Especulação, anti-CAI e Sobrecarga de sistema exigem Exploração integrada 2/2, como o jogador observou. Contra-hack, Reciclagem de dados e Ciclo de resposta exigem Hack sequencial 2/2.
