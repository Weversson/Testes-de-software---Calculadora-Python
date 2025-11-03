# Calculadora BDD (Desenvolvimento Orientado ao Comportamento)

## Visão Geral
Este projeto consiste no desenvolvimento de uma **calculadora básica**, cujo principal diferencial é a **garantia de estabilidade e precisão** de suas operações através da aplicação da metodologia **BDD (Behavior-Driven Development)**, utilizando a ferramenta **Behave**.



## Foco e Metodologia
O objetivo central foi **desacoplar a lógica de negócio da interface de usuário**, promovendo uma arquitetura modular e testável.  
O desenvolvimento foi estruturado em **duas frentes principais**:

### 1. Motor de Cálculo (Lógica)
- Implementado em **Python**.
- Cobre as **quatro operações fundamentais**: adição, subtração, multiplicação e divisão.
- Cada função foi **exaustivamente testada** com **mais de 25 cenários BDD**, cobrindo:
  - Operações com **zero**.
  - **Números negativos**.
  - **Decimais**.
  - **Tratamento de exceção** para **divisão por zero**.

Esses testes garantem que o comportamento de cada operação siga fielmente as regras definidas nas especificações comportamentais.

### 2. Interface Gráfica (GUI)
- Desenvolvida com **Tkinter**.
- Interface com **layout limpo, moderno e funcional**.
- Foco em **usabilidade** e **alinhamento visual** dos botões.
- Comunicação direta com o motor de cálculo para evitar duplicação de lógica.

## Confiabilidade e Segurança
A **GUI foi projetada com um parser personalizado**, eliminando o uso de funções inseguras como `eval()`.

Em vez disso, as expressões inseridas pelo usuário são **interpretadas e enviadas diretamente aos métodos testados** do motor de cálculo.  
Isso garante que toda a execução siga os comportamentos **validados pelo BDD**, resultando em:

- **Precisão confiável** nas operações.
- **Coerência entre interface e lógica interna**.
- **Resiliência a erros de entrada e falhas de cálculo**.

## Resultado Final
O produto final é uma **aplicação robusta e segura**, onde a funcionalidade percebida pelo usuário reflete fielmente a lógica de negócio testada e validada sob os princípios do **Desenvolvimento Orientado ao Comportamento (BDD)**.

---
