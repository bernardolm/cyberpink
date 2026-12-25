class ErroDeDominio(Exception):
    """Regra do jogo violada. A mensagem é escrita para o jogador."""


class AbaixoDoGasto(ErroDeDominio):
    """Tentativa de reduzir um valor para menos do que já foi gasto."""


class GastoInvalido(ErroDeDominio):
    """Item que os atributos, os pontos ou a capacidade não permitem."""


class PersonagemInexistente(ErroDeDominio):
    pass
