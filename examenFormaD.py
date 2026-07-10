def validar_texto(texto):
    return texto.strip() != ""

def validar_duracion(duracion):
    return duracion > 0

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ["A", "B", "C"]

def validar_es_3d(valor):
    return valor.lower() in ["s", "n"]

def validar_precio(precio):
    return precio > 0

def validar_cupos(cupos):
    return cupos >= 0

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion del 1 al 6:   "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("opcion invalida")
        except ValueError:
            print("ingrese un valor numerico")

def validar_codigo(codigo, peliculas, cartelera):
    return codigo.upper() in peliculas

def cupos_genero(genero, peliculas, cartelera):
    total = 0
    encotrado = False
    for genero in peliculas:
        if peliculas[codigo][2].lower() == cartelera[codigo][2].lower():
            encotrado = True
            total += cartelera[codigo][1]

def busqueda_precio(p_minimo, p_maximo, peliculas, cartelera):
    lista=[]
    for codigo in cartelera:
        precio = [cartelera][0]
        cupos = [cartelera][1]
        if p_minimo <= precio <= p_maximo and cupos > 0:
            nombre = peliculas[codigo][0]
            
        if len(lista) == 0:  
            print("No se encontraron peliculas en ese rango de multa con cupos disponibles.")
        else:
            lista.sort()
            print("\n--- peliculas Encontradas ---")
            for item in lista:
                print(item)



 
def actualizar_precio(codigo, nuevo_precio, peliculas, cartelera):
    if validar_codigo(codigo, peliculas):
        cartelera[codigo.upper()][0] = nuevo_precio 
        return True                 
    return False 


def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d,
precio, cupos, peliculas, cartelera):
    peliculas[codigo] = [titulo,genero,duracion,clasificacion,idioma,es_3d]
    cartelera[codigo] = [precio,cupos]
    return True

    

def eliminar_pelicula(codigo, peliculas, cartelera):
   if validar_codigo(codigo, peliculas):
        del peliculas[codigo.upper()]
        del cartelera[codigo.upper()]
        return True
    


def main():
    while True:

        peliculas = {
            'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
            'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
            'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',False],
            'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
            'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
            'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',False]
        }
                
        
        cartelera = {
            'P101': [5990, 40],
            'P102': [7990, 0],
            'P103': [4990, 25],
            'P104': [6990, 12],
            'P105': [8990, 8],
            'P106': [7490, 3],
        }

        print("======MENU PRINCIPAL======")
        print(" 1 .- cupos por genero")
        print(" 2 .- busqueda de peliculas por rango de precio")
        print(" 3 .- actualizar precio de pelicula")
        print(" 4 .- agregar prelicula ")
        print(" 5 .- eliminar pelicula ")
        print(" 6 .- salir ")

        opcion = leer_opcion()

        if opcion == 1:
            genero = input("Ingrese la categoría del libro a buscar: ").strip()
            cupos_genero(genero, peliculas, cartelera)

            

        elif opcion == 2:
            while True:
                try:
                    p_minimo = int(input("Ingrese la multa mínima: "))
                    p_maximo = int(input("Ingrese la multa máxima: "))
                    if p_minimo >= 0 and p_maximo >= p_minimo:
                        busqueda_precio(p_minimo, p_maximo, peliculas, cartelera)
                        break
                    else:
                        print("Error: Rango inválido")
                except ValueError:
                    print("Error: Ingrese un valor numérico.")


        
        elif opcion == 3:
            seguir == "s"

            while seguir == "s":
                codigo = input("Ingrese el código del libro: ").strip().upper()
                
                
                if validar_codigo(codigo, peliculas):
                    while True: 
                        try:
                            nuevo_precio = int(input("Ingrese el nuevo precio: "))
                            
                            if validar_precio(nuevo_precio):
                                actualizar_precio(codigo, nuevo_precio, peliculas, cartelera)
                                print("precio actualizada correctamente.")
                                break
                            else:
                                print("el precio debe ser mayor a 0")
                        except ValueError:
                            print("Ingrese un valor numérico ")
                else:
                    print("Código de libro inexistente.")


                seguir = input("actualizar otro precio? (s/n):  ")



        
        elif opcion == 4:
            while True:
                codigo = input("ingrese el codigo:  ")
                if not validar_texto(codigo):
                    print("codigo invalido")
                titulo = input("ingrese el titulo:  ")
                if not validar_texto(titulo):
                    print("titulo invalido")
                genero = input("ingrese el genero:  ")
                if not validar_texto(genero):
                    print("genero invalido")
                duracion =int(input("ingrese la duracion:  "))
                if not validar_duracion(duracion):
                    print("duracion menor a cero")
                clasificacion = int(input("ingrese la clasificacion (A,B,C):   "))
                if not validar_clasificacion(clasificacion):
                    print("clasificacion invalida")
                idioma = input("ingrese el idioma: ")
                if not validar_texto(idioma):
                    print("idioma invalido")
                es_3d = input("ingrese si la pelicula es 3d (s/n):  ")
                if not validar_es_3d(es_3d):
                    print("valor ingresado invalido")
                precio = int(input("ingrese el precio:  "))
                if not validar_precio(precio):
                    print("precio invalido")
                cupos = int(input("ingrese la cantidad de cupos:   "))
                if not validar_cupos(cupos):
                    print("cupos invalidos")
                
                peliculas.append(titulo, genero, duracion, clasificacion, idioma, es_3d)
                cartelera.append(precio, cupos)


                 
            
        
        elif opcion == 5:
            codigo = input("Ingrese el código de la pelicula a eliminar: ").strip().upper()
            if eliminar_pelicula(codigo, peliculas, cartelera):
                print("la pelicula se ha eliminado correctamente de los registros.")
            else:
                print("Error: No se ha encontrado una pelicula con ese código.")

        
        elif opcion == 6:
            print("programa finalizado")
            break

main()
#disculpa, falle dos veces