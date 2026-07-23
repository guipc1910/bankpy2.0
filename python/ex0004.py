coisa = input('digita alguma coisa ')
print(type(coisa)) #classe
print('só tem letras?', coisa.isalpha()) #so tem letras?
print('tem letras e numeros?', coisa.isalnum()) #tem letras e numeros?
print(coisa.isdecimal()) #so tem numeros?
print('tem letras?', coisa.isupper()) #so tem letras maiusculas?
print('tem letras minusculas?', coisa.islower()) #so tem letras minusculas?
print('tem espaco?', coisa.isspace()) #so tem espaco?
