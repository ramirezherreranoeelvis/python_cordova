#Trabajando con diccionarios
mi_dict = {'nombre':'Jorge','edad':34, 'ciudad':'Lima' }
print(mi_dict)

#Traer valor a través de su llave
valor1 = mi_dict.get('nombre')
print(valor1)

#Traer las llaves
llaves = mi_dict.keys()
print(llaves)

#Traer los valores
valores = mi_dict.values()
print(valores)

#Pares de valores
pares = mi_dict.items()
print(pares)

#Eliminar valores
mi_dict.pop('edad')
print(mi_dict)

#Modificar datos
mi_dict.update({'ciudad': 'Arequipa', 'nombre':'Luis'})
print(mi_dict)

#Eliminar datos
mi_dict.clear()
print(mi_dict)

