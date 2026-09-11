
## Parte A:

### A1

  a)R:243 cadeias. formula: |Σ⁵| = 3⁵ = 243
  b)R:364. fomula: 3⁰ + 3¹ + 3² + 3³ + 3⁴ + 3⁵ = 36
  c)R:2401. fomula:|Σⁿ| = |Σⁿ|,   7⁴ = 240

### A2

  a)R: {abab, abc, cab, cc}
  b)R: {ab, ac, b, c}
  c)R: {ababab}
  d)R: {ø}
  e)R: {ε}

### A3 

  1. Prefixo: { ε, a, ab, abc, abca, abcab }
  2. Sufixo: {  ε, a, ab, abc, abca }
  3. Prefixo prório: {  ε, a, ab, abc, abca}
  4. w possui 13 subcadeias distintas no total.

### A4 

  Teorema: Se um alfabeto Σ tem k símbolos (|Σ| = k), o número de palavras de tamanho n é dado por |Σⁿ| = kⁿ.
  Prova por indução em n:
    Base (n = 0):
      A única palavra de tamanho 0 é a palavra vazia (ε), logo Σ⁰  = {ε} e |Σ⁰| = 1. Pela fórmula: k⁰ = 1. A base é válida.
    Hipótese de Indução:
      Assumimos que a fórmula vale para um n ≥ 0 qualquer: |Σⁿ| = kⁿ.
    Passo Indutivo (n + 1):
      Queremos provar que |Σⁿ⁺¹| = kⁿ⁺¹.  Uma palavra de tamanho n + 1 é formada concatenando uma  palavra de tamanho n com um símbolo de Σ: Σⁿ⁺¹ = Σⁿ · Σ
    O total de combinações é o produto dos tamanhos: |Σⁿ⁺¹| = |Σⁿ| × |Σ|
    Aplicando a hipótese (|Σⁿ| = kⁿ) e o tamanho do alfabeto (|Σ| = k): |Σⁿ⁺¹| = kⁿ × k = kⁿ⁺¹

A propriedade vale para n + 1. ∎


### A5 

  1. Pra n par fomula:|Σ|ⁿ/² = 2ⁿ/²  ➔  |Σ| = 2
    justificativa: Se a cadeia tem tamanho par, a cadeia se divide perfeitamente no meio. e so podemos escolher livremente ate posições até n/2. As posições restantes são determinadas de forma unívoca para espelha a primeira metade.

  2. Pra n impar fomular: |Σ|⁽ⁿ⁺¹⁾/² = 2⁽ⁿ⁺¹⁾/²  ➔  |Σ| = 2
    justificativa: Se a cadeia tem tamanho ímpar, existe um caractere central. Temos liberdade para escolher os caracteres até a metade exata, o que inclui a posição central.A quantidade de posições livres é dada por (n+1)/2. 


## Parte B:

### B1
  falso. ø é o conjunto vazio (não possui elementos, tamanho 0), enquanto  é um conjunto que possui um elemento: {ε} a palavra vazia (tamanho 1).

### B2
  Verdadeiro. Zero repetições de qualquer conjunto gera a palavra vazia (ε). Logo, ∅* = {ε}.

### B3
  Falso. Concatenar qualquer linguagem com o vazio não forma palavras: L · ∅ = ∅.

### B4
  Verdadeiro. Repetir um conjunto que já contém todas as repetições possíveis não cria nada novo: (L*)* = L*.

### B5
  Verdadeiro. Como L* inclui ε (0 repetições) e L⁺ exige ao menos 1 repetição, L⁺ = L* só ocorre se ε ∈ L.

### B6
  Verdadeiro. Reverter uma concatenação inverte a ordem dos blocos: (L₁ · L₂)ᴿ = L₂ᴿ · L₁ᴿ.

### B7
  Falso. Ter interseção vazia não zera a concatenação. Contraexemplo: se L₁ = {a} e L₂ = {b}, então L₁ ∩ L₂ = ∅, mas L₁ · L₂ = {ab} ≠ ∅.

### B8
  Falso. O fecho de uma linguagem finita (com palavras não vazias) gera infinitas repetições. Exemplo: para L = {a}, L* = {ε, a, aa, aaa, ...} é infinito.

### B9
  Verdadeiro. Σ* é infinito enumerável: podemos ordenar e listar todas as cadeias por tamanho (ordem lexicográfica).

### B10
  Falso. O conjunto de todas as linguagens é o conjunto das partes 𝒫(Σ*) ou 2^(Σ*). Pelo Teorema de Cantor, as partes de um conjunto enumerável formam um conjunto infinito não enumerável.

## Parte C:

### C1

  1. L₁ = { w ∈ Σ* | primeiro(w) ≠ último(w) },Exemplos pertencentes: {ab,aab,bba}. Exemplos não pertencentes: {aa,bb}

  2. L₂ = { w ∈ Σ | número de ocorrências de a em w é múltiplo de 3 }, Exemplos pertencentes: {bbb,aaa,bababa}. Exemplos não pertencentes: {a,aababa}

  3. L₃ = { w ∈ Σ | bb não ocorre como subcadeia de w }, Exemplos pertencentes: {a,ab,abab}. Exemplos não pertencentes: {abb,abba }

  4. L₄ = { w ∈ Σ | |w| é par e o primeiro símbolo de w é igual ao último símbolo de w }, Exemplos pertencentes: {aa,bb,abba }. Exemplos não pertencentes: {ab,aba }

  5. L₅ = { aⁱbʲaᵏ | i + k = j, i,j,k ≥ 0 }, Exemplos pertencentes:{ab,ba,aabb }. Exemplos não pertencentes: {aa,aab }


### C2

  1. sim, Precisa apenas lembrar o primeiro símbolo e verificar o último.
  2. sim, Basta controlar a quantidade de as módulo 3.
  3. sim, Basta lembrar se o símbolo anterior era b.
  4. sim, Pode controlar paridade e lembrar o primeiro símbolo.
  5. não, Precisa comparar quantidades arbitrariamente grandes de as e bs.

## Parte E:

from itertools import product

def enumerar(sigma):
    n = 0
    while True:
        for cadeia in product(sigma, repeat=n):
            yield ''.join(cadeia)
        n += 1

# Imprimindo a 1000ª cadeia
gerador = enumerar(['a', 'b', 'c'])
for _ in range(1000):
    cadeia = next(gerador)
print(f"A 1000ª cadeia é: {cadeia}") # Saída: bbaaac


1. justificativa1: Esse gerador é uma prova construtiva de que Σ* é enumerável, pois fornece explicitamente um procedimento que lista todas as cadeias de Σ*, uma por uma, usando os números naturais como índices. Toda cadeia finita aparece em algum momento do processo
2. justificativa2: Por outro lado, não existe um gerador análogo que enumere todas as linguagens sobre Σ. Uma linguagem é um subconjunto de Σ*, portanto o conjunto de todas as linguagens é 2^Σ*. Embora Σ* seja enumerável, seu conjunto das partes 2^Σ* é incontável pelo argumento diagonal de Cantor. Como um gerador infinito só pode enumerar elementos por índices naturais, ele não pode listar todas as linguagens sobre Σ.
