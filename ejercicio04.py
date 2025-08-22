#Trabajar con tuplas
mi_tupla = (5, 23, 'adios', True, [5, '13', (5, 3)])
mi_tupla2 = (5, 9, 25, 5, 5)

#Contar valores
contador = mi_tupla2.count(5)
print(contador)

#Saber indice
indice = mi_tupla2.index(5)
print(indice)

#Agregar un nuevo valor (Generar un error)
mi_tupla2.append(25)
print(mi_tupla2)