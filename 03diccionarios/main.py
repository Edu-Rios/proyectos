'''
#DICCIONARIO
#Crear y mostrar diccionarios
a={}
print(a)
#clave - valor
a={
    "Nombre":"Einstein",
    "Edad":70,
    "Domicilio":"Av. La palma 125",
    "Telefono":"4273647414"
}
print(a)
print(a["Nombre"])

#Modificar un valor del diccionario
a["Edad"]=60
print(a)

#Borrar un elementos del diccionario
del a["Edad"]
print(a)
a.pop("Nombre")#Borra elemto por parametro
print("Borra nombre:", a)
a.popitem()#Borra el ultimo elemnto
print("Borra ultimo elemento:", a)

#Agregar al diccionario
a["Titulo"]="Ing. Fisico"
print(a)

a.keys() #Entrega las claves
a.values() #Entrega los valores
a.items() #Entrega clave - valor

#print(a.keys())
for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for calve, valor in a.items():
    print(clave, " - ", valor)

    '''
b=[
    {
    "Nombre":"Einstein",
    "Edad":70,
    "Domicilio":"Av. La palma 125",
    "Telefonos":["4273647414", "4473647415", "4673647416"]
},

{
    "Nombre":"Newton",
    "Edad":50,
    "Domicilio":"Av. La palma 125",
    "Telefono":"4423647414"
},

{
    "Nombre":"Pascal",
    "Edad":60,
    "Domicilio":"Av. La palma 125",
    "Telefono":"4123647414"
}
]

#Agregar un diccionario a a la lista 
b.append({
    "Nombre":"Galileo",
    "Edad":55,
    "Domicilio":"Av. La palma 125",
    "Telefono":"4323647414"
})
print("Agregamos diccionario",b)

#Agregar un elemento a Newton
b[1]["Aportaciones"]="Ley de la gravedad"
print("Nuevo elemento Newton",b)

#Borrar el ultimo elemento del arreglo
b.pop()
print("Borramos el ultimo elemento",b)

#Modificar la edad de Einstein 
b[0]["Edad"]=75
print("Einsten cumplio años",b)
#Mostrar el segundo telefono de Einstein
print("Segundo tel de Einsten", b[0]["Telefonos"][1])