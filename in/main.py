# Creamos una lista llamada "nombres"
# Una lista puede guardar varios valores
nombres = ['julian', 'Alejandro', 'andrea']

# El operador "in" sirve para verificar si un elemento
# está dentro de una lista.
# Aquí preguntamos: ¿'julian' está dentro de la lista nombres?
# Como sí está, el resultado será True
print('julian' in nombres)

# El operador "not in" verifica si un elemento NO está en la lista.
# Aquí preguntamos: ¿14 NO está dentro de la lista nombres?
# Como 14 es un número y la lista solo contiene textos,
# entonces 14 no está en la lista.
# Por eso el resultado será True
print(14 not in nombres)
