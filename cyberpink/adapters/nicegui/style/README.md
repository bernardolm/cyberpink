# Design system Cyberpink

Interface de equipamento de rua: superfícies escuras cor de ameixa, rosa como marca, amarelo ácido para agir. Identidade própria, inspirada no gênero, sem logotipo nem elementos visuais do jogo. As imagens dos itens vêm da Cyberpunk Wiki em tempo de uso e não fazem parte do repositório.

## Princípios

1. **Item se reconhece pela imagem; estado, pelo dado.** Todo item do jogo leva a própria imagem. Radar, pinos e barra mostram a situação do personagem.
2. **Amarelo é ação ou escolha.** Botão principal, estilo selecionado e projeção de atributo. Nada mais.
3. **Cada atributo tem uma cor**, igual no radar, nos pinos, no roteiro e na árvore.
4. **Canto cortado é a forma da marca.** Um corte por peça; nunca arredondar.

## Tokens (`tokens.css`)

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

## Componentes (`components.css`)

| Classe | Papel |
|---|---|
| `.header` | cabeçalho |
| `.saved` | estado de gravação; o app grava na hora e não usa |
| `.icon`, `.icon.mini` | imagem de item em lista |
| `.photo`, `.photo.wide`, `.style-photo` | imagem em carta, veículo e estilo |
| `.row`, `.gallery` | hacks em sequência e em grade |
| `.tree` | título que abre uma árvore de vantagens |
| `.panel`, `.card` | superfície grande e pequena |
| `.attribute`, `.pins`, `.radar` | edição e leitura dos atributos; pino alto = faixa 4, 9, 15, 20 |
| `.style` | escolha de estilo |
| `.tabs` | navegação do plano |
| `.item`, `.ranks` | passo do roteiro; uma barra inclinada por ponto gasto |
| `.bar`, `.cost` | capacidade cibernética |
| `.button`, `.button.quiet` | uma ação principal por vista |
| `.notice` | ressalva; começa com a conclusão em negrito |

## Regras

- Contraste mínimo de 4,5:1. Alvos de 44 px. Foco sempre visível em amarelo.
- Texto em caixa normal, frases curtas, sem gíria.
- Itens em pt-BR com o inglês ao lado, em `.note`; sem confirmação no jogo, com a marca “tradução livre”.
- Imagem é decorativa (`alt=""`): o nome está sempre escrito ao lado. Se falhar, some sem deslocar o texto.
- Sem animação decorativa.

`quasar.css` só ajusta os controles do NiceGUI a estas regras; não cria componente novo.
