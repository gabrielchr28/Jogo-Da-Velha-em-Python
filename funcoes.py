def mostrar_tabuleiro(tab):
    for valor in tab:
        for v in range(0, 3):
            if valor[v] in 'X':
                if v == 2:
                    print(f"\033[0;32m{valor[v]}\033[m")
                else:
                    print(f"\033[0;32m{valor[v]}\033[m", end=' | ')
            elif valor[v] in 'O':
                if v == 2:
                    print(f"\033[0;34m{valor[v]}\033[m")
                else:
                    print(f"\033[0;34m{valor[v]}\033[m", end=' | ')
            else:
                if v == 2:
                    print(f"\033[0;33m{valor[v]}\033[m")
                else:
                    print(f"\033[0;33m{valor[v]}\033[m", end=' | ')

def checar_vitoria(tab):
    #checar as linhas
    for v in tab:
        if v[0] == v[1] == v[2]:
            return True
        
    #checar as colunas
    if tab[0][0] == tab[1][0] == tab[2][0] or tab[0][1] == tab[1][1] == tab[2][1] or tab[0][2] == tab[1][2] == tab[2][2]:
        return True

    #checar as diagonais
    if tab[0][0] == tab[1][1] == tab[2][2] or tab[0][2] == tab[1][1] == tab[2][0]:
        return True

    return False


