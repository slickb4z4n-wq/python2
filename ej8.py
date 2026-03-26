import os
os.system("cls") 


nombre = []

while True:
    
        nomb = input("Ingrese un nombre: ")
    
        if nomb == "fin":
          
            break
            
        else:
    
          nombre.append(nomb)
          
nombre.sort()

for nom in nombre:
            print(nom)          
          


a = 0

for nom in nombre:
    if nom.lower().startswith("a") or nom.lower().startswith("e"):
        a += 1
        
print("Cantidad de nombres que empiezan con A o E:", a)        



buscar = input("Busca nombre:")

if buscar in nombre:
    print("el nombre si esta")
    
else:
    print("el nombre no esta")
    
