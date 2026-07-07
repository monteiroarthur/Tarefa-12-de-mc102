###################################################
# MC102 - Algoritmos e Programação de Computadores
# Laboratório 12 - Sete Vidas I
# Nome: Arthur Miguel Monteiro
# RA: 285519
###################################################

dic_locais = {}
matriz = []
coord_gato = []
matriz_aux = []
flag_vic = False
vida_gato = 7

def printa_matriz(matriz):
    for k in range(len(matriz)):
        aux = "".join(matriz[k])
        print(aux)

#=====================mapa=========================
qt_linhas = input() #quantidade de linhas da matriz
for i in range(int(qt_linhas)):
    lista_linha = list(input())
    matriz.append(lista_linha)

    if "G" in lista_linha: #pega coordenada do gato
        coord_gato = [i, lista_linha.index("G")]
        dic_aux = {"gato_ini": coord_gato}
        dic_locais.update(dic_aux)

    if "C" in lista_linha: #pega coordenada da casa
        coord_casa = [i, lista_linha.index("C")]
        dic_aux = {"casa": coord_casa}
        dic_locais.update(dic_aux)

#printa_matriz(matriz)
#print(dic_locais)
#=====================mapa=========================

#==============inicializa_gato=====================
gato_y, gato_x = coord_gato
#==============inicializa_gato=====================

#==================movimentos======================
qt_cmd = input()
for k in range(int(qt_cmd)):
    cmd = input()
    if cmd == "N":
        gato_y -= 1
        
        if gato_y < 0:
          gato_y += 1
        
        if matriz[gato_y][gato_x] == "#":
           gato_y += 1

    if cmd == "S":
        gato_y += 1
        
        if gato_y >= len(matriz):
          gato_y -= 1

        if matriz[gato_y][gato_x] == "#":
           gato_y -= 1

    if cmd == "L":
        gato_x += 1
        
        if gato_x >= len(lista_linha):
          gato_x -= 1

        if matriz[gato_y][gato_x] == "#":
           gato_x -= 1

    if cmd == "O":
        gato_x -= 1
        
        if gato_x < 0:
          gato_x += 1

        if matriz[gato_y][gato_x] == "#":
           gato_x += 1

    if gato_y == coord_casa[0] and gato_x == coord_casa[1]:
      flag_vic = True
      break
    
    if matriz[gato_y][gato_x] == "X":
      vida_gato -= 1
#==================movimentos======================

# Impressão da saída
if flag_vic and vida_gato > 0:
  print("Venceu!")

if vida_gato <= 0:
  print("Morreu!")

if not flag_vic and vida_gato > 0:
  print("Ainda vivo!")