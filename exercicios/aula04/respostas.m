
## Parte A

### A1
  Tipo: 3 (Regular)
  Justificativa: Nenhuma produção a impede de ser do Tipo 3. 

### A2
  Tipo: 3 (Regular)
  Justificativa: Todas as produções geram, no máximo, uma variável seguida de um terminal (`S0`, `S1`).

### A3
  Tipo: 2 (Livre de contexo)
  Justificativa: Impede o Tipo 3 (Regular) devido à produção `S → 0S1`. O Tipo 3 não permite terminais em ambos os lados da variável simultaneamente polindromos.

### A4
  Tipo: 2 (Livre de contexo)
  Justificativa: Impede o Tipo 3 devido à mistura de linearidade. Possui regras à direita (`0S`) e regras à esquerda (`S1`). O Tipo 3 exige que a gramática seja estritamente à direita OU estritamente à esquerda, não ambas.

### A5
  Tipo: 1 (Sensivel ao contexo)
  Justificativa: Impede o Tipo 2 (Livre) devido às produções `cB → Bc` e `bB → bb`. O Tipo 2 exige que o lado esquerdo da produção contenha apenas uma única variável isolada.

### A6
  Tipo: 2 (Livre de contexo)
  Justificativa: Impede o Tipo 3 devido à produção `S → AB`. O Tipo 3 só permite que uma variável gere no máximo uma variável no lado direito.

### A7
  Tipo: 1 (Sensivel ao contexo)
  Justificativa: Impede o Tipo 2 devido à produção `AB → BA`.

### A8
  Tipo: 0 (Irrestrita)
  Justificativa: Impede o Tipo 1 (Sensível) devido à produção `aA → ε`.

### A9
  tipo: 3 (Regular)
  Justificativa: Todas as regras geram no máximo um terminal seguido de uma variável (`aB`, `bS`) ou a palavra vazia.

### A10
  Tipo: 2 (Livre de contexo)
  Justificativa: Impede o Tipo 3 devido à produção `S → aSa`.
  

## Parte B

###A1
  Classe: Regular
  Justificativa: Basta verificar os dois últimos símbolos. Um AFD consegue fazer isso.
  
###A2
  Classe: LLC
  Justificativa: É necessário comparar a quantidade de 0s e 1s.
  GLC: S → 0S1 | ε.
###A3
  Classe: LSC 
  Justificativa: Não é LLC, pois precisa comparar três quantidades. Pode ser reconhecida por uma MT limitada linearmente.
###A4
  Classe: Recursiva
  Justificativa: Uma MT pode dividir a entrada ao meio e comparar as duas metades. Não é LLC.
###A5
  Classe: LLC 
  Justificativa: É a linguagem dos palíndromos de tamanho par.
  GLC: S → aSa | bSb | ε.
###A6
  Classe: Recursiva
  Justificativa: Uma MT conta os as e verifica se n = k² para algum k.
###A7
  Classe: Recursiva
  Justificativa: Uma MT conta os as e testa se n possui algum divisor diferente de 1 e dele mesmo.
###A8
  Classe: RE 
  Justificativa: Podemos simular M sobre todas as cadeias em paralelo e aceitar quando alguma for aceita. É indecidível.
###A9
  Classe: Não RE 
  Justificativa: É o complemento de B8. Se B9 fosse RE, B8 também seria decidível, contradizendo a indecidibilidade de B8.
###A10
  Classe: LLC
  Justificativa: Estruturas como `{ }` e `[ ]` no JSON podem ser aninhadas de forma recursiva, funcionando de forma idêntica à validação de fechamento de parênteses, que exige uma Pilha.

###A_extra
  
  B4 e B5 não estão na mesma classe porque ww exige comparar duas cópias na mesma ordem, enquanto wwᴿ transforma a segunda parte em uma cópia invertida, permitindo que uma pilha faça a comparação naturalmente.

## Parte C

### C1 
  Gramática tipo 2 : S → aS | 
  Gramática tipo 3 : S → aS | 

