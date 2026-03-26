
import os
os.system("cls") 

numeros = []
numero = 1

while numero > -1:
    
    numero = int(input("Ingrese un número: "))
    
    if numero > 0:
          numeros.append(numero)
    
    
suma = sum(numeros)

print(suma)
