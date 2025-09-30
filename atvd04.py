# Atividade 4 – Operações Matemáticas

# Leia dois números e mostre:
# A soma
# A subtração
# A multiplicação
# A divisão


# Leitura dos dois números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Realização das operações
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

# Exibição dos resultados
print("\n" + "=" * 40)
print("RESULTADOS:")
print("=" * 40)
print(f"Primeiro número: {num1}")
print(f"Segundo número: {num2}")
print("-" * 40)
print(f"Soma: {num1} + {num2} = {soma}")
print(f"Subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} × {num2} = {multiplicacao}")
print(f"Divisão: {num1} ÷ {num2} = {divisao}")