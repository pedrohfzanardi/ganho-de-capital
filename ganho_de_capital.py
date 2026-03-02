from decimal import Decimal
from enums import TipoOperacao


ALIQUOTA_IMPOSTO = Decimal("0.20")
LIMITE_ISENCAO = Decimal("20000.00")
TENTATIVAS_MAX_ERROR = 3


def calculo_imposto(lista_operacoes) -> list[dict]:

    # Inicialização de variáveis
    quantidade_total = 0
    contador_tentativas_error = 0
    prejuizo_acumulado = Decimal("0.00")
    preco_medio_ponderado = Decimal("0.00")

    # Inicialização da lista de impostos para que se possa usar .append
    impostos = []

    for operacao in lista_operacoes:

        quantidade = int(operacao["quantity"])
        custo_unidade = Decimal(operacao["unit-cost"])
        tipo_operacao = TipoOperacao(operacao["operation"])

        if contador_tentativas_error >= TENTATIVAS_MAX_ERROR:
            impostos.append({"error":"Your account is blocked"})
            continue

        match tipo_operacao:


            case TipoOperacao.COMPRA:

                # Fórmula para cálculo de PMP
                custo_total = preco_medio_ponderado * quantidade_total
                custo_total_operacao = custo_unidade * quantidade

                quantidade_total += quantidade
                preco_medio_ponderado = (custo_total + custo_total_operacao) / quantidade_total
                
                # Comprar ações não paga imposto
                impostos.append({"tax": 0.00})
                
            case TipoOperacao.VENDA:
                
                if quantidade_total < quantidade:
                    
                    contador_tentativas_error += 1

                    impostos.append({"error":"Can't sell more stocks than you have"})
                    continue
                
                quantidade_total -= quantidade

                venda_total = custo_unidade * quantidade

                # Lucro existe a venda a unidade foi de um valor maior que o a compra média
                resultado_operacao = (custo_unidade - preco_medio_ponderado) * quantidade


                # Verifica se há lucro na venda, sem lucro não há imposto
                if resultado_operacao < 0:
                    prejuizo_acumulado += resultado_operacao
                    impostos.append({"tax": 0.00})
                    continue
                
                # Verifica se passou do limite de isenção fiscal
                if venda_total <= LIMITE_ISENCAO:
                    impostos.append({"tax": 0.00})
                    continue

                # Caso o resultado seja maior que o prejuízo acumulado se formará um lucro tributável
                lucro_tributavel = resultado_operacao + prejuizo_acumulado
                lucro_tributavel = lucro_tributavel.quantize(Decimal("0.00"))

                # Se houver lucro será tributado com a aliquota
                if lucro_tributavel > 0:
                    imposto = lucro_tributavel * ALIQUOTA_IMPOSTO
                    prejuizo_acumulado = Decimal("0.00")
                
                # Caso contrário o prejuizo será repassado
                else:
                    prejuizo_acumulado = lucro_tributavel
                    imposto = Decimal("0.00")

                # Tipagem de imposto para ser aceito pelo JSON
                imposto = imposto.quantize(Decimal("0.00"))
                impostos.append({"tax": float(imposto)})

            case _:
                raise ValueError(f"Operação inválida: {tipo_operacao}")
            
    return impostos