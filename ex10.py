#Verificação de Hora Válida. Peça que o usuário digite a hora, os minutos e os segundos. Verifique se todos os números estão nos intervalos corretos (exemplo: a hora deve ser maior ou igual a zero e menor que 24). Exiba se a hora é válida ou inválida.

horas = int(input('Digite horas validas: '))
minutos = int(input('Digite os minutos validos: '))
segundos = int(input('Digite os segundos válidos: '))

if 0 < horas <= 24 and 0 < minutos <= 60 and 0 < segundos <= 60:
    print(f'O horarion {horas}:{minutos}:{segundos} é válido.')
else:
    print(f'O horário {horas}:{minutos}:{segundos} não é valido!')