mes = float(input("Introduce un mes (1-12):"))
dia = float(input("Introduce un dia (1-31)"))

if mes != int(mes) or dia != int(dia):
    print("Error: mes y dia deben ser numeros enteros")
else:
    mes = int(mes)
    dia = int(dia)
    
    if mes < 1 or mes > 12:
        print("Error: mes no valido")
    else:
        if mes == 2:
            dias_mes = 29
        elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
            dias_mes == 30
        else:
            dias_mes == 31
        if dia < 1 or dia > dias_mes:
            print("Error: El dia no existe en ese mes")
        else:
            print("Fecha valida:", dia , "/", mes)