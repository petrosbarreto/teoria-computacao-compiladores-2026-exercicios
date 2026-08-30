## Parte A

### A1

_**Sistema Gerador:**_ É um Sistema que produz cadeias válidas a parti de um conjuto de regras iniciais
_**Exemplo:**_ um gerador de cpf.
_**Sistema Reconhecedor:**_ É um Sistema que recebe uma cadeia já pronta e decide se ela é pertence ou não (true ou false).
_**Exemplo:**_ como institução valida o cpf sem precisa checar todo o banco de dados.

### A2

  ***A:*** Apenas estado (Autômato Finito). Só é preciso verificar se a primeira    letra é 'a'.

  ***B:*** Pilha (Autômato de Pilha). É necessário empilhar para contar a quantidade de 'a' e depois desempilhar para comparar com a quantidade de 'b'.

  ***C:*** Apenas estado (Autômato Finito). Basta um ciclo de estados (contando 1, 2, 3) até a cadeia acabar olhando se acabar no 3.

  ***D:*** Pilha (Autômato de Pilha). A memória em pilha é necessária para armazenar a primeira parte e ler de forma reversa a segunda parte.

  ***E:*** Máquina de Turing (Memória livre/ilimitada). Como são 3 caracteres diferentes com a mesma restrição de quantidade, uma única pilha não é suficiente para comparar todos simultaneamente. 


### A3

código-fonte: total = preco * 2 + 5;
      │
      ▼
┌─────────────────────┐
│ 1. ANÁLISE LÉXICA   │  
│ (scanner)           │  
└─────────┬───────────┘
          │ [ID:total] [=] [ID:preco] [*] [NUM:2] [+] [NUM:5] [Delimitador: ; ]
          ▼
┌─────────────────────┐
│ 2. ANÁLISE SINTÁTICA│  
│ (parser)            │  
└─────────┬───────────┘
          │        =    "atribua 'total' ao resultado de 5 + ('preco' * 2)"
          │       ╱ ╲
          │    total +   "soma 5 pelo resultado de ( 'preco' * 2)"
          │         ╱ ╲
          │        5   *   "mutiplica 'preco' por 2"
          │           ╱ ╲
          │        preco 2
          ▼
┌─────────────────────┐
│ 3. ANÁLISE SEMÂNTICA│ "ele ira converte int parar float pra evita erros"
                      │
└─────────┬───────────┘
          |         =
          |       / \ 
          |    total +
          |         / \ 
          |        * int_to_float 
          |      / \     |
          |     /   \    5
          |  preco int_to_float
          |             |
          |             2
          |
          ▼

┌─────────────────────┐
│ 4. CÓDIGO INTERMED. │ t1 = int_to_float(2)
│                     │ t2 = preco * t1
|                     | t3 = int_to_float(5)
|                     | t4 = t2 + t3
└─────────┬───────────┘ total = t4
          ▼
┌─────────────────────┐
│ 5. OTIMIZAÇÃO       │ t1 = preco * 2.0
└─────────┬───────────┘ total = t1 + 5.0
          ▼
┌─────────────────────┐
│ 6. GERAÇÃO DE CÓDIGO│ MOVF preco, R1 // Move o valor de 'preco' para o registrador R1
|                     | MULF 2.0, R1 // Multiplica o valor em R1 pela constante 2.0 (t1 = preco * 2.0)
|                     | MOVF R1, R2 // Move o resultado para R2
|                     | ADDF 5.0, R2 // Soma a constante 5.0 ao R2 (total = t1 + 5.0)
|                     | MOVF R2, total // Salva o resultado final na variável 'total' na memória
│                     │  
└─────────────────────┘


### A4 

  **Sem Representação intermediária:** seria necessário 20 tradutores completos (4 linguagens x 5 arquiteturas).
  ***Com Representação intermediária:*** são necessários apenas 9 módulos de tradução (4 módulos de front-end traduzindo para a IR + 5 módulos de back-end traduzindo da IR para a máquina).
  ***Vantagens da utilização com IR:*** o LLVM adota essa estratégia devido sua escalabilidade e isolamento dessa forma permitido adiciona uma nova linguagem de programação bastando somente adiciona 1 front-end que traduz pra IR que automaticamente iria funciona em todas arquitetura existentes no projeto poupando tempo e esforço.


### A5 

  ***gcc(C) :*** Compilador nativo (AOT - Ahead of Time). Justificativa: Traduz código C diretamente para o código de máquina da arquitetura alvo (binário executável).
  ***CPython:*** Híbrido. Justificativa : Ele realiza um processo de duas etapas.Compila o .py para um bytecode intermediário (.pyc) e, em seguida, uma Máquina Virtual (PVM) interpreta e executa esse bytecode 
  ***Java + JVM:*** Híbrido. Justificativa : O javac atua como um compilador que traduz o código-fonte Java para um bytecode universal (arquivos .class). A JVM (Java Virtual Machine) pega esse bytecode e o executa. 
  ***tsc(TypeScript):*** Compilador. Justificativa : Ele não gera código de máquina ou bytecode. O tsc analisa o código escrito em TypeScript e o traduz para outra linguagem de alto nível, o JavaScript, para que possa rodar em navegadores ou no Node.js.
  ***V8(JavaScript):*** Híbrido justificativa :  ele começa interpretando o código para rodar rápido, mas possui um motor de compilação _Just-In-Time_ (JIT) que, em tempo de execução, transforma os trechos de código mais executados diretamente em código de máquina nativo hiper-otimizado.
  ***rustc:*** Compilador. justificativa : Assim como o gcc, ele analisa o código Rust e gera um arquivo binário executável em código de máquina nativo antes de o programa rodar.



## Parte B

### B1

<KW, "while">
<LPAREN, "(">
<ID, "qtd">
<LE, "<">
<NUM, "100">
<ID, "preco">
<ASSIGN, "=">
<ID, "preco">
<MINUS, "-">
<NUM, "0.5">
<SEMI, ";">
<ID, "qtd">
<ASSIGN, "=">
<ID, "qtd">
<PLUS, "+">
<NUM, "1">
<SEMI, ";">
<RBRACE, "}">

### B2

caracteres problema é a ambiguidade. Sem a regra do maior casamento (longest match), o scanner pode cortar os caracteres precocemente, gerando tokens separados que mudam a lógica e quebram a análise.
_**Duas possivel tokenizações:**_ 1: com a regra de longest match: <ID, "a"> <LE, "<="> <NUM, "-1">
2: sem a regra longest match: <ID, "a"> <LT, "<"> <ASSIGN, "="> <MINUS, "-"> <NUM, "1">

### B3

Em 'x = = 5;', o scanner (Fase Léxica) detecta o erro léxico. Ele espera encontrar um operador válido (como '==') e o espaço quebra o reconhecimento do token.
Em 'y = z + 1;' onde 'z' não foi declarado, o scanner não detecta o erro, pois para a Fase Léxica, 'z' é apenas um identificador (ID) válido. O erro de variável não declarada só será detectado posteriormente na fase Semântica.

## Parte D

### D1
  A impossibilidade ocorre porque criamos um paradoxo usando contradição. Se tentarmos criar um programa (H) que analisa se outro programa termina, podemos criar um segundo programa (T) que faça exatamente o oposto do que H prevê. Olhando esses 2 programas de fora, em um quadro maior, o sistema entra em colapso: se H diz que T para, T entra em loop. Se H diz que T entra em loop, T para. A resposta final é um paradoxo onde a execução não termina. Por isso, é impossível um programa reconhecer cadeias dessa forma. 
