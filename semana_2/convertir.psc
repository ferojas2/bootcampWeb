
Funcion convertir_celsius_a_fahrenheit(temperatura_celsius)
	Definir celsius Como Caracter
		Definir temperatura_fahrenheit como Real
		temperatura_fahrenheit <- (temperatura_celsius * 9/5) + 32
		Escribir temperatura_celsius, " grados Celsius son equivalentes a ", temperatura_fahrenheit, " grados Fahrenheit."
FinFuncion


algoritmo convertir
Leer temperatura_celsius
convertir_celsius_a_fahrenheit(temperatura_celsius)
FinAlgoritmo
