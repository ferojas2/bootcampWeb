Funcion D <- SumaPares ( LIM )
	//definir limite Como Entero
	definir suma Como Entero
	suma <- 0
	para i <- 1 hasta LIM hacer 
		si i mod 2 = 0 entonces 
			suma <- suma +i
		FinSi
	FinPara
	D <- SUMA
Fin Funcion

Algoritmo TOTALES
	escribir "ingrese el limite superior de la suma:"
	leer limite 
	D <- SumaPares(LIMITE)
	escribir "la suma de los numeros pares hasta el limite ", limite " es ",D 
	
FinAlgoritmo
