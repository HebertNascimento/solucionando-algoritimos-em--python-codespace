# Vamos testar se uma palavra é um palíndromo?! Uma dica é: Utilize conceitos de manipulação de strings para inverter a palavra e comparar com a original.

# Solicita a palavra ao usuário
entrada = input("Digite uma palavra ou frase para testar: ")

# Tratamento do texto: remove espaços e padroniza para letras minúsculas
# Isso evita que "Radar" ou "Subi no onibus" deem falso negativo
texto_limpo = entrada.replace(" ", "").lower()

# Inverte a string usando fatiamento [:: -1]
texto_invertido = texto_limpo[::-1]

# Verifica se é um palíndromo
if texto_limpo == texto_invertido:
    print(f'\n"{entrada}" é um palíndromo! 🎉')
else:
    print(f'\n"{entrada}" NÃO é um palíndromo. ❌')
    print(f'O inverso de "{texto_limpo}" é "{texto_invertido}".')