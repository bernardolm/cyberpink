# Design system Cyberpink

| Arquivo | Para quê |
|---|---|
| `cyberpink.html` | versão navegável: abre sem internet, busca, copia valores, tema claro e escuro |
| `cyberpink-light.pdf`, `cyberpink-dark.pdf` | a mesma vista em PDF, página única contínua |
| `cyberpink.md` | documentação em texto, com valores e prévias |
| `images/` | capa e componentes em PNG 2x; formas da capa em SVG, sem texto |
| `source/` | arquivos originais do artefato no Claude; é aqui que se edita |
| `fonts/` | Saira, Saira Condensed, Inter e Source Serif 4 em WOFF2, com licenças OFL |

## Tokens

| Arquivo | Uso |
|---|---|
| `tokens.css`, `tokens.scss`, `tokens.less`, `tailwind.css` | web; o último é para Tailwind CSS 4 |
| `tokens.js`, `tokens.d.ts`, `tokens.json`, `tokens.yaml`, `tokens.csv` | código e dados |
| `dtcg.tokens.json` | padrão Design Tokens Community Group 2025.10 |
| `tokens-studio.json` | plugin Tokens Studio, no Figma |
| `palette.ase`, `palette.gpl` | Adobe; GIMP e Inkscape |
| `android.xml`, `Cyberpink.swift` | Android e SwiftUI |

## Atualizar

1. Edite `source/` e repita a mudança em `cyberpink/adapters/nicegui/style/`. O gerador para se os dois divergirem.
2. Rode `python3 scripts/generate_design_system.py`. Com `--images`, refaz também PDF e PNG; exige Chrome instalado.
3. O artefato no Claude não se atualiza sozinho: peça para enviar `source/` a ele.

O HTML e o PDF reproduzem o visual do artefato. Diferenças: rótulos em pt-BR, Inter e Source Serif 4 no lugar das fontes da interface do Claude, e os botões de edição aparecem só no PDF.
