#Ejercicio - Construcción exitosa de casa, utilizaremos un juego, que en base a un 
#dado de 32 caras, determine si podemos construir una casa o no se construye.
print("-------------------------------------------------------------")
print("Ejercicio 4 - Construcción exitosa de casa")
print("-------------------------------------------------------------")
import random
paso = 0
casaEnPie= False
try:
    paso += 1
    print(f"Turno {paso}")
    input("presione Enter para trabajar.....")
    dado = random.randint(1,32)
    if dado <=16:
        casaEnPie = True
        print("CONSTRUIDO: Tienes los cimientos")
    else:
        casaEnPie = False
        print("FALLO: No han llegado los materiales")
    paso += 1
    print(f"Turno {paso}")
    input("presione Enter para trabajar.....")  
    dado = random.randint(1,32)  
    if dado == 10:
        casaEnPie = False
        print("Perdió, no ha podido construir la casa")
    elif dado >= 11:
        casaEnPie = True
        print("Levantaste las paredes de la casa")
    else:
        casaEnPie = True
        print("Contratiempo...sigues en juego")
    paso += 1
    print(f"Turno {paso}")
    input("presione Enter para trabajar.....")  
    dado = random.randint(1,32)  
    if dado == 13:
        casaEnPie = False
        print("Perdió, no ha podido construir la casa")
    elif dado >= 11:
        casaEnPie = True
        print("Techo de la casa construído, ganastes")
    else:
        casaEnPie = True
        print("Te faltó dinero para terminar la casa.")
except ValueError:
    print("Ingreso de datos incorrecto")