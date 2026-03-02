import ganho_de_capital

def test_caso_1():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 100},
                 {"operation":"sell", "unit-cost":15.00, "quantity": 50},
                 {"operation":"sell", "unit-cost":15.00, "quantity": 50}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}]


def test_caso_2():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":20.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":5.00, "quantity": 5000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 10000.0}, {"tax": 0.0}]


def test_caso_3():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":20.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":5.00, "quantity": 5000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 10000.0}, {"tax": 0.0}]


def test_caso_4():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"buy", "unit-cost":25.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":15.00, "quantity": 10000}]

    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}]


def test_caso_5():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"buy", "unit-cost":25.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":15.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":25.00, "quantity": 5000}]


    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, {"tax": 10000.0}]


def test_caso_6():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":2.00, "quantity": 5000},
                 {"operation":"sell", "unit-cost":20.00, "quantity": 2000},
                 {"operation":"sell", "unit-cost":20.00, "quantity": 2000},
                 {"operation":"sell", "unit-cost":25.00, "quantity": 1000}]


    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, {"tax": 3000.0}]


def test_caso_7():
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

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, {"tax": 3000.0},
                         {"tax": 0.0}, {"tax": 0.0}, {"tax": 3700.0}, {"tax": 0.0}]


def test_caso_8():
    operacoes = [{"operation":"buy", "unit-cost":10.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":50.00, "quantity": 10000},
                 {"operation":"buy", "unit-cost":20.00, "quantity": 10000},
                 {"operation":"sell", "unit-cost":50.00, "quantity": 10000}]


    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 80000.0}, {"tax": 0.0}, {"tax": 60000.0}]


def test_caso_9():
    operacoes = [{"operation": "buy", "unit-cost": 5000.00, "quantity": 10},
                 {"operation": "sell", "unit-cost": 4000.00, "quantity": 5},
                 {"operation": "buy", "unit-cost": 15000.00, "quantity": 5},
                 {"operation": "buy", "unit-cost": 4000.00, "quantity": 2},
                 {"operation": "buy", "unit-cost": 23000.00, "quantity": 2},
                 {"operation": "sell", "unit-cost": 20000.00, "quantity": 1},
                 {"operation": "sell", "unit-cost": 12000.00, "quantity": 10},
                 {"operation": "sell", "unit-cost": 15000.00, "quantity": 3}]


    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}, 
                         {"tax": 0.0}, {"tax": 0.0}, {"tax": 1000.0}, {"tax": 2400.0}]
    

def test_caso_10():
    operacoes = [{"operation":"buy", "unit-cost":10, "quantity": 10000}, 
                 {"operation":"sell", "unit-cost":20, "quantity": 11000}]
    
    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax":0}, {"error":"Can't sell more stocks than you have"}]


def test_caso_11():
    operacoes = [{"operation":"buy", "unit-cost": 10, "quantity": 10000}, 
                 {"operation":"sell", "unit-cost":20, "quantity": 11000}, 
                 {"operation":"sell", "unit-cost": 20, "quantity": 5000}]
    
    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"tax":0}, {"error":"Can't sell more stocks than you have"}, {"tax":10000}]

def test_caso_12():
    operacoes = [{"operation":"sell", "unit-cost":20, "quantity": 10000},
                {"operation":"sell", "unit-cost":20, "quantity": 10000},
                {"operation":"sell", "unit-cost":20, "quantity": 10000},
                {"operation":"buy", "unit-cost":10, "quantity": 10000}]
    
    resultado = ganho_de_capital.calculo_imposto(operacoes)

    assert resultado == [{"error":"Can't sell more stocks than you have"},
                        {"error":"Can't sell more stocks than you have"},
                        {"error":"Can't sell more stocks than you have"},
                        {"error":"Your account is blocked"}]