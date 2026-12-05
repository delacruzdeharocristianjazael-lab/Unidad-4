# Bloque 1: Error de división entre cero
try:
    total = 50 / 0
    print(total)
except ZeroDivisionError:
    print("Fallo matemático: no es posible dividir un valor entre 0.")

# Bloque 2: Error al buscar una llave inexistente en un diccionario
try:
    producto = {"articulo": "Teclado", "precio": 450}
    print(producto["stock"])
except KeyError:
    print("Fallo de búsqueda: la clave solicitada no existe en el registro.")

# Bloque 3: Error al intentar convertir texto inválido a número
try:
    edad = int("veinte")
    print(edad)
except ValueError:
    print("Fallo de conversión: el texto ingresado no corresponde a un número.")

# Bloque 4: Error al consultar una posición fuera del tamaño de la lista
try:
    colores = ["rojo", "azul", "verde"]
    print(colores[4])
except IndexError:
    print("Fallo de índice: estás intentando acceder a una posición que no existe.")

# Bloque 5: Error al operar tipos de datos incompatibles
try:
    suma = "100" + 25
    print(suma)
except TypeError:
    print("Fallo de tipo: no se puede sumar una cadena de texto con un entero.")