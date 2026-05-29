#Esto es un comentario de una sola línea 
"""Esto es un comentario de 
varias líneas"""

#Inicializando variasbles
nombre="Juan Miguel caballero Guevara 
edad=18
estado=True
nota=5.0

#Mostrar el contenido de las variables primt()
print("nombre:", nombre)
print("edad:", edad)
print("estado:", estado)
print("nota:", nota)

#que tipo de dato contiene cada variable 
print(type(nombre)) 
print(type(edad)) 
print(type(estado))
print(type(nota))

#vamos a utilizar la función input() para recoger datos por medio del teclado 
nombre=input("¿como te llamas?")
edad=input("¿que edad tiene?")
estado=input("¿en que estado te encuentros?")
nota=input("¿que edad tiene?")

#para visualizar que guardamos en las variables anteriores 
print("hola,", nombre," un gusto conocerte")
print("Tu edad es:", edad)
print("Tu estado es:", estado)
print("Tu nota es:,", nota)
