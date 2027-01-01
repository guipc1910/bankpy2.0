import sqlite3

conn = sqlite3.connect('agenda_de_tarefas.db')

cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS agenda_de_tarefas(id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
senha TEXT NOT NULL,
tarefa TEXT NOT NULL)''')

def cadastro():
    nome = input('qual é o seu nome de usuario? ')
    senha = input('qual é a senha do usuario? ')

    cursor.execute('''INSERT INTO agenda_de_tarefas(nome, senha) VALUES (?, ?)''', (nome, senha))
    conn.commit()
    return nome, senha

nome, senha = cadastro()

def cadastrar_tarefa():
    tarefa = input('qual é a tarefa? ')
    cursor.execute('''INSERT INTO agenda_de_tarefas(tarefa) VALUES (?)''', (tarefa))
    conn.commit()

def ver_todas_as_tafefas():
    cursor.execute('''SELECT * FROM agenda_de_tarefas''')
    tarefas = cursor.fetchall()
    for tarefa in tarefas:
        print('ID: ', tarefa[0])
        print('NOME: ', tarefa[1])
        print('SENHA: ', tarefa[2])
        print('TAREFA: ', tarefa[3])
def excluir_tarefa():
    ver_todas_as_tafefas
    tarefa_excluida = input('qual é a tarefa que vc quer excluir? ')
    cursor.execute('''DELETE FROM agenda_de_tarefas WHERE tarefa_excluida = ?'''(tarefa_excluida))
def menu():
    opção = 0
    while opção != 4:
        print('''[ 1 ] cadastrar tarefa
    [ 2 ] ver todas as tarefas
    [ 3 ] excluir tarefas
    [ 4 ] sair''')

        opção = int(input('qual é a sua opção'))

        if opção == 1:
            cadastrar_tarefa()
        elif opção == 2:
            ver_todas_as_tafefas()
        elif opção == 3:
            pass
        elif opção == 4:
            print('saindo do programa...')
            break
menu()
conn.close