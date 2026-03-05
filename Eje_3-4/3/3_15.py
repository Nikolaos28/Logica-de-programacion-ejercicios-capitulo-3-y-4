import random
total_numeros = 500
contador_positivos = 0
lista_numeros = []

for _ in range(total_numeros):
    numero = random.randint(-1000, 1000)   # número, no tupla
    lista_numeros.append(numero)
    if numero > 0:
        contador_positivos += 1

print(f"El resultado de contar números positivos es de {contador_positivos}")