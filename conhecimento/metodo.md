# Método de pesquisa e atualização

Este processo mantém a base no mesmo padrão a cada atualização. Vale para pessoa ou agente.

## Arquivos

| Arquivo | Papel | Editar? |
|---|---|---|
| `fontes/vantagens.txt` | árvore: `atributo\|ranks[:custo]\|EN\|pt-BR\|pré-requisitos\|classe de arma\|efeito` | sim |
| `fontes/builds.json` | uma entrada por build encontrada | sim |
| `fontes/estilos.json` | marcos, cibernética, armas, hacks e textos por estilo | sim |
| `fontes/equipamento.json` | armas, custos de cibernética, carros | sim |
| `fontes/bibliografia.json` | toda URL consultada | sim |
| `fontes/base.modelo.md` | texto fixo da base | sim |
| `base.md`, `bibliografia.md`, `web/data/conhecimento.json` | gerados | não |

A ordem das linhas em `vantagens.txt` é a ordem do link do planejador oficial. Não reordene; novos nós entram na posição em que o planejador os coloca.

## Quando atualizar

- Saiu atualização do jogo: ciclo completo.
- A cada 3 meses: passos 2 a 7, para builds novas.
- Um estilo com confiança baixa: passos 2 a 6 só para ele.

## Ciclo

**1. Versão.** Confirme a versão atual nas notas oficiais. Liste o que mudou em vantagens, cibernética, hacks e armas. Compare com `VERSAO_JOGO` em `gerar.py`.

**2. Busca.** Para cada estilo, em inglês e português, com o ano ou a versão atual:
- `Cyberpunk 2077 best <estilo> build <versão>`
- `Cyberpunk 2077 melhor build <estilo> <versão>`
- YouTube ordenado por visualizações e depois por data
- temas: fórmula de armadura e mitigação, capacidade cibernética, armas icônicas, carros

Alvo por estilo: 5 fontes completas de autores diferentes, no máximo 2 do mesmo autor, ao menos 2 publicadas após a última atualização do jogo.

**3. Triagem.** Rejeite e registre como `rejeitada` a fonte que:
- cite vantagem que não está em `vantagens.txt` (sinal de texto inventado ou anterior à 2.0);
- some mais pontos do que o nível permite;
- não informe versão nem data e contradiga as demais.

**4. Extração.** Prefira nesta ordem:
1. link do planejador oficial na descrição ou no texto → `tipo: planejador`, só `link`; os atributos e vantagens são decodificados;
2. lista completa → `tipo: completa`, com `atributos` e `vantagens` em inglês;
3. só o núcleo → `tipo: parcial`.

Exemplo:

```json
{"estilo": "precision", "fonte": "https://...", "tipo": "completa",
 "atributos": {"Corpo": 15, "Reflexos": 20, "Inteligência": 3, "Habilidade Técnica": 20, "Moral": 20},
 "vantagens": ["Focus", "Deadeye"]}
```

**5. Registro.** Toda URL aberta entra em `bibliografia.json`, inclusive bloqueadas e rejeitadas, com a situação honesta: `lida`, `trecho`, `indireta`, `bloqueada`, `não aberta` ou `rejeitada`. Vídeos levam canal, data, visualizações e likes do dia. Fatos novos entram com paráfrase; não copie texto das fontes.

**6. Consolidação.** Rode:

```
python3 conhecimento/gerar.py --validar
python3 conhecimento/gerar.py
```

A validação para se houver: pré-requisito inexistente, build que viola a árvore, vantagem desconhecida, cibernética desconhecida ou fonte de build fora da bibliografia. Uma build recusada indica link antigo, árvore desatualizada ou erro de digitação: descubra qual antes de descartar.

**7. Análise.** Compare a base nova com a anterior (`git diff conhecimento/base.md`):
- núcleo mudou mais de 20 pontos percentuais: confirme em uma fonte independente;
- fontes discordam: registre os dois lados na seção 12 do modelo;
- conflito de fato, decida nesta ordem: tela do jogo do usuário → planejador e notas oficiais → dados extraídos do jogo → duas fontes independentes → uma fonte.

**8. Fechamento.** Atualize `VERSAO_JOGO` e `DATA_PESQUISA`, gere de novo, abra o app e confira um estilo de cada sistema operacional.

## Critérios fixos

- Uma fonte, um voto por estilo, ainda que publique várias builds.
- Popularidade orienta a busca, não a nota.
- Os pesos da fórmula ficam no topo de `gerar.py`. Mudou peso, registre o motivo no commit.
- Builds de versões antigas ficam enquanto passarem na validação e não contrariarem mudança registrada no passo 1. Se contrariarem, remova de `builds.json` e mantenha a URL na bibliografia.
- Nome em pt-BR só entra com fonte oficial ou captura do jogo.

## Prompt para um agente executar a atualização

> Atualize a base em `conhecimento/` seguindo `conhecimento/metodo.md` do passo 1 ao 8. Priorize os estilos com confiança baixa. Não edite arquivos gerados. Ao final, liste versão do jogo, fontes novas, fontes rejeitadas e o que mudou no núcleo de cada estilo.
