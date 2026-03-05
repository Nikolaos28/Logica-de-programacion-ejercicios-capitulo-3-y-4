piso = int(input("Ingrese el piso actual (1-25):"))
boton = int(input("Presione boton (1 = SUBIR), (2 = BAJAR)"))

if piso < 1 or piso > 25:
    print("Piso invalido")
    
else:
    
    if piso == 1:
        if boton == 1:
            piso = piso + 1
            print("El ascensor sube al piso", piso)
        else:
            print("En el piso 1 solo se puede subir.")
    elif piso == 25:
        if boton == 2:
            piso = piso - 1
            print("El ascensor baja al piso", piso)
        else:
            print("En el piso 25 solo se puede bajar")
    else:
        if boton == 1:
            piso = piso + 1
            print("El ascensor sube al piso",piso)
        elif boton == 2: 
            piso = piso - 1
            print("El ascensor baja al piso", piso)
        else:
            print("Boton invalido")