### C2
  Gramática: S → aSB | SB → ab | B → b 
  GLC equivalente : S → aSb | ab 

### C3 

  R: Falsa. O tipo de uma gramática não determina a classe mais restrita da linguagem que ela gera. Uma GLC que não é regular pode gerar uma linguagem regular, desde que essa linguagem também possa ser gerada por alguma gramática tipo 3.


## Parte D

### D1 

a) identificadores começam com letra ou _
  Classe: Regular (Tipo 3)
  Fase do Compilador: Análise Léxica (Lexer / Tokenizer)

b) todo { tem um } correspondente
  Classe: Livre de Contexto (Tipo 2)
  Fase do Compilador: Análise Sintática (Parser)

c) toda variável usada foi declarada
  Classe: Sensível ao Contexto (Tipo 1)
  Fase do Compilador: Análise Semântica

d) o número de argumentos de uma chamada casa com a assinatura
  Classe: Sensível ao Contexto (Tipo 1)
  Fase do Compilador: Análise Semântica

e) literais de string são delimitados por "
  Classe: Regular (Tipo 3)
  Fase do Compilador: Análise Léxica

f) return em função void não pode ter expressão
  Classe: Sensível ao Contexto (Tipo 1)
  Fase do Compilador: Análise Semântica


### D2

  Isso impede que uma GLC verifique diretamente regras que exigem comparar duas partes arbitrariamente distantes e exigir que sejam idênticas, como em wcw. Em linguagens de programação, regras desse tipo são normalmente verificadas por outras etapas do compilador, como análise semântica, tabelas de símbolos ou código específico, em vez de pelo parser baseado em GLC.


### D3

  Como o CPython resolve: Ele joga o problema para a fase anterior (o Tokenizer/Lexer). O analisador léxico do Python mantém internamente uma pilha (stack) dos níveis de indentação. Toda vez que uma linha tem mais espaços que a anterior, o lexer injeta um token artificial chamado INDENT. Quando a indentação diminui, ele ejeta um ou mais tokens DEDENT.
  O que isso nos diz: Prova que as GLCs são pouco expressivas para layouts baseados em espaçamento. A solução do Python transforma espaços visuais em "chaves e colchetes virtuais". Para o Parser, um INDENT e DEDENT funcionam exatamente como o { e } da linguagem C, permitindo que a árvore sintática seja construída de forma tradicional e livre de contexto.


## parte F

### F1

Considere a linguagem:

L = "{ww | w ∈ {a,b}*}"

Ela é sensível ao contexto, pois uma GSC pode usar símbolos auxiliares e regras dependentes do contexto para copiar "w" e produzir uma segunda ocorrência de "w". A construção utiliza regras que não diminuem o tamanho da forma sentencial ("|α| ≤ |β|").

Para "w = ab", queremos obter:

"ww = abab"

A derivação, usando símbolos auxiliares para representar os símbolos que serão copiados, tem a forma:

"S ⇒* abab"

isto é, a gramática primeiro produz a primeira cópia "ab", mantém marcadores para os símbolos "a" e "b" e depois transforma esses marcadores na segunda cópia, também na ordem "ab".

A linguagem não é livre de contexto porque uma GLC possui essencialmente uma pilha. Ao armazenar "w", a pilha devolve seus símbolos na ordem inversa. Assim, ela consegue comparar "w" com "wᴿ", mas não duas cópias "w" na mesma ordem.

Já:

"{wwᴿ | w ∈ {a,b}*}"

é livre de contexto. Uma GLC é:

"S → aSa | bSb | ε"

Por exemplo:

"S ⇒ aSa ⇒ abSba ⇒ abba"

Como "w = ab" e "wᴿ = ba", temos "wwᴿ = abba".

Portanto, estruturalmente:

"ww" → exige copiar na mesma ordem → não é LLC.

"wwᴿ" → exige copiar na ordem inversa → a pilha consegue fazer → é LLC.

