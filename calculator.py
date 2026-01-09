# Calculadora Simples em Python
# Realiza operações básicas: soma, subtração, multiplicação e divisão

def somar(a, b):
    """Retorna a soma de dois números"""
    return a + b

def subtrair(a, b):
    """Retorna a subtração de dois números"""
    return a - b

def multiplicar(a, b):
    """Retorna a multiplicação de dois números"""
    return a * b

def dividir(a, b):
    """Retorna a divisão de dois números, com verificação de divisão por zero"""
    if b == 0:
        return "Erro: Não é possível dividir por zero!"
    return a / b

if __name__ == "__main__":
    print("=== Calculadora Simples ===")
    print(f"5 + 3 = {somar(5, 3)}")
    print(f"10 - 4 = {subtrair(10, 4)}")
    print(f"7 * 6 = {multiplicar(7, 6)}")
    print(f"20 / 4 = {dividir(20, 4)}")
    print(f"10 / 0 = {dividir(10, 0)}")
