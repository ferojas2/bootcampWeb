# Programa que lee dos valores y muestra el mayor

valor1 = int(input("Ingrese el primer valor: "))
valor2 = int(input("Ingrese el segundo valor: "))

if valor1 > valor2:
    print("El valor mayor es:", valor1)
elif valor2 > valor1:
    print("El valor mayor es:", valor2)
else:
    print("Los valores son iguales")
