#esto es un comentario de una sola linea
"""esto es un comentario de varias lineas
"""

#inicializacion variable
nombre="emmanuel alexis arguello diaz"
edad=13
estado=True
nota=5.0

#mostrar el contenido de variables print()
print(nombre)
print(edad)
print(estado)
print(nota)

#Que tipo de dato contiene cada variable

print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos utilizar la funcion input para recoger datos por medio del teclado
nombre=input("¿como te llamas?")
edad=input("¿que edad tienes?")
estado=input("¿en que estado te encuentras?") 
nota=input("¿cual es la nota?")

#para visualizar lo que guardamos en las variables anteriores
print("hola",nombre,"un gusto conocerte")
print("tu edad es:",edad)
print("tu estado es:",estado)
print("tu nota es:",nota)
