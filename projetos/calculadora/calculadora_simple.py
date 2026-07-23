import math
opcção = 0
print('-'*(30))
print('CALCULADORA'.center(30))
print('-'*(30))
while opcção != 11:
    print('''      [ 1 ] soma
      [ 2 ] subtração
      [ 3 ] multiplcar
      [ 4 ] dividir
      [ 5 ] raiz quadrado
      [ 6 ] potencia
      [ 7 ] porcentagem
      [ 8 ] raiz cubica
      [ 9 ] trigonometria
      [ 10 ] logritmo
      [ 11 ] sair''')
    opcção = int(input('qual é a opção '))
    if opcção == 1:
        n1 = float(input('qual é o numero da soma: '))
        n2 = float(input('qual é o outro numero: '))
        r = n1 + n2
        print('o resultado é {}'.format(r))
    elif opcção == 2:
        n3 = float(input('qual é o numero da subtração: '))
        n4 = float(input(' qual vai ser o outro numero: '))
        r = n3 - n4
        print('a subtracão é {}'.format(r))
    elif opcção == 3:
        n5 = float(input('qual vai ser o numero da multiplicação: '))
        n6 = float(input('qual é o outro numero: '))
        r = n5 * n6
        print('essa é a multiplicação {}'.format(r))
    elif opcção == 4:
        n7 = float(input('qual vai ser o numero da divisão: '))
        n8 = float(input(' qual vai ser o outo numero'))
        r = n7 / n8
        print('essa é a divisão {}'.format(r))
    elif opcção == 5:
        n9 = float(input('qual numero você quer coloca na raiz: '))
        r = math.sqrt(n9)
        print('a raiz de {} é {}'.format(n9, r))
    elif opcção == 6:
        n10 = float(input('qual é valor da base: '))
        n11 = float(input('qual é o valor do expoende: '))
        r = n10 ** n11
        print('a resoltado é {}'.format(r))
    elif opcção == 7:
        por = int(input('qual vai ser a porcentagem? '))
        por2 = int(input('qual é o numero: '))
        r = por2 * (por / 100)
        print('o resultado é {}'.format(r))
    elif opcção == 8:
        n12 = float(input('qual numero na raiz cubica'))
        r = math.pow(n12, 1/3)
        print('a raiz cubica de {} é a {}'.format(n12, r))
    elif opcção == 9:
        n13 = float(input('qual é o valor do ângulo em grau: '))
        r = math.radians(n13)
        s = math.sin(r)
        c = math.cos(r)
        t = math.tan(r)
        print('''               o seno é {:.2f}
              o cosseno é {:.2f}
              e a tangente é {:.2f}'''.format(s, c, t))
    elif opcção == 10:
        n14 = float(input('digita um numero (não pode ser 0 e tem que ser diferente de 1 e não pode ser negativo) '))
        n15 = float(input(' me dá o valor da base'))
        lo = math.log(n14, n15)
        print('o resultado é {:.2f}'.format(lo))
    else:
        print('saindo da calculadora')