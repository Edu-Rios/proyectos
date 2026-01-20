print("Hello, World!")
#LISTAS
#DECLARACION DE LISTAS E IMPRESION
a = []
print(a)
a=["hola", "buenos dias", "saludos"]
print(a)
print(a[1])


#MODIFICAR LISTAS
a[0]="hello"
print(a)
a.append("bon jorn") #AGREGA UN ELEMENTO AL FINAL DE LA LISTA
print(a)
a.insert(1, "hola") #AGREGA UN ELEMENTO EN LA POSICION INDICADA
print(a)

#ELIMINAR ELEMENTOS DE UNA LISTA
a.pop() #ELIMINA EL ULTIMO ELEMENTO DE LA LISTA
print(a)
a.remove("buenos dias") #ELIMINA EL ELEMENTO INDICADO
print(a)
a.clear() #ELIMINA TODOS LOS ELEMENTOS DE LA LISTA
print(a)

#FUNCIONES 

a=["Buenos dias", "Nice day", "Buongiorno", "Salve"]
print(a)

#contar un elemento de la lista
print(a.count("Buongiorno"))
#contar todos los elementos de la lista
print(len(a))
#contar en que posicion se encuentra un elemento
print(a.index("Nice day"))
#ordenas datos numericos
a=[8, 5, 3, 10]
a.sort()
print(a)

