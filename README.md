# Cyberpink

Planejador de build para **Cyberpunk 2077**. O jogador informa o personagem e o estilo; o app devolve atributos, vantagens em ordem de compra, Relic, cibernética, armas, hacks e veículos.

## Rodar

Requer Docker com Compose e `make`.

```
make up
```

Abre em http://localhost:2077, acessível só pela própria máquina. Para outra porta: `PORT=8080 make up`.

| Comando | O que faz |
|---|---|
| `make up`, `make open` | constrói e inicia; o segundo também abre o navegador |
| `make down`, `make restart` | para; reinicia sem reconstruir |
| `make logs`, `make ps`, `make shell` | logs, estado, terminal no contêiner |
| `make test` | roda os testes |
| `make knowledge` | regenera a base de conhecimento e o catálogo do app |
| `make design` | regenera o design system, sem PDF e PNG |
| `make backup` | copia o banco para `data/backup/`, mesmo com o app aberto |
| `make clean` | remove contêineres e imagens; mantém `data/` |

Depois de mudar código ou catálogo, rode `make up` de novo.

## Dados

- `data/cyberpink.db`: SQLite com os personagens. Fica no git e fora da imagem Docker.
- `cyberpink/assets/images/`: imagens dos itens (376), da Cyberpunk Wiki, versionadas no repositório e incluídas na imagem Docker. O app só lê essas cópias locais: não baixa nada, e imagem que faltar responde 404.

## Travas

O que foi marcado como gasto vira o mínimo do perfil. Nível e credibilidade não voltam; atributos não ficam abaixo do que as vantagens marcadas exigem; pontos não ficam abaixo do já gasto. Para corrigir um engano, desmarque o item.

## Arquitetura

Hexagonal: as dependências apontam sempre para o domínio.

| Camada | Papel | Conhece |
|---|---|---|
| `cyberpink/domain` | regras do jogo, personagem, travas e planejador | nada |
| `cyberpink/application` | casos de uso e portas | domínio |
| `cyberpink/adapters` | SQLite, catálogo em JSON, imagens locais, NiceGUI | aplicação e domínio |
| `cyberpink/composition.py` | liga tudo | todas |

## Base de conhecimento

| Arquivo | Conteúdo |
|---|---|
| `docs/knowledge/base.md` | regras, fórmulas, 12 estilos, árvore completa, cibernética, hacks, armas, veículos e instruções para o agente |
| `docs/knowledge/bibliography.md` | todas as URLs consultadas, com situação e uso |
| `docs/knowledge/method.md` | processo de busca, triagem, extração, registro e atualização |
| `docs/knowledge/sources/` | dados brutos editáveis |
| `docs/knowledge/generate.py` | valida as fontes e gera a base e `cyberpink/data/catalog.json` |

Para usar com um agente: no app, **Copiar pedido para o agente**, e cole em um agente com acesso a este repositório.

## Como a recomendação é feita

A ordem vem do consenso entre builds publicadas: cada fonte vale um voto por estilo. O motor respeita atributos atuais, ranks, pré-requisitos e pontos disponíveis. A fórmula está na seção 4 de `docs/knowledge/base.md`.

## Design system

Tudo em `docs/design-system/`; lista de formatos em `docs/design-system/README.md`. Para ver: abra `docs/design-system/cyberpink.html` ou um dos PDFs. O app usa `cyberpink/adapters/nicegui/style/`, e o gerador falha se ele divergir.

## Princípios

1. Começar pelo estilo desejado.
2. Mostrar o motivo e a adoção de cada escolha.
3. Informar como obter e se é perdível.
4. Respeitar custos, ranks, pré-requisitos, espaços e capacidade.
5. Separar confirmado de pendente.
6. Usar os nomes em pt-BR oficiais e marcar toda tradução livre.

## Estrutura

```text
├── cyberpink/
│   ├── domain/            # catálogo, personagem, planejador
│   ├── application/       # casos de uso, portas, exportação
│   ├── adapters/          # sqlite, json_catalog, images, nicegui
│   ├── data/catalog.json  # gerado pela base de conhecimento
│   ├── composition.py
│   └── __main__.py
├── tests/
├── docs/
│   ├── knowledge/         # base, bibliografia, método, fontes e gerador
│   └── design-system/     # fonts, tokens, HTML navegável, PDF, imagens e gerador
├── Dockerfile, compose.yaml, Makefile
├── data/                  # banco e imagens locais, fora do git
└── DRAFT.md               # histórico de trabalho
```

## Aviso

Trabalho de fã, não oficial, sem fins comerciais e sem aprovação ou endosso da CD PROJEKT RED. As imagens exibidas são do jogo Cyberpunk 2077, vêm da [Cyberpunk Wiki](https://cyberpunk.fandom.com), pertencem à CD PROJEKT RED e ficam em `cyberpink/assets/images/` só para uso do app.
