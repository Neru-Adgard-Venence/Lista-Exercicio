#Verificação de Voto Obrigatório, Facultativo ou Não Eleitor. Faça um programa que peça a idade do eleitor e informe qual o tipo de voto conforme as regras vigentes.

eleitorIdade = int(input('Digite a sua idade: '))
if eleitorIdade > 18 and eleitorIdade <= 70:
    print('Voto obrigatório.')
elif eleitorIdade > 70:
    print('Voto facultativo.')
elif eleitorIdade >= 16 and eleitorIdade <= 18:
    print('Voto facultativo.')
else:
    print('Não eleitor.')
    