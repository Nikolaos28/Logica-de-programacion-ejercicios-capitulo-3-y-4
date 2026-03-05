suma = 0
with open("numeros.txt") as f:
    for linea in f:
        n=int(linea)
        if n>0:
            suma += n
print(suma)
