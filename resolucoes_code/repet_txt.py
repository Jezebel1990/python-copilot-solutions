# Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremo que retornar a string repetida  o número de vezes informado. 

texto = input("Digite uma string: ")
numero = int(input("Digite um número inteiro: "))
resultado = (texto + " ") * numero
print("Resultado da repetição da string:", resultado)
