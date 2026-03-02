# Ganho de Capital

Este repositório contém uma solução para o desafio "[Ganho de Capital](spec-ptbr.pdf)".

## Arquivos relevantes
 - [ganho_de_capital.py](ganho_de_capital.py) – módulo que contém a lógica principal do cálculo de imposto sobre ganho de capital.
 - [main.py](main.py) – CLI que lê listas JSON por linha da entrada padrão e imprime, por linha, uma lista JSON com o imposto (`tax`) de cada operação.
 - [utils.py](utils.py) – funções utilitárias para leitura e processamento de dados.
 - [enums.py](enums.py) – arquivo para enumerações. Atualmente contém somente os dois tipos de operação (`buy` e `sell`).
 - [tests/](tests) – arquivos de testes automatizados usando `pytest`.
 - [input.txt](input.txt) – exemplo de entrada.
 - [README.md](README.md) – documentação do projeto.

## Requisitos
- Python 3.11+ (o código usa `decimal.Decimal`, `enum` e `match-case`).

## Uso
O programa lê várias linhas; cada linha é uma lista JSON de operações.
Cada operação tem os campos `operation` (`buy` ou `sell`), `unit-cost` (preço unitário) e
`quantity` (quantidade). A última linha da entrada deve ser uma linha vazia.

Exemplo de execução lendo de um arquivo `input.txt`:

```bash
python main.py < input.txt
```

## Regras de Negócio
 - O programa lida com dois tipos de operações: `buy` e `sell`.
 - O percentual de imposto pago é de 20% sobre o lucro obtido na operação.
 - Taxa de isenção fiscal é de R$ 20.000,00.
 - Nenhum imposto é pago em operações de compra.
 - Fórmula de cálculo do PMP: 
```text
(quantidade_atual * media_ponderada_atual) + (quantidade_comprada * valor_de_compra) / (quantidade_atual + quantidade_comprada)
```

## Testes
Para executar os testes automatizados (na raiz do projeto):

```bash
pytest -q
```

## Observações
- O programa espera cada entrada (lista JSON) em uma linha única. Quebras de linha dentro do bloco de operações JSON causarão
	erro de parsing `(JSONDecodeError)`, conforme os testes.
- Caso você queira enviar múltiplos blocos de operações com um único `input.txt`, haverá necessidade de uma quebra de linha (`\n`)
	entre cada bloco de operação. Exemplo:
```text
[{"operation":"buy", "unit-cost":10.00, "quantity": 100},{"operation":"sell", "unit-cost":15.00, "quantity": 50},]
[{"operation":"buy", "unit-cost":10.00, "quantity": 100},{"operation":"sell", "unit-cost":20.00, "quantity": 50}]
```
- Os valores monetários são tratados como `Decimal` internamente e o `tax` é impresso como `float` 
	no JSON de saída, uma vez que o JSON não suporta `Decimal`.
- Durante o enunciado do desafio é explicitado:

>Use o valor total da operação e não o lucro obtido para determinar se o imposto deve ou não ser pago.
 
- Porém durante os exemplos foi demonstrado, como na última operação do Caso #2, que caso não tenha lucro
	não há imposto. Para todos os fins o código foi escrito com base nessa exceção dos exemplos.

## Sobre o projeto
- Decidi usar `match-case` e `enum` para melhorar a legibilidade do código e separar a função `calculo_imposto` para ter
	uma lógica mais modular.
- Existem dois arquivos (`enums.py` e `utils.py`) para facilitar a escalabilidade do código, caso haja necessidade.
- Grande parte das variáveis estão como `Decimal` para melhorar a precisão numérica, uma vez que estamos trabalhando com finanças.
