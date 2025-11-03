Feature: Operações básicas da calculadora
    Para realizar cálculos complexos e simples
    Como um usuário
    Eu quero usar a calculadora para somar, subtrair, multiplicar e dividir em todos os cenários possíveis
    
    # === SOMA (Addition) =========================================
    
    Scenario: Soma simples de inteiros positivos
        Given que iniciei a calculadora
        When somo 5 e 3
        Then o resultado deve ser 8

    Scenario: Soma de números negativos
        Given que iniciei a calculadora
        When somo -10 e -5
        Then o resultado deve ser -15

    Scenario: Soma de positivo e negativo (resultado positivo)
        Given que iniciei a calculadora
        When somo 10 e -3
        Then o resultado deve ser 7

    Scenario: Soma de positivo e negativo (resultado negativo)
        Given que iniciei a calculadora
        When somo -10 e 3
        Then o resultado deve ser -7
    
    Scenario: Soma com o elemento neutro (Zero)
        Given que iniciei a calculadora
        When somo 15 e 0
        Then o resultado deve ser 15
        
    Scenario: Soma de números decimais
        Given que iniciei a calculadora
        When somo 1.5 e 2.75
        Then o resultado deve ser 4.25

    # === SUBTRAÇÃO (Subtraction) =================================
    
    Scenario: Subtração simples de inteiros
        Given que iniciei a calculadora
        When subtraio 10 por 4
        Then o resultado deve ser 6

    Scenario: Subtração com resultado negativo
        Given que iniciei a calculadora
        When subtraio 4 por 10
        Then o resultado deve ser -6

    Scenario: Subtração de número negativo (soma implícita)
        Given que iniciei a calculadora
        When subtraio 10 por -4
        Then o resultado deve ser 14

    Scenario: Subtração com Zero
        Given que iniciei a calculadora
        When subtraio 10 por 0
        Then o resultado deve ser 10
        
    Scenario: Subtração de Zero por um número
        Given que iniciei a calculadora
        When subtraio 0 por 10
        Then o resultado deve ser -10

    Scenario: Subtração de números decimais
        Given que iniciei a calculadora
        When subtraio 5.5 por 1.2
        Then o resultado deve ser 4.3

    # === MULTIPLICAÇÃO (Multiplication) ============================
    
    Scenario: Multiplicação simples de inteiros
        Given que iniciei a calculadora
        When multiplico 6 por 7
        Then o resultado deve ser 42

    Scenario: Multiplicação por um número negativo
        Given que iniciei a calculadora
        When multiplico 5 por -3
        Then o resultado deve ser -15

    Scenario: Multiplicação de dois números negativos
        Given que iniciei a calculadora
        When multiplico -5 por -3
        Then o resultado deve ser 15

    Scenario: Multiplicação por Zero
        Given que iniciei a calculadora
        When multiplico 99 por 0
        Then o resultado deve ser 0

    Scenario: Multiplicação por um (Elemento Neutro)
        Given que iniciei a calculadora
        When multiplico 25 por 1
        Then o resultado deve ser 25

    Scenario: Multiplicação de números decimais
        Given que iniciei a calculadora
        When multiplico 2.5 por 4.0
        Then o resultado deve ser 10.0

    # === DIVISÃO (Division) =======================================
    
    Scenario: Divisão simples de inteiros
        Given que iniciei a calculadora
        When divido 10 por 2
        Then o resultado deve ser 5.0

    Scenario: Divisão com resultado decimal
        Given que iniciei a calculadora
        When divido 7 por 2
        Then o resultado deve ser 3.5

    Scenario: Divisão com resultado de dízima (tolerância de float)
        Given que iniciei a calculadora
        When divido 10 por 3
        Then o resultado deve ser 3.3333333333333335
        
    Scenario: Divisão de negativo por positivo
        Given que iniciei a calculadora
        When divido -10 por 5
        Then o resultado deve ser -2.0

    Scenario: Divisão de negativo por negativo
        Given que iniciei a calculadora
        When divido -10 por -5
        Then o resultado deve ser 2.0

    Scenario: Divisão por um (Elemento Neutro)
        Given que iniciei a calculadora
        When divido 50 por 1
        Then o resultado deve ser 50.0
        
    Scenario: Divisão de Zero por um número
        Given que iniciei a calculadora
        When divido 0 por 5
        Then o resultado deve ser 0.0

    # === CASOS DE ERRO ============================================

    Scenario: Tentar dividir por zero (inteiro)
        Given que iniciei a calculadora
        When tento dividir 5 por 0
        Then um erro de "Divisão por zero não é permitida" deve ocorrer

    Scenario: Tentar dividir por zero (decimal)
        Given que iniciei a calculadora
        When tento dividir 5.5 por 0.0
        Then um erro de "Divisão por zero não é permitida" deve ocorrer