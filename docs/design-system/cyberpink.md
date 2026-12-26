# Cyberpink

Interface de equipamento de rua: superfícies escuras cor de ameixa, rosa como marca, amarelo ácido para agir. Identidade própria, inspirada no gênero, sem logotipo, arte ou elementos visuais do jogo.

## Princípios

1. **O dado é a imagem.** Radar, pinos de atributo e barra de capacidade ocupam o lugar de ilustração.
2. **Amarelo é ação ou escolha.** Botão principal, arquétipo ou classe de arma selecionados e projeção de atributo. Nada mais.
3. **Cada atributo tem uma cor**, igual no radar, nos pinos, no roteiro e na árvore.
4. **Canto cortado é a forma da marca.** Um corte por peça; nunca arredondar.

## Tokens

| Grupo | Tokens | Uso |
|---|---|---|
| Fundo | `--night`, `--panel`, `--panel-high`, `--line` | página, painel, controle, divisória |
| Texto | `--ink`, `--ink-soft`, `--ink-inverse` | principal, apoio, sobre rosa ou amarelo |
| Marca | `--pink`, `--acid`, `--cyan` | topo e aba ativa; ação e escolha; link e medida |
| Estado | `--ok`, `--warning` | salvo; erro |
| Atributos | `--body`, `--reflexes`, `--intelligence`, `--technique`, `--moral`, `--relic` | sempre junto do nome do atributo |
| Tipo | `--title` (Saira Condensed), `--text` (Saira) | títulos e números; corpo |
| Espaço | `--s1` 4 a `--s6` 40 px | múltiplos fixos |
| Forma | `--cut` 14 px, `--cut-s` 8 px | painel e carta; botão e selo |

## Componentes

| Classe | Papel |
|---|---|
| `.header`, `.saved` | cabeçalho e estado do arquivo |
| `.panel`, `.card` | superfície grande e pequena |
| `.attribute`, `.pins`, `.radar` | edição e leitura dos atributos; pino alto = faixa 4, 9, 15, 20 |
| `.archetype`, `.chip` | escolha de arquétipo e de até 2 classes de arma |
| `.tabs` | navegação do plano |
| `.item`, `.ranks` | passo do roteiro; uma barra inclinada por ponto gasto |
| `.bar`, `.cost` | capacidade cibernética |
| `.button`, `.button.quiet` | uma ação principal por vista |
| `.notice` | ressalva; começa com a conclusão em negrito |

## Regras

- Contraste mínimo de 4,5:1. Alvos de 44 px. Foco sempre visível em amarelo.
- Texto em caixa normal, frases curtas, sem gíria.
- Vantagens em pt-BR com o inglês ao lado, em `.note`. Item sem tradução confirmada fica em inglês.
- Sem animação decorativa.

## Valores

### Cores

| Nome | Valor | Uso |
|---|---|---|
| `--night` | `#120a16` | Fundo da página. |
| `--panel` | `#1d1224` | Superfície de painel e carta. |
| `--panel-high` | `#2a1a33` | Controles, arquétipo não selecionado e trilhos. |
| `--ink` | `#faf1f8` | Texto principal sobre `night`, `panel` e `panel-high`. |
| `--ink-soft` | `#c9b2cd` | Texto de apoio sobre `night` e `panel`. |
| `--ink-inverse` | `#160a14` | Texto sobre `pink` e `acid`. |
| `--line` | `#4a2f57` | Divisórias; decorativa, não use para texto. |
| `--pink` | `#ff4d97` | Marca: topo, aba ativa, capacidade usada. |
| `--acid` | `#f2ea3c` | Ação principal, arquétipo escolhido, projeção e foco. |
| `--cyan` | `#43e0e4` | Links e medidas. |
| `--ok` | `#7fe39a` | Perfil salvo. |
| `--warning` | `#ff8a5c` | Erro ao salvar. |
| `--body` | `#ff7a5c` | Atributo Corpo. |
| `--reflexes` | `#f2ea3c` | Atributo Reflexos. |
| `--intelligence` | `#43e0e4` | Atributo Inteligência. |
| `--technique` | `#8fe36b` | Atributo Habilidade Técnica. |
| `--moral` | `#c69bff` | Atributo Moral. |
| `--relic` | `#ff4d97` | Árvore Relic. |

### Tipografia

| Nome | Família | Peso | Tamanho | Entrelinha |
|---|---|---|---|---|
| `mega` | Saira Condensed | 800 | 68px | 1.05 |
| `section` | Saira Condensed | 800 | 30px | 1.05 |
| `block` | Saira Condensed | 700 | 21px | 1.05 |
| `body-text` | Saira | 400 | 16px | 1.5 |
| `note` | Saira | 400 | 14px | 1.5 |

### Espaçamento

| Nome | Valor | Uso |
|---|---|---|
| `--s1` | 4px | Rótulo e campo. |
| `--s2` | 8px | Entre cartas pequenas. |
| `--s3` | 12px | Entre campos. |
| `--s4` | 16px | Interno de carta. |
| `--s5` | 24px | Interno de painel e colunas. |
| `--s6` | 40px | Entre seções. |

### Raio de canto

| Nome | Valor | Uso |
|---|---|---|
| `--radius-zero` | 0px | Todas as peças; a forma vem do canto cortado. |

### Corte

| Nome | Valor | Uso |
|---|---|---|
| `--cut` | 14px | Canto cortado de painel, carta e arquétipo. |
| `--cut-s` | 8px | Canto cortado de botão e selo. |

## Prévias dos componentes

### Tabs

Navegação entre as vistas do plano. A ativa usa `pink` com `ink-inverse`.

![Tabs](images/tabs.png)

### Attribute

Editor de atributo com 20 pinos. Pinos altos marcam as faixas 4, 9, 15 e 20; listrados mostram a projeção do plano.

![Attribute](images/attribute.png)

### Button

Botão de ação. Use um `.button` por vista; as demais ações usam `.button.quiet`. O rótulo diz o resultado.

![Button](images/button.png)

### Capacity

Barra de capacidade e cartas de cibernética. Carta `.out` indica o motivo de não caber.

![Capacity](images/capacity.png)

### Archetype

Escolha exclusiva de arquétipo, seguida de até 2 classes de arma em `.chip`. O selecionado fica amarelo; o texto passa a `ink-inverse`. `em` marca o sistema operacional no cartão e a classe sugerida no chip.

![Archetype](images/archetype.png)

### Step

Passo do roteiro. O número é o total de pontos gastos até ali; cada barra inclinada é um ponto.

![Step](images/step.png)
