import os, time
#Diccionarios: llave-valor(key-value) la llave se escribe en comillas no confundir con un string
persona = {
    "rut" : 16666666,
    "nombre" : "Elsa",
    "apellido" : "Pato",
    "edad" : 25,
    "altura" : 1.65,
    "usa_lentes" : True
}

print(persona) #no es buena practica
print(persona["rut"])
print(persona["nombre"])

#Vamos a recorrer un diccionario
for x in persona: # x es el valor de la llave en este caso
    print( x, " - " ,persona[x] )

#Comandos de utilidad en los diccionarios
print( persona.keys() ) # Me entrega una lista con las keys
print( persona.values() ) # Me entrrga una lista con los valores
print( persona.items() ) # Me entrega ambos a modo de tuplas

#Vamos a modificar el diccionario:

print(persona)
persona["mascota"] = "Cholito" #Si no existe la key la agrega al final
persona["edad"] = 26 #Si ya existe la key modifica al valor que ya existe por el nuevo
persona["edad"] += 1 #Mismo concepto solo que aqui se entiende que se le puede sumar al valor
persona.pop("altura") #Esto sirve para eliminar la key y el value
print("persona")

print( persona.get(("edad"))) #da el valor de una llave, si no existe la llave, devuelve none evita el error
print (persona["edad"]) #Posible error

print(len(persona)) #Cuantas parejas de llave-valor existen