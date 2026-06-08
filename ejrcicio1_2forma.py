import os, time
agenda = []
print("Bienvido")
for x in range (3):
    nombre = input(f"Ingrese su nombre {x+1} : ")
    telefono = int(input(f"Ingrese su teléfono {x+1} :"))
    contacto = {
        "nombre" : nombre,
        "teléfono" : telefono
    }
    agenda.append(contacto)
for x in agenda:
    print(x["nombre"], "->" , x["teléfono"])