from typing import Tuple, List, Set

Producao = Tuple[List[str], List[str]]


def formatar_prod(lhs: List[str], rhs: List[str]) -> str:
    """Formata a produção de listas para a string amigável (ex: S → aSb)."""
    esq = "".join(lhs)
    dir_ = "".join(rhs) if rhs else "ε"
    return f"{esq} → {dir_}"


def analisar_tipo(
    V: Set[str], Sigma: Set[str], P: List[Producao], S: str
) -> Tuple[int, str]:
    """
    Motor central que analisa a gramática.
    Retorna o tipo (int) e a explicação textual (str).
    """
    is_tipo2 = all(len(lhs) == 1 and lhs[0] in V for lhs, rhs in P)

    if is_tipo2:
        tem_direita_estrita = False
        tem_esquerda_estrita = False

        for lhs, rhs in P:
            vars_no_rhs = [sym for sym in rhs if sym in V]

            if len(vars_no_rhs) > 1:
                return (
                    2,
                    f"Tipo 2. Não é tipo 3: a produção {formatar_prod(lhs, rhs)} tem mais de uma variável no lado direito.",
                )

            if len(vars_no_rhs) == 1:
                var = vars_no_rhs[0]
                idx = rhs.index(var)

                is_direita = idx == len(rhs) - 1
                is_esquerda = idx == 0

                if not is_direita and not is_esquerda:
                    return (
                        2,
                        f"Tipo 2. Não é tipo 3: a produção {formatar_prod(lhs, rhs)} tem terminal após a variável.",
                    )

                if is_direita and not is_esquerda:
                    tem_direita_estrita = True
                if is_esquerda and not is_direita:
                    tem_esquerda_estrita = True

        if tem_direita_estrita and tem_esquerda_estrita:
            return (
                2,
                "Tipo 2. Não é tipo 3: a gramática mistura orientações (esquerda e direita).",
            )

        return 3, "Tipo 3. Gramática regular."

    else:
        s_na_direita = any(S in rhs for _, rhs in P)

        for lhs, rhs in P:
            if not any(sym in V for sym in lhs):
                return (
                    0,
                    f"Tipo 0. Não é tipo 1: o lado esquerdo {formatar_prod(lhs, rhs)} não possui variável.",
                )

            if len(lhs) > len(rhs):
                if lhs == [S] and len(rhs) == 0 and not s_na_direita:
                    continue
                return (
                    0,
                    f"Tipo 0. Não é tipo 1: a produção {formatar_prod(lhs, rhs)} encolhe a cadeia.",
                )

        return 1, "Tipo 1. Sensível ao contexto."


def classificar(V: Set[str], Sigma: Set[str], P: List[Producao], S: str) -> int:
    """Devolve a classe da gramática (3, 2, 1 ou 0)."""
    tipo, _ = analisar_tipo(V, Sigma, P, S)
    return tipo


def explicar(V: Set[str], Sigma: Set[str], P: List[Producao], S: str) -> str:
    """Devolve a justificativa por extenso da classificação."""
    _, msg = analisar_tipo(V, Sigma, P, S)
    return msg


def valida_gramatica(
    V: Set[str], Sigma: Set[str], P: List[Producao], S: str
) -> List[str]:
    """Valida a estrutura formal da gramática e retorna lista de problemas."""
    problemas = []

    inter = V.intersection(Sigma)
    if inter:
        problemas.append(f"V e Σ têm símbolos em comum: {inter}")

    if S not in V:
        problemas.append(f"Símbolo inicial '{S}' não está em V.")

    validos = V.union(Sigma)
    for lhs, rhs in P:
        for sym in lhs + rhs:
            if sym not in validos and sym != "":
                problemas.append(f"Símbolo '{sym}' não está em V ∪ Σ.")

    for lhs, rhs in P:
        if not any(sym in V for sym in lhs):
            problemas.append(
                f"Produção {formatar_prod(lhs, rhs)} não possui variável à esquerda."
            )

    alcancaveis = {S}
    mudou = True
    while mudou:
        mudou = False
        for lhs, rhs in P:
            if any(sym in alcancaveis for sym in lhs):
                for sym in rhs:
                    if sym in V and sym not in alcancaveis:
                        alcancaveis.add(sym)
                        mudou = True

    inalcancaveis = V - alcancaveis
    if inalcancaveis:
        problemas.append(f"Variáveis inalcançáveis a partir de S: {inalcancaveis}")

    produtivas = set()
    mudou = True
    while mudou:
        mudou = False
        for lhs, rhs in P:
            if all((sym in Sigma or sym in produtivas) for sym in rhs):
                for sym in lhs:
                    if sym in V and sym not in produtivas:
                        produtivas.add(sym)
                        mudou = True

    improdutivas = V - produtivas
    if improdutivas:
        problemas.append(
            f"Variáveis improdutivas (não geram terminais): {improdutivas}"
        )

    return problemas
