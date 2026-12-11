"""Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada, que
eles não protegem nada. Depois reescreva cada um.
"""

import pytest

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from erros import CupomInvalido
from frete import calcula_frete


def test_aplica_cupom():
    # Comparar duas chamadas iguais aceita qualquer resultado constante.
    # Se o cupom não desse desconto e devolvesse 100, o teste antigo passaria.
    resultado = aplica_cupom(100, "PROMO10")
    assert resultado == 90.0


def test_cupom_invalido():
    # O try/except antigo passava se o cupom inválido fosse aceito sem erro
    # ou se a função lançasse uma exceção de outro tipo, como ValueError.
    with pytest.raises(CupomInvalido):
        aplica_cupom(100, "XYZ")


# Corrigido: antes só checava "is not None", então qualquer valor passava.
# Agora confere o valor esperado: frete grátis a partir de R$ 150 e
# R$ 2,50 por kg abaixo disso (3 kg -> R$ 7,50).
def test_frete():
    assert calcula_frete(total=200, peso=3) == 0.0
    assert calcula_frete(total=100, peso=3) == 7.5


# Corrigido: antes comparava c.total() com ele mesmo, o que é sempre verdade.
# Agora compara com o valor esperado: 2 canecas x R$ 30,00 = R$ 60,00.
def test_total_carrinho():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    assert c.total() == 60.0