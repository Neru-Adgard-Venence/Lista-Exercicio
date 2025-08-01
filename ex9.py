# Determinar Maior e Menor Idade entre Três Pessoas. Peça a idade de 3 pessoas e encontre a maior idade e a menor. Exiba essas informações.

Person1 = int(input('Digite a idade de uma pessoa: '))
Person2 = int(input('Digite a idade de outra pessoa: '))
Person3 = int(input('Digite a idade de uma ultima pessoa: '))
Persons = [Person1, Person2, Person3]
for Person in Persons:
    if int(Person) >= 18:
        print(f'{Person} é maior de idade.')
    else:
        print(f'{Person} é menor de idade.')
    