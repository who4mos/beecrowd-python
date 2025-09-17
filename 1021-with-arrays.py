value = float(input())          # le valor
value = round(value, 2)         # 2 casas decimais


notes = [100, 50, 20, 10, 5, 2] # cria vetor com as notas disponiveis
num_notes = []          # cria vetor para guardar quantidade das notas

coins = [1.00, .5, .25, .1, .05, .01] # cria vetor com as moedas disponiveis
num_coins = []         # cria vetor para guardar quantidade das moedas

# para cada valor de nota
for note in notes:
    num_notes.append(int(value / note)) # quantas notas cabem no valor
    value = round(value % note, 2)      # atualiza o valor

# para cada valor de moeda 
for coin in coins:
    num_coins.append(int(value / coin)) # quantas moedas cabem no valor
    value = round(value % coin, 2)      # atualiza o valor

# enumerate me da uma lista de tuplas com (indice, valor)
# e.g.: enumerate(['A', 'B', 'C']) -> [(0, 'A'), (1, 'B'), (2, 'C')]
# como o vetor de quantidade foi criado em cima dos valores, posso usar
# o indice de um para pegar informacao do outro
print("NOTAS:")
for i, qtd in enumerate(num_notes):
    print(f"{qtd} nota(s) de R$ {notes[i]:.2f}")

print("MOEDAS:")
for i, qtd in enumerate(num_coins):
    print(f"{qtd} moeda(s) de R$ {coins[i]:.2f}")
