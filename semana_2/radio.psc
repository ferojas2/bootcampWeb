Funcion area_circulo(dato)
	definir radio como real
	radio <- dato
		Definir area como Real
		area <- 3.14159 * (radio ^ 2)
		Escribir "El área del círculo es: ", area
FinFuncion

algoritmo total
Escribir "Ingrese el radio del círculo: "
Leer dato
area_circulo(dato)
FinAlgoritmo
