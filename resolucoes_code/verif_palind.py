# Vamos testar se uma palavra é um palíndromo?! 
palavra = input("Digite uma palavra: ").strip().lower()
if palavra == palavra[::-1]:
    resultado = f"A palavra '{palavra}' é um palíndromo."
else:
    resultado = f"A palavra '{palavra}' não é um palíndromo."

print(resultado)