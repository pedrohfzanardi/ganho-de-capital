import json
from utils import ler_operacoes
from ganho_de_capital import calculo_imposto


def main():
    for linhas in ler_operacoes():
        operacoes = json.loads(linhas)
        resultado = calculo_imposto(operacoes)
        print(json.dumps(resultado))


if __name__ == "__main__":
    main()