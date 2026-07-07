Sete Vidas I

Você foi contratado para ajudar no desenvolvimento de um jogo chamado Sete Vidas. Esse jogo acompanha um gato que está tentando encontrar o caminho de casa. Na sua jornada esse gato pode encontrar várias armadilhas mortais. Felizmente, como é o caso para todos os gatos, esse gato também tem sete vidas.

Seu primeiro trabalho no jogo é implementar a lógica que atualiza a quantidade de vidas do gato e verifica se ele morre definitivamente ou consegue chegar em casa. Uma outra equipe já gerou um conjunto de movimentos para simular a jornada do gato, e sua tarefa é processar esses movimentos e determinar o resultado final.

O mapa do jogo é representado por uma matriz de caracteres, onde cada célula pode conter um dos seguintes caracteres:

'.': representa um caminho seguro, onde o gato pode andar sem perder vidas.
'X': representa uma armadilha mortal, onde o gato perde uma vida.
'#': representa um obstáculo intransponível, onde o gato não pode passar.
'C': representa a casa do gato, onde ele pode chegar para vencer o jogo.
'G': representa a posição inicial do gato.
Como entrada, seu programa receberá um número inteiro N, representando o número de linhas da matriz, seguido por N linhas contendo os caracteres que formam o mapa do jogo (todas com o mesmo número de colunas). Em seguida você deverá ler um número inteiro M, representando o número de movimentos que o gato fará, seguido por M linhas contendo os movimentos do gato. Os movimentos podem ser 'N' (para cima), 'S' (para baixo), 'O' (para esquerda) e 'L' (para direita). Em cada movimento o gato anda uma célula na direção indicada, a menos que haja um obstáculo ('#') bloqueando o caminho ou o movimento leve o gato para fora dos limites do mapa, casos em que o gato permanece na mesma posição. Se o gato se mover para uma célula com uma armadilha ('X'), ele perde uma vida. Se o gato chegar em casa ('C'), ele vence o jogo. Se o gato perder todas as suas vidas, ele morre definitivamente. Qualquer movimento após o gato vencer ou morrer deve ser ignorado.

Na saída você deve imprimir a mensagem "Venceu!" se o gato chegar em casa, ou "Morreu!" se o gato perder todas as suas vidas. Se o gato não chegar em casa e ainda tiver vidas restantes após processar todos os movimentos, imprima "Ainda vivo!".

Exemplos de entradas e saídas esperadas pelo seu programa:

Teste 01

Entrada:
3
######
G....C
######
5
L
L
L
L
L

Saída:
Venceu!

Teste 03

Entrada:
4
#.X#.C.#
#..##..#
#.G.#.X#
#.X.#..#
32
S
S
S
S
N
N
N
N
S
S
S
S
N
N
N
N
S
S
S
S
N
N
N
N
S
S
S
S
N
N
N
N

Saída:
Morreu!

Teste 05

Entrada:
13
####
#XC#
#.X#
#X##
#X##
#X##
#X##
#X.#
##X#
##.#
##.#
#G.#
####
13
L
N
N
N
N
O
N
N
N
N
N
L
N

Saída:
Morreu!
