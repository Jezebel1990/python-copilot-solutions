#  Como entrada, receba um número inteiro e verifique se ele é par ou ímpar. 
num = int(input("Digite um número inteiro: "))
if num % 2 == 0:
    resultado = f"O número {num} é par."
else:
    resultado = f"O número {num} é ímpar."

print(resultado)
    