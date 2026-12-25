# Cyberpunk 2077 Companion

Um planejador de personagem e guia de referência para **Cyberpunk 2077**, feito para transformar uma ideia de personagem em um plano de jogo completo. O projeto vai além de distribuir atributos e vantagens: conecta estilo de jogo, armas, cibernéticas, hacks, veículos e formas de obter cada recomendação.

## Objetivo

Ajudar o jogador a planejar uma build de acordo com o personagem que deseja jogar. O usuário define suas prioridades e o companion organiza recomendações coerentes, explicando como cada escolha contribui para o estilo de jogo e onde encontrá-la.

O plano pode incluir:

- Atributos, vantagens, ranks e pré-requisitos.
- Armas indicadas por função, com localização, missão ou vendedor necessário.
- Ciberdeques, hacks rápidos e cibernéticas compatíveis com a build.
- Melhorias e configurações que reforçam o estilo escolhido, respeitando slots e capacidade cibernética.
- Carros recomendados por desempenho e dirigibilidade, com requisitos e rotas para obtê-los.
- Estado de progresso, itens já adquiridos e próximas ações do jogador.

## Protótipo: furtividade, longa distância e hacks

A primeira build usa o personagem do jogador como protótipo. A direção desejada combina tiros furtivos, combate a longa distância e hacks cibernéticos. Rifles de precisão — com preferência por opções tecnológicas — são a base; pistolas e revólveres podem complementar a abordagem. O personagem mantém um ciberdeque para usar hacks rápidos.

As recomendações devem favorecer precisão, preparação e reposicionamento. Armas, hacks e cibernéticas precisam funcionar em conjunto: por exemplo, uma opção silenciosa para eliminar alvos isolados, alcance para controlar confrontos e recursos de netrunner para interferir nos inimigos. A configuração final também deve considerar as preferências do jogador para carros rápidos, estáveis e previsíveis em curvas.

O arquivo [web/index.html](web/index.html) contém a versão atual do plano do personagem. Ele registra o estado informado pelo jogador, opções candidatas e itens que ainda precisam de confirmação no jogo. O conteúdo existente é uma referência de trabalho para o protótipo, não uma validação automática de todas as recomendações.

## Princípios do planejador

1. **Começar pelo estilo desejado.** Recomendações derivam das prioridades e preferências declaradas pelo jogador.
2. **Mostrar o motivo da recomendação.** Cada escolha deve explicar seu papel na build e suas sinergias relevantes.
3. **Tornar a obtenção prática.** Sempre que possível, informar missão, vendedor, localização, requisito de progresso e se a oportunidade ainda está disponível.
4. **Respeitar as regras do jogo.** Considerar custos, ranks, pré-requisitos, slots, tiers e capacidade cibernética antes de sugerir uma configuração fechada.
5. **Separar confirmado de pendente.** Dados fornecidos pelo jogador e observados no jogo devem ficar distintos de opções ainda não verificadas.
6. **Usar os nomes da localização do jogador.** Para este protótipo, priorizar os nomes exibidos em português do Brasil e não inventar traduções não confirmadas.

## Estado inicial registrado

O protótipo está baseado no personagem registrado no plano atual: nível 44, Credibilidade 50, Habilidade Técnica 20, Moral 15, Corpo 10, Reflexos 10 e Inteligência 10. O jogador informou que já usou o único reset de atributos disponível; portanto, o planejador deve tratar essa distribuição como fixa. Vantagens podem ser redistribuídas.

Os dados de capacidade cibernética, itens efetivamente instalados, inventário de armas e disponibilidade atual de missões ainda precisam ser confirmados antes de fechar recomendações dependentes deles. A sequência de 55 vantagens registrada no plano também requer conferência das árvores e dos pré-requisitos no PS5.

## Estrutura atual

```text
.
├── DRAFT.md       # Relatório de continuidade e notas detalhadas de trabalho
├── README.md      # Apresentação e direção do projeto
└── web/
    └── index.html # Plano atual do personagem, base do protótipo
```

## Próxima direção

Evoluir o plano existente para uma experiência de build planner orientada pelo estilo do jogador: registrar preferências, organizar recomendações por categoria, explicar sinergias e requisitos e acompanhar o que já foi obtido. O build furtivo de longa distância com hacks será o primeiro caso de uso para definir e validar essa experiência.
