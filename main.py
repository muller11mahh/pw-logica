num1 = float(input("Digíte um número: "))
num2 = float(input("Digíte outro número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

print(f"\nSoma: {soma}")
print(f"\nSubtração: {subtracao}")
print(f"\nMultiplicação: {multiplicacao}")

if num2 != 0:
    divisao = num1 / num2
    print(f"Divisão: {divisao}")
else:
    print("Divisao: Não é possivel dividir por zero.")