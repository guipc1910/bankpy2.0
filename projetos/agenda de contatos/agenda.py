import sqlite3

conn = sqlite3.connect('agenda_de_contados.db')

cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS contatos(id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
telefone TEXT NOT NULL,
email TEXT NOT NULL)''')

def cadastro():
    nome = input('qual é seu nome do contato? ')
    telefone = input('qual é o telefone do contato? ')
    email = input('qual é o seu email? ')

    cursor.execute('''INSERT INTO contatos(nome, telefone, email) VALUES (?, ?, ?)''', (nome, telefone, email))
    conn.commit()
    return nome, telefone, email

nome, telefone, email = cadastro()

def ver_todos_os_contatos():
    cursor.execute('''SELECT * FROM contatos''')
    contatos = cursor.fetchall()
    for contato in contatos:
        print('ID: ', contato[0])
        print('NOME: ', contato[1])
        print('TELEFONE: ', contato[2])
        print('EMAil: ', contato[3])

def menu():
    op = 0
    while op != 4:
        print('''[ 1 ] salvar contato novo
[ 2 ] ver todos os contatos
[ 4 ] sair''')

        op = int(input('qual vai ser a sua opção? '))

        if op == 1:
            cadastro()
        elif op == 2:
            ver_todos_os_contatos()
        else:
            print('sair do programa')
menu()