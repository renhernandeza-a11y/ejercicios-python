persona=(input("ingrese tipo de usuario:adulto,estudiante,adulto mayor:"))
horario=input("ingrese horario (punta/normal):") 

if persona=="estudiante":
    if horario=="punta":
        print("$590")
    else:
        print("$490")
if persona=="adulto":
    if horario=="punta":
        print("$890")
    else:
        print("$790")
if persona=="adulto mayor":
    if horario=="punta":
        print("$490")
    else:
        print("$390")
    print("la tarifa a pagar sera de:"{valor})
    print("gracias por viajar con nosotros")
