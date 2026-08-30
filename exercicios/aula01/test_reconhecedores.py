import pytest
from reconhecedores import reconhece_abc, balanceado, palindromo, tokenize


def test_abc():
    assert reconhece_abc("") == True

    assert reconhece_abc("aaabbbccc") == True

    assert reconhece_abc("aabbc") == False

    assert reconhece_abc("abcabc") == False


def test_balanceado():
    assert balanceado("") == True

    assert balanceado("{[()]}") == True

    assert balanceado("def main(): { lista[0] = (1 + 2); }") == True

    assert balanceado("([)]") == False

    assert balanceado("((()") == False

    assert balanceado("())") == False


def test_palindromo():
    assert palindromo("") == True

    assert palindromo("abba") == True

    assert palindromo("ababa") == True

    assert palindromo("abaa") == False

    assert palindromo("radar") == False
    assert palindromo("abcba") == False


def test_tokenize():
    assert tokenize("x = 1;") == [
        ("ID", "x"),
        ("ASSIGN", "="),
        ("NUM", "1"),
        ("SEMI", ";"),
    ]

    tokens = tokenize("a<=-1")
    assert tokens[0] == ("ID", "a")
    assert tokens[1] == ("LE", "<=")
    assert tokens[2] == ("MINUS", "-")
    assert tokens[3] == ("NUM", "1")

    assert tokenize("   \n\t  ") == []
    assert tokenize("") == []

    with pytest.raises(ValueError):
        tokenize("x = @;")
