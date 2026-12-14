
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


def validar_titulo(texto):
    return texto.strip() != ""


def validar_duracion(texto):
    try:
        return int(texto) > 0
    except ValueError:
        return False


def validar_escuchas(texto):
    try:
        return int(texto) >= 0
    except ValueError:
        return False


def agregar_album(albumes):
    codigo = input("codigo").strip()
    titulo = input("Título: ").strip()
    artista = input("artista").strip()
    Genero = input("Genero").strip()
    año_lanzamiento= input("año de lanzamiento").isdigit()
    sello_discografico = input("sello discografico").strip()
    es_nacional = input("es nacional").strip()
    precio = int((input("precio")).isdigit()
    copias = int((input("copias")).isdigit()

    if not validar_titulo(titulo):
        print("Error: el título no puede estar vacío ni contener solo espacios.")
        return
    if not validar_duracion(duracion):
        print("Error: la duración debe ser un entero mayor que cero.")
        return
    if not validar_escuchas(escuchas):
        print("Error: las escuchas deben ser un entero mayor o igual que cero.")
        return

    albumes = {
            'AL001': ['tierra y Mar', 'los porteños', 'rock', 2018, 'sonidoSur', True],
    'AL002': ['Noche Eterna','dark Room','Metal',2020,'NightLabel', False],
    'Al003': ['Pop Hits 2022','Varios','Pop',2022,'GlobalBeats', False],
    'Al004': ['Alma Latina','C. Reyes','Salsa',2019,'RitmoVivo', True],
    'AL005': ['Jazz en casa','The Blue Trio','jazz', 2021, 'blueNote', False],
    'Al006': ['Electronica 5.0','DJ phantom','electronica', 2023, 'WaveSound', False]
    }

    catalogo = {
    'Al001': [9990, 8],
    'Al002': [11990, 0],
    'Al003': [7990, 15],
    'Al004': [9990, 4],
    'Al005': [13990, 2],
    'Al006': [8990, 7],
}
    Genero = { 'rock', 'Pop', 'jazz', 'Salsa','Electronica','Metal'   
}
    albumes.append()
    print(f"Se agregó el album'{titulo}'.")


def buscar_episodio(albumes, titulo):
    for posicion, episodio in enumerate(albumes):
        if episodio["titulo"] == titulo:
            return posicion
    return -1


def eliminar_episodio(catalogo,codigo):
    posicion = buscar_episodio(catalogo,codigo)
    if posicion == -1:
        print(f"El album '{titulo}' no se encuentra registrado.")
    else:
        albumes.pop(posicion)
        print(f"Se eliminó el episodio '{titulo}'.")


def actualizar_destacados(albumes):
    for albumes in albumes:
        albumes["destacado"] = episodio["escuchas"] >= 100


def mostrar_catalogo(catalogo):
    estado = "DESTACADO" if catalogo["destacado"] else "NO DESTACADO"
    print(f"Título: {catalogo['codigo']}")


def mostrar_albumes(albumes):
    actualizar_destacados(catalogo)
    print("=== LISTA DE EPISODIOS ===")
   


def main():
    albumes = []

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            copias_genero(catalogo)
        elif opcion == 2:
            titulo = input("Título a buscar: ")
            posicion = buscar_albumes(, titulo)
            if posicion == -1:
                print(f"El album '{titulo}' no se encuentra registrado.")
            else:
                print(f"Posición encontrada (índice): {posicion}")
                mostrar_datos(albumes[posicion])
        elif opcion == 3:
            actualizar_precio(catalogo)
            print("precios actualizados.")
        elif opcion == 4:
            actualizar_destacados(catalogo)
            print("Estados destacados actualizados.")
        elif opcion == 5:
            titulo = input("Título a eliminar: ")
            eliminar_albumes(albumes, titulo)
            
        elif opcion == 6:
            print("Programa finalizado.")
            break


main()
