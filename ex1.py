#Peça para o usuário digitar um ano e retorne se ele é um Ano Bissexto.

Num1 = int(input('Escolha um ano: '))
if Num1 % 4 == 0 and Num1 % 100 != 0 or Num1 % 400 == 0:
   print(f'O ano {Num1} é bissexto.')
else: 
   print(f'O ano {Num1} não é bissexto.')


