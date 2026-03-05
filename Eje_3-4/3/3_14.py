suma = 0 
producto = 1

for numero in range(20, 401, 2): 
   suma += numero
   producto = producto * numero
   
print(f"La suma de dos numeros par es {suma}")
print(f"El producto es un numero extremadamente grande {producto}")
