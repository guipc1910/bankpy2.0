dias = int(input('quantos dias o carro foi alugado? '))
km = float(input('quantos km o carro percorreu? '))
total = (dias * 60) + (km * 0.15)
print('o seu preço que precisa ser pago é de {}'.format(total))