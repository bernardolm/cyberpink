# Método de pesquisa e atualização

Este processo mantém a base no mesmo padrão a cada atualização. Vale para pessoa ou agente.

## Arquivos

| Arquivo | Papel | Editar? |
|---|---|---|
| `sources/perks.txt` | árvore: `atributo\|ranks[:custo]\|EN\|pt-BR\|pré-requisitos\|classes de arma (separadas por `;`)\|efeito` | sim |
| `sources/builds.json` | uma entrada por build encontrada, com arquétipo e classes de arma | sim |
| `sources/archetypes.json` | grupo, classes de arma sugeridas, marcos, cibernética, armas, hacks, Relic, mistura e textos por arquétipo | sim |
| `sources/weapon_classes.json` | nome, resumo, cibernética de sinergia e armas sugeridas por classe de arma | sim |
| `sources/research_*.json` | opcionais: `research_builds_*` (builds), `research_bibliography_*` (`sources` e `videos`) e os demais (campos de arquétipo ou classe que sobrescrevem ou estendem) | sim |
| `sources/equipment.json` | armas (com `classes`), custos de cibernética, carros | sim |
| `sources/glossary.json` | termos inglês → pt-BR do planejador oficial | sim |
| `sources/images.json` | arquivo da Cyberpunk Wiki que ilustra cada item; o gerador exige um para todos | sim |
| `sources/bibliography.json` | toda URL consultada | sim |
| `sources/base.template.md` | texto fixo da base | sim |
| `base.md`, `bibliography.md`, `cyberpink/data/catalog.json` | gerados | não |

A ordem das linhas em `perks.txt` é a ordem do link do planejador oficial. Não reordene; novos nós entram na posição em que o planejador os coloca.

## Quando atualizar

- Saiu atualização do jogo: ciclo completo.
- A cada 3 meses: passos 2 a 7, para builds novas.
- Um arquétipo ou classe de arma com confiança baixa: passos 2 a 6 só para ele.

## Ciclo

**1. Versão.** Confirme a versão atual nas notas oficiais. Liste o que mudou em vantagens, cibernética, hacks e armas. Compare com `GAME_VERSION` em `scripts/generate_knowledge.py`.

**2. Busca.** Para cada arquétipo e cada classe de arma, em inglês e português, com o ano ou a versão atual:
- `Cyberpunk 2077 best <arquétipo ou classe> build <versão>`
- `Cyberpunk 2077 melhor build <arquétipo ou classe> <versão>`
- YouTube ordenado por visualizações e depois por data
- temas: fórmula de armadura e mitigação, capacidade cibernética, armas icônicas, carros

Alvo por arquétipo: 5 fontes completas de autores diferentes, no máximo 2 do mesmo autor, ao menos 2 publicadas após a última atualização do jogo.

**3. Triagem.** Rejeite e registre como `rejeitada` a fonte que:
- cite vantagem que não está em `perks.txt` (sinal de texto inventado ou anterior à 2.0);
- some mais pontos do que o nível permite;
- não informe versão nem data e contradiga as demais.

**4. Extração.** Prefira nesta ordem:
1. link do planejador oficial na descrição ou no texto → `kind: planner`, só `link`; os atributos e vantagens são decodificados;
2. lista completa → `kind: complete`, com `attributes` e `perks` em inglês;
3. só o núcleo → `kind: partial`.

Exemplo:

```json
{"archetype": "sniper", "weapon_classes": ["precision"], "source": "https://...", "kind": "complete",
 "attributes": {"Corpo": 15, "Reflexos": 20, "Inteligência": 3, "Habilidade Técnica": 20, "Moral": 20},
 "perks": ["Focus", "Deadeye"]}
```

**5. Registro.** Toda URL aberta entra em `bibliography.json`, inclusive bloqueadas e rejeitadas, com a situação honesta: `lida`, `trecho`, `indireta`, `bloqueada`, `não aberta` ou `rejeitada`. Vídeos levam canal, data, visualizações e likes do dia. Fatos novos entram com paráfrase; não copie texto das fontes.

**6. Consolidação.** Rode:

```
python3 scripts/generate_knowledge.py --validate
python3 scripts/generate_knowledge.py
```

A validação para se houver: pré-requisito inexistente, build que viola a árvore, vantagem desconhecida, cibernética desconhecida, arquétipo ou classe de arma desconhecidos ou fonte de build fora da bibliografia. Uma build recusada indica link antigo, árvore desatualizada ou erro de digitação: descubra qual antes de descartar.

**7. Análise.** Compare a base nova com a anterior (`git diff docs/knowledge/base.md`):
- núcleo mudou mais de 20 pontos percentuais: confirme em uma fonte independente;
- fontes discordam: registre os dois lados na seção 12 do modelo;
- conflito de fato, decida nesta ordem: tela do jogo do usuário → planejador e notas oficiais → dados extraídos do jogo → duas fontes independentes → uma fonte.

**8. Fechamento.** Atualize `GAME_VERSION` e `RESEARCH_DATE`, gere de novo, abra o app e confira um arquétipo de cada sistema operacional.

## Critérios fixos

- Uma fonte, um voto por arquétipo e por classe de arma, ainda que publique várias builds.
- `weapon_classes` da build: as classes das armas que ela usa, a principal primeiro, no máximo 2.
- Popularidade orienta a busca, não a nota.
- Os pesos da fórmula ficam no topo de `scripts/generate_knowledge.py`. Mudou peso, registre o motivo no commit.
- Builds de versões antigas ficam enquanto passarem na validação e não contrariarem mudança registrada no passo 1. Se contrariarem, remova de `builds.json` e mantenha a URL na bibliografia.
- Nome em pt-BR só entra com fonte oficial ou captura do jogo. Cibernética sem fonte recebe tradução livre com `"freeTranslation": true` em `equipment.json`; troque quando achar o nome do jogo. Listas de tradução automática não valem. A cada versão, compare os textos do planejador oficial em `/en/` e `/pt-br/` e atualize `glossary.json` e `perks.txt`.

## Prompt para um agente executar a atualização

> Atualize a base em `docs/knowledge/` seguindo `docs/knowledge/method.md` do passo 1 ao 8. Priorize os arquétipos e classes de arma com confiança baixa. Não edite arquivos gerados. Ao final, liste versão do jogo, fontes novas, fontes rejeitadas e o que mudou no núcleo de cada arquétipo e classe de arma.

## Planejador oficial: formato do link

`https://www.cyberpunk.net/pt-br/build-planner?a=&b=&r=&i=&t=&c=&e=` abre já preenchido. Testado em 2026-12-25.

- `a`: Corpo, Reflexos, Inteligência, Habilidade Técnica e Moral, um caractere cada, de `3` a `k` (10 = `a`, 15 = `f`, 20 = `k`).
- `b`, `r`, `i`, `t`, `c`, `e`: pontos gastos por vantagem em Corpo, Reflexos, Inteligência, Habilidade Técnica, Moral e Relic, na ordem de `sources/perks.txt`. Zeros finais são removidos.
- Limites: assume nível 60, 66 pontos de atributo, 80 de vantagem e 15 de Relic. Link inválido é zerado sem mensagem; 81 pontos já é inválido. Ninjutsu exige Perícia felina, o que o jogo 2.5 dispensa.
- Não pode ser embutido em outra página (`X-Frame-Options: SAMEORIGIN`).
