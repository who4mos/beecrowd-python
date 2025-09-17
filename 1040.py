# pega as 4 notas e transforma todas em float
n1, n2, n3, n4 = map(float, input().split())

# calcula e aproxima a media
avg = ((n1*2) + (n2*3) + (n3*4) + (n4*1)) / 10
avg = round(avg, 1)

print(f"Media: {avg}")

if avg >= 7.0:
    print("Aluno aprovado.")
elif avg < 5.0:
    print("Aluno reprovado.")
else:
    # caso do exame
    print("Aluno em exame.")
    exam = float(input())
    print(f"Nota do exame: {exam}")
    new_avg = round((avg + exam) / 2, 1)
    if new_avg >= 5.0:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")
    print(f"Media final: {new_avg}") # printa independete da aprovacao
