import math
compra = 0
factura = 0
cantidad_unidades = 0
iva = 15
descuento = 5
hola = "Hola, que tal estas? espero te encuentres bien, y hayas tenido una buena experiencia en nuestras tiendas"

print(hola)

si = (input("Realizaste alguna compra? Escribe 'si' o 'no' ")).lower()
print(si)

if si == "si":
  
  print("Que ariculo/s compraste?")
  tipo_articulos = print(input("Especificalos aqui :"))
  
  cantidad_unidades = print(input(f"Escribe cuantas unidades de compraste :"))
  cantidad_unidades_Int = int(cantidad_unidades)
else:
   print("Gracias por su visita")
   
   


precio = int(input("Coloca el precio de tu articulo/s aqui :"))
print(precio)



print(precio * cantidad_unidades)