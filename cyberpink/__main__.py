"""python -m cyberpink [--host 127.0.0.1] [--porta 2077]"""
import argparse

from .composicao import montar


def main() -> None:
    argumentos = argparse.ArgumentParser(prog="cyberpink", description=__doc__)
    argumentos.add_argument("--host", default="127.0.0.1")
    argumentos.add_argument("--porta", type=int, default=2077)
    opcoes = argumentos.parse_args()
    montar().servir(opcoes.host, opcoes.porta)


if __name__ == "__main__":
    main()
