p, j1, j2, r, a = map(int, input().split())
 
if r == 1 and a == 1:
    # j1 roubou e j2 acusou
    print("Jogador 2 ganha!")
elif r == 1 and a == 0:
    # j1 roubou e j2 nao acusou
    print("Jogador 1 ganha!")
elif r == 0 and a == 1:
    # j1 nao roubou e j2 acusou
    print("Jogador 1 ganha!")
else:
    # j1 nao roubou e j2 nao acusou (jogo normal)
    game_sum = j1 + j2
    if p == 1:
        # jogador 1 escolheu par
        if game_sum % 2 == 0:
            print("Jogador 1 ganha!")
        else:
            print("Jogador 2 ganha!")
    else:
        # jogador 1 escolheu impar
        if game_sum % 2 == 0:
            print("Jogador 2 ganha!")
        else:
            print("Jogador 1 ganha!")
