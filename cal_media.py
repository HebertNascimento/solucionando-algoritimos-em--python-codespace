# Agora vamos calcular a média de três notas fornecidas na entrada do usuário. Uma dica é: Utilize operadores aritméticos para realizar o cálculo da média.

try:
    # Solicitando as três notas (usando float para permitir notas quebradas, ex: 7.5)
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    # Calculando a média com a precedência correta dos operadores
    media = (nota1 + nota2 + nota3) / 3

    # Exibindo o resultado formatado com duas casas decimais
    print(f"\nA média final do aluno é: {media:.2f}")

except ValueError:
    print("Erro: Por favor, insira apenas números válidos para as notas.")