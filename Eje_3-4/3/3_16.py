precio = float(input())
cantidad = int(input())
subtotal = precio * cantidad
iva=subtotal * 0.15
total = subtotal + iva
if total>1000:
    total*=0.95
print(total)
