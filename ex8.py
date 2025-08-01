#Verificação de Dígitos Pares: Escreva um programa que leia um número inteiro positivo do usuário e verifique se ele possui pelo menos um dígito par.

num1 = input('Digite um numero inteiro positivo: ')

NumeroPar = False

for digito in num1:
    if int(digito) % 2 == 0:
        print(f'O numero {digito} é um par.')
    else:
        print(f'O numero {digito} não é par.')

