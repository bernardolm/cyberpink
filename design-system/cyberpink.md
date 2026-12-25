# Cyberpink

Interface de equipamento de rua: superfícies escuras cor de ameixa, rosa como marca, amarelo ácido para agir. Identidade própria, inspirada no gênero, sem logotipo, arte ou elementos visuais do jogo.

## Princípios

1. **O dado é a imagem.** Radar, pinos de atributo e barra de capacidade ocupam o lugar de ilustração.
2. **Amarelo é ação ou escolha.** Botão principal, estilo selecionado e projeção de atributo. Nada mais.
3. **Cada atributo tem uma cor**, igual no radar, nos pinos, no roteiro e na árvore.
4. **Canto cortado é a forma da marca.** Um corte por peça; nunca arredondar.

## Tokens

| Grupo | Tokens | Uso |
|---|---|---|
| Fundo | `--noite`, `--painel`, `--painel-alto`, `--linha` | página, painel, controle, divisória |
| Texto | `--tinta`, `--tinta-suave`, `--tinta-inversa` | principal, apoio, sobre rosa ou amarelo |
| Marca | `--rosa`, `--acido`, `--ciano` | topo e aba ativa; ação e escolha; link e medida |
| Estado | `--ok`, `--alerta` | salvo; erro |
| Atributos | `--corpo`, `--reflexos`, `--inteligencia`, `--tecnica`, `--moral`, `--relic` | sempre junto do nome do atributo |
| Tipo | `--titulo` (Saira Condensed), `--texto` (Saira) | títulos e números; corpo |
| Espaço | `--e1` 4 a `--e6` 40 px | múltiplos fixos |
| Forma | `--corte` 14 px, `--corte-p` 8 px | painel e carta; botão e selo |

## Componentes

| Classe | Papel |
|---|---|
| `.topo`, `.salvo` | cabeçalho e estado do arquivo |
| `.painel`, `.carta` | superfície grande e pequena |
| `.atributo`, `.pinos`, `.radar` | edição e leitura dos atributos; pino alto = faixa 4, 9, 15, 20 |
| `.estilo` | escolha de estilo |
| `.abas` | navegação do plano |
| `.item`, `.ranks` | passo do roteiro; uma barra inclinada por ponto gasto |
| `.barra`, `.custo` | capacidade cibernética |
| `.botao`, `.botao.quieto` | uma ação principal por vista |
| `.aviso` | ressalva; começa com a conclusão em negrito |

## Regras

- Contraste mínimo de 4,5:1. Alvos de 44 px. Foco sempre visível em amarelo.
- Texto em caixa normal, frases curtas, sem gíria.
- Vantagens em pt-BR com o inglês ao lado, em `.nota`. Item sem tradução confirmada fica em inglês.
- Sem animação decorativa.

## Valores

### Cores

| Nome | Valor | Uso |
|---|---|---|
| `--noite` | `#120a16` | Fundo da página. |
| `--painel` | `#1d1224` | Superfície de painel e carta. |
| `--painel-alto` | `#2a1a33` | Controles, estilo não selecionado e trilhos. |
| `--tinta` | `#faf1f8` | Texto principal sobre noite, painel e painel-alto. |
| `--tinta-suave` | `#c9b2cd` | Texto de apoio sobre noite e painel. |
| `--tinta-inversa` | `#160a14` | Texto sobre rosa e acido. |
| `--linha` | `#4a2f57` | Divisórias; decorativa, não use para texto. |
| `--rosa` | `#ff4d97` | Marca: topo, aba ativa, capacidade usada. |
| `--acido` | `#f2ea3c` | Ação principal, estilo escolhido, projeção e foco. |
| `--ciano` | `#43e0e4` | Links e medidas. |
| `--ok` | `#7fe39a` | Perfil salvo. |
| `--alerta` | `#ff8a5c` | Erro ao salvar. |
| `--corpo` | `#ff7a5c` | Atributo Corpo. |
| `--reflexos` | `#f2ea3c` | Atributo Reflexos. |
| `--inteligencia` | `#43e0e4` | Atributo Inteligência. |
| `--tecnica` | `#8fe36b` | Atributo Habilidade Técnica. |
| `--moral` | `#c69bff` | Atributo Moral. |
| `--relic` | `#ff4d97` | Árvore Relic. |

### Tipografia

| Nome | Família | Peso | Tamanho | Entrelinha |
|---|---|---|---|---|
| `mega` | Saira Condensed | 800 | 68px | 1.05 |
| `secao` | Saira Condensed | 800 | 30px | 1.05 |
| `bloco` | Saira Condensed | 700 | 21px | 1.05 |
| `corpo-texto` | Saira | 400 | 16px | 1.5 |
| `nota` | Saira | 400 | 14px | 1.5 |

### Espaçamento

| Nome | Valor | Uso |
|---|---|---|
| `--e1` | 4px | Rótulo e campo. |
| `--e2` | 8px | Entre cartas pequenas. |
| `--e3` | 12px | Entre campos. |
| `--e4` | 16px | Interno de carta. |
| `--e5` | 24px | Interno de painel e colunas. |
| `--e6` | 40px | Entre seções. |

### Raio de canto

| Nome | Valor | Uso |
|---|---|---|
| `--raio-zero` | 0px | Todas as peças; a forma vem do canto cortado. |

### Corte

| Nome | Valor | Uso |
|---|---|---|
| `--corte` | 14px | Canto cortado de painel, carta e estilo. |
| `--corte-p` | 8px | Canto cortado de botão e selo. |

## Prévias dos componentes

### Abas

Navegação entre as vistas do plano. A ativa usa rosa com tinta-inversa.

![Abas](imagens/abas.png)

### Atributo

Editor de atributo com 20 pinos. Pinos altos marcam as faixas 4, 9, 15 e 20; listrados mostram a projeção do plano.

![Atributo](imagens/atributo.png)

### Botao

Botão de ação. Use um `.botao` por vista; as demais ações usam `.botao.quieto`. O rótulo diz o resultado.

![Botao](imagens/botao.png)

### Capacidade

Barra de capacidade e cartas de cibernética. Carta `.fora` indica o motivo de não caber.

![Capacidade](imagens/capacidade.png)

### Estilo

Escolha exclusiva de estilo. O selecionado fica amarelo; o texto passa a tinta-inversa.

![Estilo](imagens/estilo.png)

### Passo

Passo do roteiro. O número é o total de pontos gastos até ali; cada barra inclinada é um ponto.

![Passo](imagens/passo.png)
