Projeto: Calculadora BDD (Desenvolvimento Orientado ao Comportamento)

Este projeto consiste no desenvolvimento de uma calculadora básica, cujo principal diferencial é a garantia de estabilidade e precisão de suas operações através da aplicação da metodologia BDD (Behavior-Driven Development), utilizando a ferramenta Behave.

Foco e Metodologia

O objetivo central foi desacoplar a lógica de negócio (as operações matemáticas) da interface de usuário. Para isso, estruturamos o desenvolvimento em duas frentes principais:

Motor de Cálculo (Lógica): Implementado em Python, o motor cobre as quatro operações fundamentais. Crucialmente, cada uma dessas funções foi exaustivamente testada. Criamos mais de 25 cenários BDD para verificar o comportamento esperado, incluindo casos de borda (operações com zero, números negativos, decimais, e o tratamento de exceção para divisão por zero).

Interface Gráfica (GUI): Construída com a biblioteca Tkinter, a interface oferece um layout limpo, moderno e funcional. O design foi aprimorado para garantir uma boa experiência de uso e alinhamento visual dos botões.

Confiabilidade e Segurança

Para assegurar que o produto final entregasse a precisão verificada nos testes BDD, a GUI foi projetada com um parser personalizado. Em vez de depender de funções inseguras para calcular a expressão (como eval()), a interface agora chama diretamente os métodos já testados do nosso motor de cálculo.

O resultado é uma aplicação robusta e confiável, onde a funcionalidade visível ao usuário está diretamente ligada à lógica de negócio que foi rigorosamente validada sob as regras do BDD.
