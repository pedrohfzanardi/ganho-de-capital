import io, sys, json, pytest
import ganho_de_capital, main, utils

def test_ler_operacoes(monkeypatch):
    entrada = ('[{"operation": "buy", "unit-cost": 10.00, "quantity": 10000}]')

    monkeypatch.setattr('sys.stdin', io.StringIO(entrada))

    resultado = utils.ler_operacoes()

    assert resultado == ['[{"operation": "buy", "unit-cost": 10.00, "quantity": 10000}]']


def test_ler_operacoes_json_multilinha(monkeypatch):
    """
    Este teste comprova que caso haja quebra de linhas dentro da lista de operações no input.txt
    ocorrerá um erro durante a execução do código (do tipo JSONDecodeError)
    """

    entrada = ('[\n{"operation":"buy","unit-cost":10.00,"quantity":100},'
                '{"operation":"sell","unit-cost":15.00,"quantity":50}\n]')

    monkeypatch.setattr('sys.stdin', io.StringIO(entrada))
    
    with pytest.raises(json.JSONDecodeError):
        main.main()


def test_compra_nao_gera_imposto():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}]


def test_venda_isenta():
    operacoes = [{"operation": "buy", "unit-cost": 10.00, "quantity": 1000},
                 {"operation": "sell", "unit-cost": 15.00, "quantity": 1000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}]


def test_prejuizo_e_abate_em_lucro():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"buy", "unit-cost":25.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":15.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":25.00, "quantity": 5000}]


    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0},{"tax": 0.0},{"tax": 0.0},{"tax": 10000.0}]


def test_venda_sem_lucro_acima_do_limite():
    operacoes = [{"operation": "buy", "unit-cost": 40.00, "quantity": 3000},
                 {"operation": "sell", "unit-cost": 40.00, "quantity": 3000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0},{"tax": 0.0}]


def test_media_ponderada_recalculada_corretamente():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":2.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":20.00, "quantity": 2000},
                 {"operation":"sell", "unit-cost":20.00, "quantity": 2000},
                 {"operation":"sell", "unit-cost":25.00, "quantity": 1000},
                 {"operation":"buy", "unit-cost":20.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":15.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":30.00, "quantity": 4350},
                 {"operation":"sell", "unit-cost":30.00, "quantity": 650}]


    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0},{"tax": 0.0},{"tax": 0.0},{"tax": 0.0},{"tax": 3000.0},
                         {"tax": 0.0},{"tax": 0.0},{"tax": 3700.0},{"tax": 0.0}]


def test_lucro_tributavel_sem_prejuizo():
    operacoes = [{"operation": "buy", "unit-cost": 10.00, "quantity": 1000},
                 {"operation": "sell", "unit-cost": 30.00, "quantity": 1000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 4000.0}]


def test_cli_caso_1_e_2(monkeypatch, capsys):
    """
    Teste referente ao Caso #1 + #2
    Para que não ocorra JSONDecodeError é necessário uma quebra de linha ("\n") 
    entre as listas de operações no input.txt
    """

    entrada = (
        '[{"operation":"buy", "unit-cost":10.00, "quantity": 100},'
        '{"operation":"sell", "unit-cost":15.00, "quantity": 50},'
        '{"operation":"sell", "unit-cost":15.00, "quantity": 50}]\n'
        '[{"operation":"buy", "unit-cost":10.00, "quantity": 10000},'
        '{"operation":"sell", "unit-cost":20.00, "quantity": 5000},'
        '{"operation":"sell", "unit-cost":5.00, "quantity": 5000}]\n'
    )

    monkeypatch.setattr(sys, "stdin", io.StringIO(entrada))

    main.main()

    saida = capsys.readouterr().out.strip().splitlines()

    assert saida == [
        json.dumps([{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}]),
        json.dumps([{"tax": 0.0}, {"tax": 10000.0}, {"tax": 0.0}]),
    ]
