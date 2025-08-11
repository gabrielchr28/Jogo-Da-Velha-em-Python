from os import system
from funcoes import *


tabuleiro = [["0", "1", "2"], ["3", "4", "5"], ["6", "7", "8"]]
jogador = 'X'

for jogada in range(0, 9):

    
    system('cls')
    mostrar_tabuleiro(tabuleiro)

    while True:
        #VERIFICAR ERROS
        opc = input(f"Escolha uma opção jogador {jogador}: ")
        invalida = False

        if opc.isnumeric():
            
            encontrou = False
            for v in tabuleiro:
                try:
                    v.index(opc)
                    encontrou = True
                    break
                except ValueError:
                    continue
            if not encontrou:
                print("\033[0;31mINVÁLIDA! Tente novamente.\033[m")
                invalida = True

            if invalida:
                continue

            if 0 <= int(opc) <= 8:
                break
            else:
                print("\033[0;31mINVÁLIDA! Tente novamente.\033[m")

        elif invalida:
            continue

        else:
            print("\033[0;31mINVÁLIDA! Tente novamente.\033[m")

    for v, num in enumerate(tabuleiro):
        try:
            a = num.index(opc)
            tabuleiro[v][a] = jogador
        except ValueError:
            continue
    
    if checar_vitoria(tabuleiro):
        print(f"\033[;7mO Jogador {jogador} ganhou!\033[m")
        break

    if jogada == 8 and not checar_vitoria(tabuleiro):
        print("\033[;7mO jogo deu velha!\033[m")

    if jogador == 'X':
        jogador = 'O'
    else:
        jogador = 'X'
mostrar_tabuleiro(tabuleiro)
input("\nPressione Enter para sair...")
        