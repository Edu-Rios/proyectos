#TUPLAS /*NO SON MODIFICABLES*/
#Crear y mostrar tuplas
a=()
print(a)
a=("Hello", "hola", "Hallo", "Hallo")
print(a)
#Mostrar un elemnto de la tupla
print(a[1])

#Modificar elementos de la tupla
#a[0]="Bonjour" #Error, las tuplas son inmutables
#FUNCIONES
print(a.count("Hallo")) #Cuenta cuantas veces aparece un elemento en la tupla
print(len(a)) #Muestra los elementos de la tupla
print(a.index("hola")) #Muestra la posicion del elemento in