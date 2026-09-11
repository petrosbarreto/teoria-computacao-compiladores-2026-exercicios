import pytest
from linguagens import (
    sigma_n,
    sigma_star,
    concat,
    potencia,
    kleene,
    positivo,
    reverso,
    complemento,
    prefixos,
    sufixos,
    subcadeias,
    ordem_canonica,
    eh_palindromo,
    verificar_identidades,
)


def test_sigma_n():
    assert sigma_n({"a", "b"}, 0) == {""}
    assert sigma_n({"a"}, 3) == {"aaa"}
    assert "ab" in sigma_n({"a", "b"}, 2)


def test_sigma_star():
    res = sigma_star({"a"}, 2)
    assert "" in res
    assert "a" in res
    assert "aa" in res
    assert "aaa" not in res


def test_concat():
    assert concat({"a", "b"}, set()) == set()  # Aniquilador
    assert concat({"a"}, {""}) == {"a"}  # Identidade
    assert concat({"a"}, {"b", "c"}) == {"ab", "ac"}


def test_potencia():
    assert potencia({"a"}, 0) == {""}
    assert potencia({"a", "b"}, 1) == {"a", "b"}
    assert potencia({"ab"}, 2) == {"abab"}


def test_kleene():
    assert kleene(set(), 3) == {""}  # ∅* = {ε}
    assert "" in kleene({"a"}, 2)
    assert "aa" in kleene({"a"}, 2)


def test_positivo():
    assert "" not in positivo({"a"}, 3)  # Não gera vazio de graça
    assert positivo(set(), 3) == set()
    assert "aa" in positivo({"a"}, 2)


def test_reverso():
    assert reverso(set()) == set()
    assert reverso({""}) == {""}
    assert reverso({"abc", "a"}) == {"cba", "a"}


def test_complemento():
    L = {"", "a"}
    comp = complemento(L, {"a", "b"}, 1)
    assert "b" in comp
    assert "a" not in comp
    assert "" not in comp


def test_prefixos():
    assert prefixos("") == {""}
    assert prefixos("a") == {"", "a"}
    assert prefixos("abc") == {"", "a", "ab", "abc"}


def test_sufixos():
    assert sufixos("") == {""}
    assert sufixos("a") == {"", "a"}
    assert sufixos("abc") == {"", "c", "bc", "abc"}


def test_subcadeias():
    assert subcadeias("") == {""}
    assert subcadeias("a") == {"", "a"}
    assert subcadeias("abc") == {"", "a", "b", "c", "ab", "bc", "abc"}


def test_ordem_canonica():
    assert ordem_canonica({"0", "1"}, 0) == []
    assert ordem_canonica({"a"}, 3) == ["", "a", "aa"]
    assert ordem_canonica({"0", "1"}, 7) == ["", "0", "1", "00", "01", "10", "11"]


def test_eh_palindromo():
    assert eh_palindromo("") == True
    assert eh_palindromo("aba") == True
    assert eh_palindromo("ab") == False


def test_verificar_identidades():
    resultados = verificar_identidades()
    assert resultados["(L*)* == L*"] == True
    assert resultados["L·{ε} == L"] == True
    assert resultados["L·∅ == ∅"] == True
    assert resultados["(L1L2)ᴿ == L2ᴿ L1ᴿ"] == True
