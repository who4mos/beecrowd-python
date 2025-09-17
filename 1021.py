value = float(input())          # le valor
value = round(value, 2)         # 2 casas decimais

n100 = int(value // 100) # calcula quantas notas de 100 podem ser dadas
value = round(value % 100, 2)   # atualiza o valor para o restante
n50 = int(value // 50)   # calcula quantas notas de 50 podem ser dadas
value = round(value % 50, 2)    # atualiza o valor para o restante
n20 = int(value // 20)   # calcula quantas notas de 20 podem ser dadas
value = round(value % 20, 2)    # atualiza o valor para o restante
n10 = int(value // 10)   # calcula quantas notas de 10 podem ser dadas
value = round(value % 10, 2)    # atualiza o valor para o restante
n5 = int(value // 5)     # calcula quantas notas de 5 podem ser dadas
value = round(value % 5, 2)     # atualiza o valor para o restante
n2 = int(value // 2)     # calcula quantas notas de 2 podem ser dadas
value = round(value % 2, 2)     # atualiza o valor para o restante

# multiplica o valor restante por 100 para lidar com centavos
value = round(value, 2) * 100

c100 = int(value // 100) # calcula quantas moedas de 1 podem ser dadas
value = round(value % 100, 2)   # atualiza o valor para o restante
c50 = int(value // 50) # calcula quantas moedas de 0.50 podem ser dadas
value = round(value % 50, 2)    # atualiza o valor para o restante
c25 = int(value // 25) # calcula quantas moedas de 0.25 podem ser dadas
value = round(value % 25, 2)    # atualiza o valor para o restante
c10 = int(value // 10) # calcula quantas moedas de 0.10 podem ser dadas
value = round(value % 10, 2)    # atualiza o valor para o restante
c5 = int(value // 5) # calcula quantas moedas de 0.05 podem ser dadas
value = round(value % 5, 2)     # atualiza o valor para o restante
c1 = int(value) # calcula quantas moedas de 0.01 podem ser dadas (resto)

# printa quantidade de notas
print("NOTAS:")
print(f"{n100} nota(s) de R$ 100.00")
print(f"{n50} nota(s) de R$ 50.00")
print(f"{n20} nota(s) de R$ 20.00")
print(f"{n10} nota(s) de R$ 10.00")
print(f"{n5} nota(s) de R$ 5.00")
print(f"{n2} nota(s) de R$ 2.00")

# printa quantidade de moedas
print("MOEDAS:")
print(f"{c100} moeda(s) de R$ 1.00")
print(f"{c50} moeda(s) de R$ 0.50")
print(f"{c25} moeda(s) de R$ 0.25")
print(f"{c10} moeda(s) de R$ 0.10")
print(f"{c5} moeda(s) de R$ 0.05")
print(f"{c1} moeda(s) de R$ 0.01")
