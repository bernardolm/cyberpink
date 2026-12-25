// Gerado por design-system/gerar.py. Edite fonte/tokens.json.
import SwiftUI

enum Cyberpink {
  enum Cor {
    static let noite = Color(.sRGB, red: 18 / 255, green: 10 / 255, blue: 22 / 255) // Fundo da página.
    static let painel = Color(.sRGB, red: 29 / 255, green: 18 / 255, blue: 36 / 255) // Superfície de painel e carta.
    static let painelAlto = Color(.sRGB, red: 42 / 255, green: 26 / 255, blue: 51 / 255) // Controles, estilo não selecionado e trilhos.
    static let tinta = Color(.sRGB, red: 250 / 255, green: 241 / 255, blue: 248 / 255) // Texto principal sobre noite, painel e painel-alto.
    static let tintaSuave = Color(.sRGB, red: 201 / 255, green: 178 / 255, blue: 205 / 255) // Texto de apoio sobre noite e painel.
    static let tintaInversa = Color(.sRGB, red: 22 / 255, green: 10 / 255, blue: 20 / 255) // Texto sobre rosa e acido.
    static let linha = Color(.sRGB, red: 74 / 255, green: 47 / 255, blue: 87 / 255) // Divisórias; decorativa, não use para texto.
    static let rosa = Color(.sRGB, red: 255 / 255, green: 77 / 255, blue: 151 / 255) // Marca: topo, aba ativa, capacidade usada.
    static let acido = Color(.sRGB, red: 242 / 255, green: 234 / 255, blue: 60 / 255) // Ação principal, estilo escolhido, projeção e foco.
    static let ciano = Color(.sRGB, red: 67 / 255, green: 224 / 255, blue: 228 / 255) // Links e medidas.
    static let ok = Color(.sRGB, red: 127 / 255, green: 227 / 255, blue: 154 / 255) // Perfil salvo.
    static let alerta = Color(.sRGB, red: 255 / 255, green: 138 / 255, blue: 92 / 255) // Erro ao salvar.
    static let corpo = Color(.sRGB, red: 255 / 255, green: 122 / 255, blue: 92 / 255) // Atributo Corpo.
    static let reflexos = Color(.sRGB, red: 242 / 255, green: 234 / 255, blue: 60 / 255) // Atributo Reflexos.
    static let inteligencia = Color(.sRGB, red: 67 / 255, green: 224 / 255, blue: 228 / 255) // Atributo Inteligência.
    static let tecnica = Color(.sRGB, red: 143 / 255, green: 227 / 255, blue: 107 / 255) // Atributo Habilidade Técnica.
    static let moral = Color(.sRGB, red: 198 / 255, green: 155 / 255, blue: 255 / 255) // Atributo Moral.
    static let relic = Color(.sRGB, red: 255 / 255, green: 77 / 255, blue: 151 / 255) // Árvore Relic.
  }
  enum Medida {
    static let e1: CGFloat = 4
    static let e2: CGFloat = 8
    static let e3: CGFloat = 12
    static let e4: CGFloat = 16
    static let e5: CGFloat = 24
    static let e6: CGFloat = 40
    static let raioZero: CGFloat = 0
    static let corte: CGFloat = 14
    static let corteP: CGFloat = 8
  }
  enum Tipo {
    static let mega = Font.custom("Saira Condensed", size: 68).weight(.heavy)
    static let secao = Font.custom("Saira Condensed", size: 30).weight(.heavy)
    static let bloco = Font.custom("Saira Condensed", size: 21).weight(.bold)
    static let corpoTexto = Font.custom("Saira", size: 16).weight(.regular)
    static let nota = Font.custom("Saira", size: 14).weight(.regular)
  }
}
