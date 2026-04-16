import os

respuesta = os.system("ping -n 1 google.com")
if respuesta == 0:
    print("Funciona la red")
else:
    print ("No hay conectividad")