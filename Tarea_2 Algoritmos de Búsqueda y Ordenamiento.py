#Trae la librería time
import time
#Trae la librería random
import random
#De la librería functools, trae la función wraps 
from functools import wraps

#Funciones Extras:

#Define la función crear_lista con los parámetros largo_lista y Nueva_Lista
def crear_lista_ordenada(largo_lista, Nueva_Lista):
    #Si largo_lista es igual o menor que 0
    if largo_lista<=0:
        #Retorna Nueva_Lista
        return Nueva_Lista
    #Sino, retorna un llamado recursivo de la función crear_lista, donde los parámetros largo_lista se le resta 1 unidad por llamado
    #y a Nueva_Lista se le concatena las listas que contienen como valor el resultado de largo_lista multiplicado por 10.
    else:
        return crear_lista_ordenada(largo_lista-1, Nueva_Lista + [largo_lista*10])

#Define la función crear_lista_random con los parámetros largo_lista y Nueva_Lista
def crear_lista_random(largo_lista, Nueva_Lista, posición):
    #Si posición es igual o menor que 0
    if posición<=0:
        #Retorna una lista que contiene los elementos de Nueva_Lista, pero con las posiciones de cada elemento elegidas al azar
        return random.sample(Nueva_Lista, k=largo_lista)
    #Sino, retorna un llamado recursivo de la función crear_lista_random, donde los parámetros posición se le resta 1 unidad por llamado
    #y a Nueva_Lista se le concatena las listas que contienen como valor el resultado de largo_lista multiplicado por 10.
    else:
        return crear_lista_random(largo_lista, Nueva_Lista + [posición*10], posición-1)

#Define la función crear_lista_random con los parámetros largo_lista y Nueva_Lista
def crear_lista_ordenada_random(largo_lista, Nueva_Lista, posición):
    #Si posición es igual o menor que 0:
    if posición<=0:
        #Retorna una lista que contiene los elementos de Nueva_Lista, pero con las posiciones de cada elemento elegidas al azar
        return random.sample(Nueva_Lista, k=largo_lista)
    #Sino, retorna un llamado recursivo de la función crear_lista_random, donde los parámetros posición se le resta 1 unidad por llamado
    #y a Nueva_Lista se le concatena las listas que contienen como valor el resultado de largo_lista multiplicado por 10.
    else:
        return crear_lista_random(largo_lista, Nueva_Lista + [posición*10], posición-1)

#Define la función buscar_elemento con los parámetros indice, Lista y posición
def buscar_elemento(indice, Lista, posición):
    #Si la posición es igual al indice, retorna el objeto de la primer posición de la Lista
    if indice==posición:
        return Lista[0]
    #Sino, retorna un llamado recursivo de la función buscar_elemento, donde los parámetros Lista se corta la primer posición por llamado
    #y posición se le suma una unidad
    else:
        return buscar_elemento(indice, Lista[1:], posición+1)

