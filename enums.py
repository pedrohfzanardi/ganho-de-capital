from enum import Enum


class TipoOperacao(str, Enum):
    COMPRA = "buy"
    VENDA = "sell"
