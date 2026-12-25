"""python -m cyberpink [--porta 2077] [--sem-navegador]"""
import argparse

from .composicao import montar


def main() -> None:
    argumentos = argparse.ArgumentParser(prog="cyberpink", description=__doc__)
    argumentos.add_argument("--porta", type=int, default=2077)
    argumentos.add_argument("--sem-navegador", action="store_true")
    opcoes = argumentos.parse_args()
    montar().servir(opcoes.porta, not opcoes.sem_navegador)


if __name__ == "__main__":
    main()