#Define la función busqueda_binaria_elemento con los parámetros indice, Lista y posición
def busqueda_binaria_elemento(indice, Lista, posición):
    #Si la posición es igual al indice, retorna el objeto ubicado en la mitad del rango máximo de la Lista
    if indice+1==(posición//2):
        return Lista[(posición//2)]
    else:
        return busqueda_binaria_elemento(indice, media_lista(indice, Lista, posición), posición//2)

#Define la función media_lista con los parámetros indice, Lista, Med
def media_lista(indice, Lista, Med):
    #Si el indice sumado con una unidad es mayor o igual a Med, retorna la mitad derecha de la lista, incluyendo a Med
    if indice+1>=Med:
        return Lista[Med:]
    #Sino, retorna la mitad izquierda de la lista, sin incluir a Med
    else:
        return Lista[:Med]

#Define la función tiempo de respuesta con parámetro funcion
def tiempo_de_respuesta(funcion):
    #llama a wraps (Decorador) para usar la funcion a llamar sin cambiar el código de la misma
    @wraps(funcion)
    #Define la función duracion con los parámetros de la función llamada
    def duracion(*args, **kwargs):
        #Inicia el conteo de tiempo de respuesta de la función
        inicio = time.perf_counter()
        #Define la variable respuesta como el resultado de la función llamada (desempaqueta también sus argumentos para su correcta ejecución)
        respuesta = funcion(*args, **kwargs)
        #Termina el conteo de tiempo de respuesta de la función
        final = time.perf_counter()
        #Escribe el texto "Demoró: ", luego escribe el resultado de restar final con inicio, y escribe el texto " segundos en responder"
        print("Demoró: ", (final-inicio), " segundos en responder")
        #Escribe la respuesta de la función
        return respuesta
    #Retorna el resultado de la función duracion
    return duracion
    
#Funciones Principales:

#Define la función Rec_Search_Secuencial_Ordenada con los parámetros indice y largo_lista
def Rec_Search_Secuencial_Ordenada(indice, largo_lista):
    #Comprueba si indice es un Entero Positivo
    if isinstance(indice, int) and indice>0:
        #Comprueba si largo_lista es un Entero Positivo distinto de 0
        if isinstance(largo_lista, int) and largo_lista>=0:
            #Comprueba si indice no es mayor que el largo de la lista
            if indice<=largo_lista:
                #Si todas las condiciones anteriormente explicadas son verdareras, llama a la función buscar_elemento con los parámetros elemento,
                #lista es el resultado de llamar a la función crear_lista_ordenada con los parámetros largo lista y lista vacía, y posición=0.
                return buscar_elemento(indice, crear_lista_ordenada(largo_lista, []), 0)
            #Si elemento es mayor que largo_lista, escribe mensaje de error específico   
            else:
                print("Error: Elemento se encuentra fuera de la lista")
        #Si largo_lista no es un Entero Positivo distinto de 0, escribe un mensaje de error específico
        else:  
            print("Error: Largo de la lista debe ser un entero positivo o igual a 0")
    #Si indice no es un Entero Positivo, escribe mensaje de error específico
    else:
        print("Error: Índice debe ser un entero positivo o igual a 0")

#Define la función Rec_Search_Secuencial_Desordenada con los parámetros indice y largo_lista
def Rec_Search_Secuencial_Desordenada(indice, largo_lista):
    #Comprueba si indice elemento es un Entero Positivo
    if isinstance(indice, int) and indice>0:
        #Comprueba si largo_lista es un Entero Positivo distinto de 0
        if isinstance(largo_lista, int) and largo_lista>=0:
            #Comprueba si indice no es mayor que el largo de la lista
            if indice<=largo_lista:
                #Si todas las condiciones anteriormente explicadas son verdareras, llama a la función buscar_elemento con los parámetros indice,
                #lista es el resultado de llamar a la función crear_lista_random con los parámetros largo lista y lista vacía, y posición=0.
                return buscar_elemento(indice, crear_lista_random(largo_lista, [], largo_lista), 0) 
            #Si elemento es mayor que largo_lista, escribe mensaje de error específico   
            else:
                print("Error: Elemento se encuentra fuera de la lista")
        #Si largo_lista no es un Entero Positivo distinto de 0, escribe un mensaje de error específico
        else:  
            print("Error: Largo de la lista debe ser un entero positivo o igual a 0")
    #Si indice no es un Entero Positivo, escribe mensaje de error específico
    else:
        print("Error: Índice debe ser un entero positivo o igual a 0")

#Define la función Rec_Search_Binaria con los parámetros indice y largo_lista
def Rec_Search_Binaria(indice, largo_lista):  #Unfixed!
    #Comprueba si elemento es un Entero Positivo
    if isinstance(indice, int) and indice>0:
        #Comprueba si largo_lista es un Entero Positivo distinto de 0
        if isinstance(largo_lista, int) and largo_lista>=0:
            #Comprueba si elemento no es mayor que el largo de la lista
            if indice<=largo_lista:
                #Si el indice sumado con una unidad es igual a la mitad de la posición, retorna el valor ubicado en la mitad de la lista
                if indice+1==(largo_lista//2):
                    return buscar_elemento((largo_lista//2), crear_lista_ordenada(largo_lista, []), 0)
                #Sino, llama recursivamente 
                else:
                    return buscar_elemento((largo_lista//2), (crear_lista_ordenada(largo_lista, [])[(largo_lista//2):]), 0)
                    
            #Si elemento es mayor que largo_lista, escribe mensaje de error específico   
            else:
                print("Error: Elemento se encuentra fuera de la lista")
        #Si largo_lista no es un Entero Positivo distinto de 0, escribe un mensaje de error específico
        else:  
            print("Error: Largo de la lista debe ser un entero positivo o igual a 0")
    #Si indice no es un Entero Positivo, escribe mensaje de error específico
    else:
        print("Error: Índice debe ser un entero positivo o igual a 0")

#Define la función Ite_Search_Secuencial_Ordenada con los parámetros indice y largo_lista
def Ite_Search_Secuencial_Ordenada(indice, largo_lista):
    #Comprueba si indice elemento es un Entero Positivo
    if isinstance(indice, int) and indice>0:
        #Comprueba si largo_lista es un Entero Positivo distinto de 0
        if isinstance(largo_lista, int) and largo_lista>=0:
            #Comprueba si indice no es mayor que el largo de la lista
            if indice<=largo_lista:
                #Si todas las condiciones anteriormente explicadas son verdareras, llama a la función auxiliar Ite_Search_Secuencial_Ordenada, con los
                #parámetros indice, el llamado de la funcion crear_lista_ordenada con los parámetros largo_lista y [] como Nueva_Lista como Lista de la función auxiliar y posición=0.
                return Ite_Search_Secuencial_Ordenada_aux(indice, crear_lista_ordenada(largo_lista, []), 0)
            #Si elemento es mayor que largo_lista, escribe mensaje de error específico   
            else:
                print("Error: Elemento se encuentra fuera de la lista")
        #Si largo_lista no es un Entero Positivo distinto de 0, escribe un mensaje de error específico
        else:  
            print("Error: Largo de la lista debe ser un entero positivo o igual a 0")
    #Si indice no es un Entero Positivo, escribe mensaje de error específico
    else:
        print("Error: Índice debe ser un entero positivo o igual a 0")

#Define la función auxiliar Ite_Search_Secuencial_Ordenada_aux con los parámetros indice y largo_lista
def Ite_Search_Secuencial_Ordenada_aux(indice, Lista, posicion):
    #Define indice como la variable i
    i = indice
    #Define Lista como la variable datos
    datos = Lista
    #Define posicion como la variable u
    u = posicion
    #Mientras i sea distinto de u, recorta datos desde la posición 1 y suma 1 a u
    while(i!=u):
        datos = datos[1:]
        u = u+1
    #Si i es igual a u, retorna el primer objeto de datos
    if i==u:
        return datos[0]

#Define la función Ite_Search_Secuencial_Ordenada con los parámetros indice y largo_lista
def Ite_Search_Secuencial_Desordenada(indice, largo_lista):
    #Comprueba si indice elemento es un Entero Positivo
    if isinstance(indice, int) and indice>0:
        #Comprueba si largo_lista es un Entero Positivo distinto de 0
        if isinstance(largo_lista, int) and largo_lista>=0:
            #Comprueba si indice no es mayor que el largo de la lista
            if indice<=largo_lista:
                #Si todas las condiciones anteriormente explicadas son verdareras, llama a la función auxiliar Ite_Search_Secuencial_Ordenada, con los
                #parámetros indice, el llamado de la funcion crear_lista_ordenada con los parámetros largo_lista y [] como Nueva_Lista como Lista de la función auxiliar y posición=0.
                return Ite_Search_Secuencial_Desordenada_aux(indice, crear_lista_random(largo_lista, [], largo_lista), 0)
            #Si elemento es mayor que largo_lista, escribe mensaje de error específico   
            else:
                print("Error: Elemento se encuentra fuera de la lista")
        #Si largo_lista no es un Entero Positivo distinto de 0, escribe un mensaje de error específico
        else:  
            print("Error: Largo de la lista debe ser un entero positivo o igual a 0")
    #Si indice no es un Entero Positivo, escribe mensaje de error específico
    else:
        print("Error: Índice debe ser un entero positivo o igual a 0")

#Define la función auxiliar Ite_Search_Secuencial_Ordenada_aux con los parámetros indice y largo_lista
def Ite_Search_Secuencial_Desordenada_aux(indice, Lista, posicion):
    #Define indice como la variable i
    i = indice
    #Define Lista como la variable datos
    datos = Lista
    #Define posicion como la variable u
    u = posicion
    #Mientras i sea distinto de u, recorta datos desde la posición 1 y suma 1 a u
    while(i!=u):
        datos = datos[1:]
        u = u+1
    #Si i es igual a u, retorna el primer objeto de datos
    if i==u:
        return datos[0]
