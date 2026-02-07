frutas = ["manzana", "pera", "platano","naranja","uva"]
#comienzan desde el indice 0
print(frutas[2:5])

print(frutas[:]) #dara todo desde el inicio hasta el fin

print(frutas[3:]) # solo da el comienzo y devuelve hasta final

print(frutas[1:5:2]) #comienzo, fin y de cuanto en cuanto


#iterar un arreglo 
for fruta in frutas:
    print("fruta:", fruta)

#añadir un elemento al arreglo, lo agrego  al final
frutas.append("piña")

#añadir más de un elemento lo agrego al final
frutas.extend(["kiwi", "guayaba"])

#unir dos listas en una nueva con operador de concatenación + 
frutasYverduras = frutas + ["zanahoria", "chayote", "brocoli"]
print(frutasYverduras)

#repite el contenido de una lista n veces en este caso repitio la lista completa dos veces
frutasYverduras = frutas + ["zanahoria", "chayote", "brocoli"]
frutasYverduras *= 2
print(frutasYverduras)

#añadir un elemento a una lista puedes elegir agregarlo en cierta posición
frutasYverduras = frutas + ["zanahoria", "chayote", "brocoli"]
frutasYverduras.insert(8,"Aguacate")
print(frutasYverduras)

#modificar elementos
vocales = ['*','*','*','*','*']
print("antes de cambio simple", vocales)
vocales[4] = 'u'
print("despues de cambio simple", vocales) #cambio el ultimo elemento por la vocal u

vocales [2:4] = ['i', 'o']
print("despues de cambio mas de un elemento", vocales) #cambio los dos asterirsticos antes de la u por la posición indicada

vocales[0] = 'a' #cambio del primer asterisco por la letra a

vocales[1:2]  = 'e' #cambio del segundo elementopor la letra e

#iteración para asignar las vocales de acuerdo a la posición
for i in (range(len(vocales))): 
    if i ==0:
        vocales[i] = 'a'
    elif i ==1:
        vocales[i] = 'e'
    elif i ==2:
        vocales[i] = 'i'
    elif i ==3:
        vocales[i] = 'o'
    else:
        vocales[i] = 'u'

#eliminar elemento al encontrar la primer coincidencia
frutasYverduras = frutas + ["zanahoria", "chayote", "brocoli"]
frutasYverduras.insert(8,"manzana")
print(frutasYverduras) #aqui se encuentra MAnzana repetida
frutasYverduras.remove("manzana") #elimino la primer coincidencia de manzana
frutasYverduras.pop() #elimina ultimo elemento del arreglo
frutasYverduras.clear() #limpia el arreglo 

#busca en el arreglo
if 'nispero' in frutasYverduras:
    print("si existe")
else:
    print("no existe")

if 'mango' not in frutasYverduras:
    print("no eciste mango en tu lista")

#busca en el arreglo

def buscaPalabra(palabra, arreglo):
    if palabra in arreglo:
        print("si existe")
    else:
        print("no existe")


buscaPalabra('mesa', frutasYverduras)
buscaPalabra('piña', ['ddf','dfdfdf','rgfe']) #busca desde un rango dado en ese momento

def obtenerPosicion(criterrio, arreglo):
    indice = None
    try:
        indice = arreglo.index(criterrio)
        return indice
    except ValueError:
        return -1
    
    posicionBusqueda = obtenerPosicion('p',vocales)

    if(posicionBusqueda > -1):
         print("Si existe el elemento y esta en la posició")
    else:
        print("No existe el elemento")


########################## truplas ##################

## truplas = listas con peliculiaridades, no puden mutar es decir no pueden cambiar su valor

arreglo = [2,4]
tupla = "lunes", "martes","miercoles","jueves","viernes"
def recorrerTupla(param1, param2, param3):
    print(len(param1))
recorrerTupla(tupla,'a','b')

######################### diccionarios #####################3

#opcion 1 de construir un diccionario
persona = {
    "nombre" : "juan",
    "edad" : 25
}
#opcion 2 de construir un diccionario
otra_persona =dict(nombre = "pedro", edad = 40)

#acceder al diccionario para obtener valores
print(persona["nombre"])       
print(otra_persona["nombre"])
print(persona.get('edad'))
print(persona.get('ciudad', 'No establecida')) # si la propiedad no existe saca un valor por default en este caso sale 'No establecida ya que para persona 
                                                #solo se tiene nombre y edad
print(persona.get('ciudad')) # si no se establece valor por default retorna un None

#recorrer diccionario para obtener valores en este caso juan y 25
for v in persona.values():
    print(v)

#recorre el diccionario para obtener las llaves en este caso nombre y edad
for v in persona.keys():
    print(v)

persona['ciudad'] = 'CDMX' # se agregara esta llave con valor al diccionario de persona

#opciones para eliminar elementos en el diccionario
persona.pop('ciudad')
persona.popitem() #elimina el ultimo elemento del diccionario

del persona["nombre"] #elimina el primer elemento del diccionario
print(persona)

#diccionarios con otro diccionario interno
personaNew = {
    "nombre" : "juan",
    "edad" : 25,
    "hijo" :{
        "nombre" : "maria",
        "edad" : 5
    }
}
print(personaNew["hijo"]["nombre"]) #obtiene maria