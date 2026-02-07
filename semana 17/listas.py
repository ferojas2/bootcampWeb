

# Programa básico para trabajar con listas

# Pedimos los números al usuario
entrada = input("Ingrese números separados por comas: ")

# Convertimos el texto en una lista de números
lista = []
numeros = entrada.split(",")

for n in numeros:
    lista.append(int(n))

# Mostramos la longitud de la lista
print("Cantidad de números:", len(lista))

# Sumamos los números
suma = 0
for n in lista:
    suma = suma + n

print("Suma total:", suma)

# Buscamos un número en la lista
buscar = int(input("Ingrese un número a buscar: "))

if buscar in lista:
    print("El número está en la posición:", lista.index(buscar))
else:
    print("El número no está en la lista")

# Eliminamos el último número
lista.pop()

print("Lista final:", lista)
