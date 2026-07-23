from math import sqrt
c_o = float(input('qual é o comprimento so cateteo oposto: '))
c_a = float(input("qual é o comprimento do cateto adiajente: "))
hi = (c_o ** 2) + (c_a **2)
print('o seu valor é de {:.2f}'.format(sqrt(hi)))