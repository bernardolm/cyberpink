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
| Fundo | `--noite`, `--painel`, `--painel-alto`, `--linha` | página, painel, controle, divisória |
| Texto | `--tinta`, `--tinta-suave`, `--tinta-inversa` | principal, apoio, sobre rosa ou amarelo |
| Marca | `--rosa`, `--acido`, `--ciano` | topo e aba ativa; ação e escolha; link e medida |
| Estado | `--ok`, `--alerta` | salvo; erro |
| Atributos | `--corpo`, `--reflexos`, `--inteligencia`, `--tecnica`, `--moral`, `--relic` | sempre junto do nome do atributo |
| Tipo | `--titulo` (Saira Condensed), `--texto` (Saira) | títulos e números; corpo |
| Espaço | `--e1` 4 a `--e6` 40 px | múltiplos fixos |
| Forma | `--corte` 14 px, `--corte-p` 8 px | painel e carta; botão e selo |

## Componentes (`componentes.css`)

| Classe | Papel |
|---|---|
| `.topo` | cabeçalho |
| `.salvo` | estado de gravação; o app grava na hora e não usa |
| `.icone`, `.icone.mini` | imagem de item em lista |
| `.foto`, `.foto.larga`, `.foto-estilo` | imagem em carta, veículo e estilo |
| `.fila`, `.galeria` | hacks em sequência e em grade |
| `.arvore` | título que abre uma árvore de vantagens |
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
- Itens em pt-BR com o inglês ao lado, em `.nota`; sem confirmação no jogo, com a marca “tradução livre”.
- Imagem é decorativa (`alt=""`): o nome está sempre escrito ao lado. Se falhar, some sem deslocar o texto.
- Sem animação decorativa.

`quasar.css` só ajusta os controles do NiceGUI a estas regras; não cria componente novo.
