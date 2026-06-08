import os, time
# Crea un programa que almacene una agenda telefónica utilizando un diccionario.
#El programa debe:
#1. Crear un diccionario vacío.
#2. Solicitar al usuario el nombre de 3 personas.
#3. Solicitar el teléfono de cada persona.
#4. Guardar los datos en el diccionario.
#5. Mostrar toda la agenda al finalizar.
agenda = {}
nombres = []
numeros = []
print ("Bienvenido")

for x in range(3):
    nombre = input(f"Ingrese su nombre {x+1} : ")
    while True:
        try:
            numero = int(input(f"Ingrese su número {x+1} : "))
            if numero > 0 :
                break
            else:
                print("Error! Su núemero debe contener 9 digitos y no ser menor a 0!")
        except:
            print("Error! debe ingresar un número entero")
        
    nombres.append(nombre)
    numeros.append(numero)
agenda["nombres"] = nombres
agenda["numeros"] = numeros

print(agenda)
print(agenda)

