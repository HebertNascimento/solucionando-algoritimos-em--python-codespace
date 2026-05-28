# Vamos solicitar como entrada dois números e depois vamos realizar uma operação simples entre eles

# Solicitando os números de entrada
# Usamos float() em vez de int() para que o programa aceite números com vírgula (ex: 5.5)
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Solicitando a operação desejada
print("\nEscolha a operação:")
print("+ : Soma")
print("- : Subtração")
print("* : Multiplicação")
print("/ : Divisão")
operacao = input("Digite o símbolo da operação: ")

# Realizando a operação com base na escolha
if operacao == "+":
    resultado = num1 + num2
elif operacao == "-":
    # O abs() garante que o resultado seja sempre positivo/absoluto
    resultado = abs(num1 - num2)
elif operacao == "*":
    resultado = num1 * num2
elif operacao == "/":
    # Uma boa prática de programação: evitar a divisão por zero!
    if num2 != 0:
        resultado = num1 / num2
    else:
        resultado = "Erro: Divisão por zero não é permitida!"
else:
    resultado = "Operação inválida!"

# Exibindo o resultado
print(f"\nResultado: {resultado}")