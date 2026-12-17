# Vamos solicitar como entrada dois números e depois vamos realizar uma operação simples entre eles.

num1 = int(input("Digite um número: "))
num2 = int(input("Digite o segundo número: "))

x = input("Digite qual operação irá realizar (+, -, /, *): ")

if x == '+':
    print(num1 + num2)
elif x == '-':
    print(num1-num2)
elif x == '/':
    print(num1/num2)
else:
    print(num1*num2)