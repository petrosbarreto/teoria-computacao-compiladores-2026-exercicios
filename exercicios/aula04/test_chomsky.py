import pytest
from chomsky import classificar, explicar, valida_gramatica


# --- TESTES TIPO 3 ---
def test_tipo3_direita():
    assert (
        classificar({"S"}, {"a", "b"}, [(["S"], ["a", "S"]), (["S"], ["b"])], "S") == 3
    )


def test_tipo3_esquerda():
    assert (
        classificar({"S", "A"}, {"0", "1"}, [(["S"], ["A", "1"]), (["A"], ["0"])], "S")
        == 3
    )


# --- TESTES TIPO 2 ---
def test_nao_mistura_orientacao():
    assert (
        classificar(
            {"S", "A"},
            {"a", "b"},
            [(["S"], ["a", "A"]), (["A"], ["S", "b"]), (["A"], [])],
            "S",
        )
        == 2
    )


def test_tipo2_sanduiche():
    assert (
        classificar({"S"}, {"a", "b"}, [(["S"], ["a", "S", "b"]), (["S"], [])], "S")
        == 2
    )


def test_explicar_tipo2():
    msg = explicar({"S"}, {"a", "b"}, [(["S"], ["a", "S", "b"]), (["S"], [])], "S")
    assert (
        msg == "Tipo 2. Não é tipo 3: a produção S → aSb tem terminal após a variável."
    )


# --- TESTES TIPO 1 ---
def test_tipo1_anbncn():
    assert (
        classificar(
            {"S", "B"},
            {"a", "b", "c"},
            [
                (["S"], ["a", "B", "S", "c"]),
                (["S"], ["a", "B", "c"]),
                (["B", "a"], ["a", "B"]),
                (["B", "b"], ["b", "b"]),
            ],
            "S",
        )
        == 1
    )


def test_tipo1_contexto_simples():
    assert (
        classificar(
            {"S", "A", "B"}, {"a"}, [(["S"], ["A", "B"]), (["a", "B"], ["a", "a"])], "S"
        )
        == 1
    )


# --- TESTES TIPO 0 ---
def test_tipo0_encurta():
    assert (
        classificar(
            {"S", "A", "B"},
            {"a", "b"},
            [(["S"], ["a", "A", "B", "b"]), (["A", "B"], [])],
            "S",
        )
        == 0
    )


def test_tipo0_encurta_simples():
    assert (
        classificar(
            {"S", "X"}, {"a"}, [(["S"], ["a", "X", "a"]), (["X", "a"], ["a"])], "S"
        )
        == 0
    )


# --- TESTES VALIDAÇÃO ---
def test_valida_detecta_improdutiva():
    problemas = valida_gramatica(
        {"S", "X"}, {"a"}, [(["S"], ["a"]), (["X"], ["X", "a"])], "S"
    )
    assert any("improdutiva" in p.lower() for p in problemas)


def test_valida_detecta_varios_erros():
    problemas = valida_gramatica(
        {"S", "A", "a"}, {"a", "b"}, [(["S"], ["b", "A"]), (["A"], ["c"])], "S"
    )

    erros = " ".join(problemas).lower()
    assert "em comum" in erros  # Interseção do 'a'
    assert "não está em v ∪ σ" in erros  # Símbolo 'c' desconhecido
