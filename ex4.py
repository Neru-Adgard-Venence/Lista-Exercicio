#Soma de Quadrados: Escreva um programa que leia um número inteiro positivo N do usuário e calcule a soma dos quadrados dos números de 1 até N

numero = int(input('Digite um numero inteiro positivo: '))
contador = 0
for x in range(1,numero + 1):
    contador = contador + x * x
print(f'A soma dos quadrados de 1 há {numero} é igual a {contador}')

    
    
        
# quadrado
# for i=1 ; i<=numero ; i++
#     quadrado += i*i
#     print(quadrado)