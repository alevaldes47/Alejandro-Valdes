def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def cupos_genero(genero, peliculas, cartelera):
    total = 0
    for codigo in peliculas:
        if peliculas[codigo][1].lower() == genero.lower():
            total += cartelera[codigo][1]
    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(p_min, p_max, peliculas, cartelera):
    resultados = []
    for codigo in cartelera:
        precio = cartelera[codigo][0]
        cupos = cartelera[codigo][1]
        if p_min <= precio <= p_max and cupos > 0:
            titulo = peliculas[codigo][0]
            resultados.append(f"{titulo}--{codigo}")
            
    if len(resultados) > 0:
        resultados.sort()
        print(f"Las películas encontradas son: {resultados}")
    else:
        print("No hay películas en ese rango de precios.")

def buscar_codigo(codigo, diccionario):
    if codigo.upper() in diccionario:
        return True
    return False

def actualizar_precio(codigo, nuevo_precio, cartelera):
    if buscar_codigo(codigo, cartelera):
        cartelera[codigo.upper()][0] = nuevo_precio
        return True
    return False

def eliminar_pelicula(codigo, peliculas, cartelera):
    if buscar_codigo(codigo, peliculas):
        peliculas.pop(codigo.upper())
        cartelera.pop(codigo.upper())
        return True
    return False

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera):
    codigo_up = codigo.upper()
    es_3d_bool = True if es_3d.lower() == 's' else False
    
    peliculas[codigo_up] = [titulo, genero, int(duracion), clasificacion, idioma, es_3d_bool]
    cartelera[codigo_up] = [int(precio), int(cupos)]
    return True

# Validaciones para agregar película
def validar_codigo(codigo, peliculas):
    if len(codigo.strip()) >= 1 and not buscar_codigo(codigo, peliculas):
        return True
    return False

def validar_texto(texto):
    if len(texto.strip()) >= 1:
        return True
    return False

def validar_duracion(duracion: str):
    try:
        if int(duracion) > 0:
            return True
        return False
    except ValueError:
        return False

def validar_clasificacion(clasificacion):
    if clasificacion in ['A', 'B', 'C']:
        return True
    return False

def validar_es_3d(es_3d):
    if es_3d.lower() == 's' or es_3d.lower() == 'n':
        return True
    return False

def validar_precio(precio: str):
    try:
        if int(precio) > 0:
            return True
        return False
    except ValueError:
        return False

def validar_cupos(cupos: str):
    try:
        if int(cupos) >= 0:
            return True
        return False
    except ValueError:
        return False

def main():
    peliculas = {
        'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
        'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
        'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
        'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
        'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
        'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
    }
    
    cartelera = {
        'P101': [5990, 40],
        'P102': [7990, 0],
        'P103': [4990, 25],
        'P104': [6990, 12],
        'P105': [8990, 8],
        'P106': [7490, 3]
    }

    while True:
        menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            genero = input("Ingrese género a consultar: ")
            cupos_genero(genero, peliculas, cartelera)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= p_min:
                        busqueda_precio(p_min, p_max, peliculas, cartelera)
                        break
                    else:
                        print("Valores inválidos.")
                except ValueError:
                    print("Debe ingresar valores enteros")
                
        elif opcion == 3:
            continuar = 's'
            while continuar == 's':
                codigo = input("Ingrese código de película: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        resultado = actualizar_precio(codigo, nuevo_precio, cartelera)
                        if resultado == True:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser mayor a cero.")
                except ValueError:
                    print("Debe ser numerico y mayor a cero")
                
                continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                
        elif opcion == 4:
            codigo = input("Ingrese código de película: ")
            titulo = input("Ingrese título: ")
            genero = input("Ingrese género: ")
            duracion = input("Ingrese duración (minutos): ")
            clasificacion = input("Ingrese clasificación: ")
            idioma = input("Ingrese idioma: ")
            es_3d = input("¿Es 3D? (s/n): ")
            precio = input("Ingrese precio: ")
            cupos = input("Ingrese cupos: ")

            es_valido = True
            
            if not validar_codigo(codigo, peliculas):
                print("El código no puede estar vacío o ya existe.")
                es_valido = False
            if not validar_texto(titulo):
                print("El título no puede estar vacío.")
                es_valido = False
            if not validar_texto(genero):
                print("El género no puede estar vacío.")
                es_valido = False
            if not validar_duracion(duracion):
                print("La duración debe ser un entero mayor que cero.")
                es_valido = False
            if not validar_clasificacion(clasificacion):
                print("La clasificación debe ser A, B o C.")
                es_valido = False
            if not validar_texto(idioma):
                print("El idioma no puede estar vacío.")
                es_valido = False
            if not validar_es_3d(es_3d):
                print("El campo 3D debe ser 's' o 'n'.")
                es_valido = False
            if not validar_precio(precio):
                print("El precio debe ser un entero mayor que cero.")
                es_valido = False
            if not validar_cupos(cupos):
                print("Los cupos deben ser enteros mayores o iguales a cero.")
                es_valido = False

            if es_valido == True:
                agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera)
                print("Película agregada")
                
        elif opcion == 5:
            codigo = input("Ingrese código de película a eliminar: ")
            resultado = eliminar_pelicula(codigo, peliculas, cartelera)
            if resultado == True:
                print("Película eliminada")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break

main()
