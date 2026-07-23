import math
n1  = float(input('digite o ângulo '))
r = math.radians(n1)
s = math.sin(r)
c = math.cos(r)
t = math.tan(r)
print('''       o seno é {:.2f}
      o cosseno é {:.2f}
      e a tangente é {:.2f}'''.format(s, c, t))

