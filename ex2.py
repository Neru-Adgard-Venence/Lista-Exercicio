#Faça uma calculadora de IMC (Índice de Massa Corporal). A partir dos dados do usuário, retorne para ele o IMC e em qual faixa ele está.

altura = float(input('Digite sua altura: '))
peso = float(input('Digite seu peso: '))
imc = peso / (altura * altura)
if (imc <= 18.5):
    print(f'{imc} Abaixo do peso.')
elif (imc > 18.5 and imc <= 24.9):
    print(f'{imc} Peso normal')
elif (imc > 24.9 and imc <= 29.9):
    print(f'{imc} Sobrepeso')
elif (imc > 29.9 and imc <= 34.9):
    print(f'{imc} Obesidade.')
elif (imc > 34.9):
    print(f'{imc} Obesidade Mórbida')
else:
    print(f'{imc} Obesidade Mórbida +')