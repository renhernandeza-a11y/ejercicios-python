print("bienvenido al cine")

usuario=input("ingrese nombre del usuario: ")
clave=input("ingrese contraseña")
publico=input("Indique el tipo de publico (Normal, Estudiante, Adulto Mayor):")
sala=input("Tipo de Sala (Normal, 3D, 4DX):")
cant_entradas=int(input("cuantas entradas:"))

precio=0
if publico=="normal":
    if sala=="normal":
        precio=5600
    if  sala=="3d":
        precio=7800
    if sala=="4dx":
        precio=12000
if publico=="estudiante":
    if sala=="normal":
        precio=3400
    if sala=="3d":
        precio=4800
    if  sala=="4dx":
        precio=7000
if publico=="adulto mayor":
    if sala=="normal":
        precio=2500
    if sala=="3d":
        precio=3500
    if sala=="4dx":
        precio=4800
subtotal=cant_entradas*precio
print("el total es de",subtotal)
