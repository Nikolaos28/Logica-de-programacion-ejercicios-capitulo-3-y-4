alumnos = int(input())
notas = int(input())
suma=0
for i in range(alumnos):
    for j in range(notas):
        n=float(input())
        suma += n
print(suma/(alumnos*notas))
