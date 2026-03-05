num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))

seleccionOp = int(input("Seleccione operacioin (1-Suma, 2-Resta, 3-Multiplicacion, 4-Division)"))

if seleccionOp == 1:
    resultado = num1 + num2
    print(resultado)
elif seleccionOp == 2:
    resultado = num1 - num2
    print(resultado)
elif seleccionOp == 3:
    resultado = num1 * num2
    print(resultado)
elif seleccionOp == 4:
    if num2 != 0:
        resultado = num1 / num2
        print(resultado)
    else:
     print("No se puede dividir entre 0")
else:
    print("Opcion invalida")