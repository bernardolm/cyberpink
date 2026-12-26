// Gerado por scripts/generate_design_system.py. Edite source/tokens.json.
import SwiftUI

enum Cyberpink {
  enum Colors {
    static let night = Color(.sRGB, red: 18 / 255, green: 10 / 255, blue: 22 / 255) // Fundo da página.
    static let panel = Color(.sRGB, red: 29 / 255, green: 18 / 255, blue: 36 / 255) // Superfície de painel e carta.
    static let panelHigh = Color(.sRGB, red: 42 / 255, green: 26 / 255, blue: 51 / 255) // Controles, arquétipo não selecionado e trilhos.
    static let ink = Color(.sRGB, red: 250 / 255, green: 241 / 255, blue: 248 / 255) // Texto principal sobre `night`, `panel` e `panel-high`.
    static let inkSoft = Color(.sRGB, red: 201 / 255, green: 178 / 255, blue: 205 / 255) // Texto de apoio sobre `night` e `panel`.
    static let inkInverse = Color(.sRGB, red: 22 / 255, green: 10 / 255, blue: 20 / 255) // Texto sobre `pink` e `acid`.
    static let line = Color(.sRGB, red: 74 / 255, green: 47 / 255, blue: 87 / 255) // Divisórias; decorativa, não use para texto.
    static let pink = Color(.sRGB, red: 255 / 255, green: 77 / 255, blue: 151 / 255) // Marca: topo, aba ativa, capacidade usada.
    static let acid = Color(.sRGB, red: 242 / 255, green: 234 / 255, blue: 60 / 255) // Ação principal, arquétipo escolhido, projeção e foco.
    static let cyan = Color(.sRGB, red: 67 / 255, green: 224 / 255, blue: 228 / 255) // Links e medidas.
    static let ok = Color(.sRGB, red: 127 / 255, green: 227 / 255, blue: 154 / 255) // Perfil salvo.
    static let warning = Color(.sRGB, red: 255 / 255, green: 138 / 255, blue: 92 / 255) // Erro ao salvar.
    static let body = Color(.sRGB, red: 255 / 255, green: 122 / 255, blue: 92 / 255) // Atributo Corpo.
    static let reflexes = Color(.sRGB, red: 242 / 255, green: 234 / 255, blue: 60 / 255) // Atributo Reflexos.
    static let intelligence = Color(.sRGB, red: 67 / 255, green: 224 / 255, blue: 228 / 255) // Atributo Inteligência.
    static let technique = Color(.sRGB, red: 143 / 255, green: 227 / 255, blue: 107 / 255) // Atributo Habilidade Técnica.
    static let moral = Color(.sRGB, red: 198 / 255, green: 155 / 255, blue: 255 / 255) // Atributo Moral.
    static let relic = Color(.sRGB, red: 255 / 255, green: 77 / 255, blue: 151 / 255) // Árvore Relic.
  }
  enum Measures {
    static let s1: CGFloat = 4
    static let s2: CGFloat = 8
    static let s3: CGFloat = 12
    static let s4: CGFloat = 16
    static let s5: CGFloat = 24
    static let s6: CGFloat = 40
    static let radiusZero: CGFloat = 0
    static let cut: CGFloat = 14
    static let cutS: CGFloat = 8
  }
  enum Typography {
    static let mega = Font.custom("Saira Condensed", size: 68).weight(.heavy)
    static let section = Font.custom("Saira Condensed", size: 30).weight(.heavy)
    static let block = Font.custom("Saira Condensed", size: 21).weight(.bold)
    static let bodyText = Font.custom("Saira", size: 16).weight(.regular)
    static let note = Font.custom("Saira", size: 14).weight(.regular)
  }
}
