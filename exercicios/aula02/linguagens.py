from itertools import product


def sigma_n(sigma: set[str], n: int) -> set[str]:
    """Retorna todas as cadeias de tamanho exatamente n sobre o alfabeto sigma."""
    if n == 0:
        return {""}
    # product gera todas as combinações possíveis com repetição
    return {"".join(p) for p in product(sigma, repeat=n)}


def sigma_star(sigma: set[str], limite: int) -> set[str]:
    """Retorna o fecho de Kleene (Σ*) truncado até um limite de tamanho de cadeia."""
    resultado = set()
    for i in range(limite + 1):
        resultado.update(sigma_n(sigma, i))
    return resultado


def concat(L1: set[str], L2: set[str]) -> set[str]:
    """Retorna a concatenação das linguagens L1 e L2."""
    # Se uma delas for vazio (∅), a concatenação aniquila e vira ∅
    if not L1 or not L2:
        return set()
    return {w1 + w2 for w1 in L1 for w2 in L2}


def potencia(L: set[str], n: int) -> set[str]:
    """Retorna a linguagem L concatenada consigo mesma n vezes (Lⁿ)."""
    if n == 0:
        return {""}
    resultado = {""}
    for _ in range(n):
        resultado = concat(resultado, L)
    return resultado


def kleene(L: set[str], n_max: int) -> set[str]:
    """Retorna o fecho de Kleene (L*) truncado até n_max concatenações."""
    resultado = set()
    for i in range(n_max + 1):
        resultado.update(potencia(L, i))
    return resultado


def positivo(L: set[str], n_max: int) -> set[str]:
    """Retorna o fecho positivo (L⁺) truncado até n_max concatenações."""
    resultado = set()
    for i in range(1, n_max + 1):
        resultado.update(potencia(L, i))
    return resultado


def reverso(L: set[str]) -> set[str]:
    """Retorna a linguagem com todas as cadeias invertidas (Lᴿ)."""
    return {w[::-1] for w in L}


def complemento(L: set[str], sigma: set[str], limite: int) -> set[str]:
    """Retorna o complemento da linguagem (Σ* - L) truncado em um limite."""
    universo = sigma_star(sigma, limite)
    return universo - L


def prefixos(w: str) -> set[str]:
    """Retorna o conjunto de todos os prefixos de uma cadeia."""
    return {w[:i] for i in range(len(w) + 1)}


def sufixos(w: str) -> set[str]:
    """Retorna o conjunto de todos os sufixos de uma cadeia."""
    return {w[i:] for i in range(len(w) + 1)}


def subcadeias(w: str) -> set[str]:
    """Retorna o conjunto de todas as subcadeias de uma cadeia."""
    resultado = {""}
    for i in range(len(w)):
        for j in range(i + 1, len(w) + 1):
            resultado.add(w[i:j])
    return resultado


def ordem_canonica(sigma: set[str], n: int) -> list[str]:
    """Retorna as primeiras n cadeias de Σ* em ordem canônica (tamanho, depois alfabética)."""
    if n == 0:
        return []

    resultado = [""]
    if n == 1:
        return resultado

    alfabeto_ordenado = sorted(list(sigma))
    tamanho = 1

    while len(resultado) < n:
        for p in product(alfabeto_ordenado, repeat=tamanho):
            resultado.append("".join(p))
            if len(resultado) == n:
                return resultado
        tamanho += 1
    return resultado


def eh_palindromo(w: str) -> bool:
    """Verifica se a cadeia é um palíndromo sem usar slicing reverso."""
    esq, dir = 0, len(w) - 1
    while esq < dir:
        if w[esq] != w[dir]:
            return False
        esq += 1
        dir -= 1
    return True


def verificar_identidades() -> dict[str, bool]:
    """Verificação empírica das propriedades de linguagens formais."""
    L1 = {"a", "ab"}
    L2 = {"b", ""}
    limite = 6

    def kleene_limitado(L: set[str], max_len: int) -> set[str]:
        resultado = {""}
        mudou = True
        while mudou:
            tamanho_anterior = len(resultado)
            novos = {w1 + w2 for w1 in resultado for w2 in L if len(w1 + w2) <= max_len}
            resultado.update(novos)
            if len(resultado) == tamanho_anterior:
                mudou = False
        return resultado

    L1_star = kleene_limitado(L1, limite)
    L1_star_star = kleene_limitado(L1_star, limite)

    return {
        "(L*)* == L*": L1_star == L1_star_star,
        "L·{ε} == L": concat(L1, {""}) == L1,
        "L·∅ == ∅": concat(L1, set()) == set(),
        "(L1L2)ᴿ == L2ᴿ L1ᴿ": reverso(concat(L1, L2))
        == concat(reverso(L2), reverso(L1)),
    }
