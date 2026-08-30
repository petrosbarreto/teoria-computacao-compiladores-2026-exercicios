import re


def reconhece_abc(cadeia: str) -> bool:
    """
    Verifica se a string tem o formato exato de a^n b^n c^n.
    Retorna True se tiver a mesma quantidade de a, b e c nessa ordem.
    """
    if len(cadeia) % 3 != 0:
        return False

    n = len(cadeia) // 3
    string_esperada = ("a" * n) + ("b" * n) + ("c" * n)
    return cadeia == string_esperada


def balanceado(cadeia: str) -> bool:
    """
    Usa uma pilha para checar se os parênteses, chaves e colchetes estão fechando corretamente.
    Ignora os outros caracteres da string.
    """
    pilha = []
    pares = {")": "(", "]": "[", "}": "{"}

    for char in cadeia:
        if char in pares.values():
            pilha.append(char)
        elif char in pares.keys():
            if len(pilha) == 0 or pilha.pop() != pares[char]:
                return False

    return len(pilha) == 0


def palindromo(cadeia: str) -> bool:
    """
    Testa se a string é um palíndromo usando apenas as letras 'a' e 'b'.
    Compara o primeiro caractere com o último e vai avançando para o meio.
    """
    for char in cadeia:
        if char != "a" and char != "b":
            return False

    esquerda = 0
    direita = len(cadeia) - 1

    while esquerda < direita:
        if cadeia[esquerda] != cadeia[direita]:
            return False
        esquerda += 1
        direita -= 1

    return True


def tokenize(codigo: str) -> list[tuple[str, str]]:
    """
    Lê o código e transforma em uma lista de tokens (tipo, valor) usando regex.
    Pula os espaços em branco e levanta um erro se achar um caractere inválido.
    """
    regras = [
        ("LE", r"<="),
        ("GE", r">="),
        ("EQ", r"=="),
        ("NE", r"!="),
        ("LT", r"<"),
        ("GT", r">"),
        ("ASSIGN", r"="),
        ("PLUS", r"\+"),
        ("MINUS", r"-"),
        ("MUL", r"\*"),
        ("DIV", r"/"),
        ("SEMI", r";"),
        ("LPAREN", r"\("),
        ("RPAREN", r"\)"),
        ("LBRACE", r"\{"),
        ("RBRACE", r"\}"),
        ("NUM", r"\d+"),
        ("ID", r"[A-Za-z_][A-Za-z0-9_]*"),
        ("SKIP", r"[ \t\n\r]+"),
        ("MISMATCH", r"."),
    ]

    regex_combinada = "|".join(f"(?P<{tipo}>{regex})" for tipo, regex in regras)
    tokens = []

    for match in re.finditer(regex_combinada, codigo):
        tipo = match.lastgroup
        if tipo is None:
            continue

        lexema = match.group(tipo)

        if tipo == "SKIP":
            continue
        elif tipo == "MISMATCH":
            raise ValueError(f"Caractere inválido encontrado: '{lexema}'")

        tokens.append((tipo, lexema))

    return tokens
