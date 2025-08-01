#Sequência de Potências: Escreva um programa que leia um número inteiro positivo N do usuário e imprima a sequência de potências de 2, de 2⁰ até 2ᴺ.

i = 0
numero = int(input('Digite um numero inteiro: '))
while i <= numero:
    potencia = 2 ** i
    print(f'2 ^ {i} = {potencia}')
    i = i + 1

