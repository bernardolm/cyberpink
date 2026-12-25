# Cyberpink

Planejador de build para **Cyberpunk 2077**. O jogador informa o personagem e o estilo; o app devolve atributos, vantagens em ordem de compra, Relic, cibernética, armas, hacks e veículos.

## Rodar

```
python3 server.py
```

Abra http://localhost:2077. Não há dependências. O servidor só aceita conexões da própria máquina.

## Dados do jogador

Ficam em `data/perfil.json`, lidos e gravados pelo app. O mesmo arquivo é a entrada do agente de IA. Dá para editar à mão com o app fechado.

## Base de conhecimento

| Arquivo | Conteúdo |
|---|---|
| `conhecimento/base.md` | regras, fórmulas, 12 estilos, árvore completa, cibernética, hacks, armas, veículos e instruções para o agente |
| `conhecimento/bibliografia.md` | todas as URLs consultadas, com situação e uso |
| `conhecimento/metodo.md` | processo de busca, triagem, extração, registro e atualização |
| `conhecimento/fontes/` | dados brutos editáveis |
| `conhecimento/gerar.py` | valida as fontes e gera a base e o JSON do app |

Para usar com um agente: no app, **Copiar pedido para o agente**, e cole em um agente com acesso a este repositório.

## Como a recomendação é feita

A ordem vem do consenso entre builds publicadas: cada fonte vale um voto por estilo. O motor respeita atributos atuais, ranks, pré-requisitos e pontos disponíveis. A fórmula está na seção 4 de `conhecimento/base.md`.

## Princípios

1. Começar pelo estilo desejado.
2. Mostrar o motivo e a adoção de cada escolha.
3. Informar como obter e se é perdível.
4. Respeitar custos, ranks, pré-requisitos, espaços e capacidade.
5. Separar confirmado de pendente.
6. Usar os nomes em pt-BR oficiais e não inventar traduções.

## Estrutura

```text
├── server.py              # servidor local e gravação do perfil
├── data/perfil.json       # dados do jogador
├── conhecimento/          # base, bibliografia, método, fontes e gerador
├── web/
│   ├── index.html
│   ├── app.js             # interface
│   ├── motor.js           # regras de recomendação
│   ├── estilo/            # design system: tokens, componentes e guia
│   └── data/conhecimento.json   # gerado
└── DRAFT.md               # histórico de trabalho
```
