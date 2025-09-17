a, b, c = map(float, input().split())

# ordena os 3 lados
if a < b:
    a, b = b, a
if a < c:
    a, c = c, a
if b < c:
    b, c = c, b

# forma ou nao (e qual tipo)
if a >= b + c:
    print("NAO FORMA TRIANGULO")
elif (a*a) == (b*b) + (c*c):
    print("TRIANGULO RETANGULO")
elif (a*a) > (b*b) + (c*c):
    print("TRIANGULO OBTUSANGULO")
elif (a*a) < (b*b) + (c*c):
    print("TRIANGULO ACUTANGULO")    

# equilatero/isosceles    
if a == b and b == c:
    print("TRIANGULO EQUILATERO")
elif (a == b and a != c) or (a == c and a != b) or (b == c and b != a):
    print("TRIANGULO ISOSCELES")
