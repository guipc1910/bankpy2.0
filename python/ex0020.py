from random import shuffle
n1 = str(input('qual é o primeiro aluno '))
n2 = str(input('qual é o segundo aluno '))
n3 = str(input('qual é o terceiro aluno '))
n4 = str(input('qual é o quarto aluno '))
lista = [n1, n2, n3, n4]
shuffle(lista)
print('a ordem é do trabalho é')
print(lista)