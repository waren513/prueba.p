GENEROS_VALIDOS = {"rock", "pop", "jazz", "salsa", "electronica", "metal"}


def mostrar_menu():
    print("========= MENU ===================")
    print("1. Copias por género")
    print("2. Busqueda de álbum por rango de precio")
    print("3. Actualizar precio álbum")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
    print("==================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Elige una opción (1 a 6): "))
        except ValueError:
            print("Debes ingresar un número entero del 1 al 6.")
            continue

        if 1 <= opcion <= 6:
            return opcion
        print("La opción debe estar entre 1 y 6.")


def validar_texto(texto):
    return texto.strip() != ""


def leer_entero(mensaje, minimo=0):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= minimo:
                return valor
            print(f"El número debe ser mayor o igual a {minimo}.")
        except ValueError:
            print("Debes ingresar un número entero válido.")


def copias_por_genero(albumes, catalogo):
    genero = input("Ingresa el género a consultar: ").strip().lower()
    total_copias = 0

    for codigo, datos in albumes.items():
        if datos[2].lower() == genero and codigo in catalogo:
            total_copias += catalogo[codigo][1]

    print(f"Total de copias para '{genero}': {total_copias}")


def buscar_por_rango_precio(albumes, catalogo):
    precio_min = leer_entero("Precio mínimo: ", minimo=0)
    precio_max = leer_entero("Precio máximo: ", minimo=precio_min)

    encontrados = False
    for codigo, info_precio in catalogo.items():
        precio, copias = info_precio
        if precio_min <= precio <= precio_max and codigo in albumes:
            titulo, artista, genero, anio, sello, nacional = albumes[codigo]
            print(f"[{codigo}] {titulo} - {artista} | Precio: ${precio} | Copias: {copias}")
            encontrados = True

    if not encontrados:
        print("No se encontraron álbumes en ese rango de precio.")


def actualizar_precio(catalogo):
    codigo = input("Código del álbum a actualizar: ").strip().upper()
    if codigo not in catalogo:
        print(f"El código '{codigo}' no existe en el catálogo.")
        return

    nuevo_precio = leer_entero("Nuevo precio: ", minimo=1)
    catalogo[codigo][0] = nuevo_precio
    print(f"Precio actualizado para '{codigo}': ${nuevo_precio}")


def agregar_album(albumes, catalogo):
    codigo = input("Código (ej. AL007): ").strip().upper()
    if not validar_texto(codigo):
        print("Error: el código no puede estar vacío.")
        return
    if codigo in albumes:
        print(f"Error: el código '{codigo}' ya existe.")
        return

    titulo = input("Título: ").strip()
    if not validar_texto(titulo):
        print("Error: el título no puede estar vacío.")
        return

    artista = input("Artista: ").strip()
    if not validar_texto(artista):
        print("Error: el artista no puede estar vacío.")
        return

    genero = input("Género (rock, pop, jazz, salsa, electronica, metal): ").strip().lower()
    if genero not in GENEROS_VALIDOS:
        print("Error: género no válido.")
        return

    anio = leer_entero("Año de lanzamiento: ", minimo=1900)
    sello = input("Sello discográfico: ").strip()
    if not validar_texto(sello):
        print("Error: el sello discográfico no puede estar vacío.")
        return

    es_nacional_texto = input("¿Es nacional? (s/n): ").strip().lower()
    es_nacional = es_nacional_texto in ("s", "si", "sí", "true", "1")

    precio = leer_entero("Precio: ", minimo=1)
    copias = leer_entero("Copias disponibles: ", minimo=0)

    albumes[codigo] = [titulo, artista, genero, anio, sello, es_nacional]
    catalogo[codigo] = [precio, copias]
    print(f"Se agregó el álbum '{titulo}' ({codigo}).")


def eliminar_album(albumes, catalogo):
    codigo = input("Código del álbum a eliminar: ").strip().upper()
    if codigo not in albumes:
        print(f"No se encontró un álbum con el código '{codigo}'.")
        return

    titulo = albumes[codigo][0]
    del albumes[codigo]
    catalogo.pop(codigo, None)
    print(f"Se eliminó el álbum '{titulo}' ({codigo}).")


def main():
    albumes = {
        "AL001": ["Tierra y Mar", "Los Porteños", "rock", 2018, "SonidoSur", True],
        "AL002": ["Noche Eterna", "Dark Room", "metal", 2020, "NightLabel", False],
        "AL003": ["Pop Hits 2022", "Varios", "pop", 2022, "GlobalBeats", False],
        "AL004": ["Alma Latina", "C. Reyes", "salsa", 2019, "RitmoVivo", True],
        "AL005": ["Jazz en Casa", "The Blue Trio", "jazz", 2021, "BlueNote", False],
        "AL006": ["Electronica 5.0", "DJ Phantom", "electronica", 2023, "WaveSound", False],
    }

    catalogo = {
        "AL001": [9990, 8],
        "AL002": [11990, 0],
        "AL003": [7990, 15],
        "AL004": [9990, 4],
        "AL005": [13990, 2],
        "AL006": [8990, 7],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            copias_por_genero(albumes, catalogo)
        elif opcion == 2:
            buscar_por_rango_precio(albumes, catalogo)
        elif opcion == 3:
            actualizar_precio(catalogo)
        elif opcion == 4:
            agregar_album(albumes, catalogo)
        elif opcion == 5:
            eliminar_album(albumes, catalogo)
        elif opcion == 6:
            print("Programa finalizado.")
            break


main()
