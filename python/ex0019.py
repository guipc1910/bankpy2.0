import random
n1 = str(input('qual é o primeiro aluno '))
n2 = str(input('qual é o segundo aluno '))
n3 = str(input('qual é o terceiro aluno '))
n4 = str(input('qual é o quarto aluno '))
lista = [n1, n2, n3, n4]
escolha = random.choice(lista)
print('o aluno escolhido foi o {}'.format(escolha))
