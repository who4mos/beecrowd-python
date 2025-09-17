# 0 -> 3
# 1 -> 3 + 1/6
# 2 -> 3 + 1/(1/6 + 6)

n = int(input())

sqrt = 0.0
for i in range(n):
    sqrt += 6
    sqrt = 1/sqrt

sqrt += 3

print(f"{sqrt:.10f}")
