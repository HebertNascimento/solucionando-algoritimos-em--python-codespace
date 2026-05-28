# Como entrada, receba um número inteiro e verifique se ele é par ou ímpar. Uma dica é: Utilize condicionais para realizar a verificação e, se possível, faça uso do Github Copilot(ou outra IA) para otimizar a estrutura do código.

# Solicita a entrada e converte para número inteiro
try:
    numero = int(input("Digite um número inteiro: "))

    # Otimização com Expressão Condicional (Operador Ternário)
    resultado = "Par" if numero % 2 == 0 else "Ímpar"

    print(f"O número {numero} é {resultado}.")

except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")