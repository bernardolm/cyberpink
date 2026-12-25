"""python -m cyberpink [--host 127.0.0.1] [--port 2077]"""
import argparse

from .composition import build_app


def main() -> None:
    parser = argparse.ArgumentParser(prog="cyberpink", description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2077)
    options = parser.parse_args()
    build_app().serve(options.host, options.port)


if __name__ == "__main__":
    main()
