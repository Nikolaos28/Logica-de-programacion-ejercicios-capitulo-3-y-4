
suma_pares = 0
suma_impares = 0
for i in range(10):
    n = int(input())
    if n%2==0:
        suma_pares += n
    else:
        suma_impares += n
print(suma_pares,suma_impares)
