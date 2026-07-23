produto = float(input('qual é o preço do produto? '))
porcentagem = produto * 5 / 100
valor_final = produto - porcentagem
print('seu produto teve um desconto de 5% o preço normal dele é de {} e agr esta de {}!'.format(produto, valor_final))