import pytest
from src.checkout import calcular_valor_final

def test_compra_simples_sem_desconto_com_frete():
    assert calcular_valor_final(100.0) == 120.0

def test_compra_simples_com_cupom_verao10():
    assert calcular_valor_final(100.0, cupom="VERAO10") == 110.0

def test_frete_gratis_por_valor_compra():
    assert calcular_valor_final(250.0) == 250.00

def test_cliente_vip_frete_gratis():
    assert calcular_valor_final(50.0, e_vip=True) == 50.00


def test_erro_cupom_expirado():
    with pytest.raises(ValueError, match="O cupom informado esta expirado."):
        calcular_valor_final(100.0, cupom="INVERNO20")


def test_erro_valor_compra_invalido():
    with pytest.raises(ValueError, match="O valor da compra deve ser maior que zero."):
        calcular_valor_final(0.0)


def test_cupom_invalido_levanta_value_error():
    with pytest.raises(ValueError, match="Cupom invalido."):
        calcular_valor_final(100.0, "CUPOM_QUE_NAO_EXISTE", False)


@pytest.mark.parametrize("valor, cupom, vip, esperado", [
    (200.0, None, False, 200.00),
    (200.01, None, False, 200.01),
    (222.23, "VERAO10", False, 200.01),
    (100.0, "verao10", True, 90.00)
])
def test_cenarios_limite_e_combinados(valor, cupom, vip, esperado):
    assert calcular_valor_final(valor, cupom, vip) == esperado



def test_cupom_festa20_com_frete():
    assert calcular_valor_final(100.0, cupom="FESTA20") == 100.00


def test_cupom_black_friday():
    # R$ 100.00 com 30% de desconto = R$ 70.00 + R$ 20.00 frete = R$ 90.00
    assert calcular_valor_final(100.0, cupom="BLACK30") == 90.00


