from behave import given, when, then
from src.calculadora import calculadora
from behave.runner import Context 
import sys 

@given('que iniciei a calculadora')
def step_iniciei_calculadora (context):
    context.calc = calculadora()
    context.excecao = None 

@when('somo {a:g} e {b:g}') # AGORA COM :g PARA ACEITAR INT/FLOAT
def step_somar (context, a, b):
    # a e b já virão como int ou float graças ao ':g'
    context.resultado = context.calc.somar(a, b)

@when('subtraio {a:g} por {b:g}') # AGORA COM :g PARA ACEITAR INT/FLOAT
def step_subtrair (context, a, b):
    context.resultado = context.calc.subtrair(a, b)

@when('multiplico {a:g} por {b:g}') # AGORA COM :g PARA ACEITAR INT/FLOAT
def step_multiplicar (context, a, b):
    context.resultado = context.calc.multiplicar(a, b)

@when('divido {a:g} por {b:g}') # AGORA COM :g PARA ACEITAR INT/FLOAT
def step_dividir (context, a, b):
    # Garante que a e b sejam float para a operação de divisão para evitar problemas com 10/3
    context.resultado = context.calc.dividir(float(a), float(b)) 

# Novo step para divisão por zero (captura a exceção)
@when('tento dividir {a:g} por {b:g}')
def step_tentar_dividir_por_zero (context, a, b):
    try:
        # Garante que a e b sejam float para tratar 0.0, -0, etc.
        context.calc.dividir(float(a), float(b))
    except ValueError as e:
        context.excecao = str(e)
    except Exception as e:
        context.excecao = f"Exceção inesperada: {str(e)}"

# Step existente para verificar resultados inteiros ou decimais
@then('o resultado deve ser {resultado_esperado:g}') 
def step_verificar_resultado (context, resultado_esperado):
    
    # Se o resultado da calculadora for float, faz a comparação de ponto flutuante (com tolerância)
    if isinstance(context.resultado, float):
        resultado_esperado_float = float(resultado_esperado)
        # Usa tolerância de 1e-6 para comparação de floats
        assert abs(context.resultado - resultado_esperado_float) < 1e-6, \
            f"Esperado {resultado_esperado_float}, mas obtido {context.resultado} (Diferença > 1e-6)"
    else:
        # Para int, usa comparação exata
        resultado_esperado_int = int(resultado_esperado)
        assert context.resultado == resultado_esperado_int, \
            f"Esperado {resultado_esperado_int}, mas obtido {context.resultado}"

# Novo step para verificar a exceção
@then('um erro de "{mensagem_erro}" deve ocorrer')
def step_verificar_erro (context, mensagem_erro):
    assert context.excecao is not None, "Nenhuma exceção ocorreu"
    assert context.excecao == mensagem_erro, \
        f"Esperado erro '{mensagem_erro}', mas obtido '{context.excecao}'"