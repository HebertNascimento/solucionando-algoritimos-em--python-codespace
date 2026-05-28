# Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado.

texto = input("Digite a string que deseja repetir: ")
vezes = int(input("Digite o número de vezes que deseja repetir: "))

resultado = " ".join([texto] * vezes)

print(resultado)