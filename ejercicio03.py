#Aprendiendo listas
mi_lista = [5, 23, 3, 'Hola', False, [True, 5, [5, 3]]] #El número de orden inicia en 0
mi_lista2 = ['Manzana', 'Pera', 'Manzana', 'Pera']
print(mi_lista2)

#Agregando valores
mi_lista2.append('Uva')
print(mi_lista2)

#Borrando valores
mi_lista2.remove('Manzana')
print(mi_lista2)

#Eliminando valor final
mi_lista2.pop()
print(mi_lista2)

#Invertir
mi_lista2.reverse() 
print(mi_lista2)

#Obtener indice
indice = mi_lista2.index('Pera')
print(indice)

#Contando valores
contador = mi_lista2.count('Pera')
print(contador)


print(mi_lista2[3])