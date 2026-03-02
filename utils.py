import sys


def ler_operacoes() -> list[str]:
    linhas = []

    # Lê operações do stdin até encontrar uma linha vazia
    for linha in sys.stdin:
        linha = linha.strip()

        if not linha:
            break

        linhas.append(linha)

    return linhas
