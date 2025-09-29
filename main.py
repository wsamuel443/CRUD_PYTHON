import sqlite3
import sys
from lib2to3.fixes.fix_input import context
from sys import intern

import banco as inventario

def mostrar_menu():
    print("---***Inventário***---")
    print("1 - Inserir Item")
    print("2 - Listar Item")
    print("3 - Atualizar Item")
    print("4 - Excluir Item")
    print("0 - Sair")

#INSERINDO DADOS
def insert():
    nome = input("Digite o nome do item: ").strip()
    tipo = input("Digite o tipo do item: ").strip()
    try:
        valor = float(input("Digite o valor do item: "))
    except ValueError:
        print("Valor inválido. Use um valor float: ")

    inventario.inserir_item(nome, tipo, valor)

def main():
    inventario.iniciar_banco()
    while(True):
        opcao = input("Digite a opção: ")
        match opcao:
            case "1":
                print("Inserir dado") #PlaceHolder
                insert()
            case "2":
                print("Listar dados") #PlaceHolder
            case "3":
                print("Atualizar dados") #PlaceHolder
            case "4":
                print("Excluir dados") #PlaceHolder
            case "0":
                sys.exit(0)
mostrar_menu()
main()

'''
inventario.iniciar_banco()

inventario.inserir_item("Espada Vorpal", "Arma", 1000)
inventario.inserir_item("Escudo de madeira", "Escudo", 5)
inventario.inserir_item("Poção de Cura menor", "Poção", 20.5)
inventario.listar_itens()

inventario.atualizar_item(1, "Espada Vorpal", "Arma", 1500)
inventario.atualizar_item(2, "Escudo de Madeira", "Proteção", 8)


inventario.listar_itens()
inventario.excluir_item(2)
inventario.listar_itens()
'''
