#Contagem de Números Positivos: Escreva um programa que leia uma sequência de números inteiros do usuário, terminando a entrada com o número 0, e conte quantos números positivos foram inseridos

contador = 0
while contador >= 0:
    numero = int(input('Digite um  numero: '))
    if numero == 0:
        print(f'numeros positivos = {contador}')
        break
    elif numero > 0:
        print('Numero positivo.')
        contador = contador + 1
    else:
        print('Numero negativo.')