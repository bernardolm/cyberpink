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
