from clases.peliculas import Pelicula


def menu():
    print("\n--- PLATAFORMA DE STREAMING ---")
    print("1. Añadir pelicula.")
    print("2. Añadir serie.")
    print("3. Añadir documental.")
    print("4. Reproducir contenido.")
    print("5. Recomendar contenido.")
    print("6. Buscar por genero.")
    print("7. Salir.")


while True:
    menu()
    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        titulo_peli = input("Ingresa el titulo: ")
        genero = input("Ingresa el genero: ")
        director = input("Ingresa el director: ")
        año = int(input("Ingresa el año de estreno: "))

        pelicula = Pelicula(titulo_peli, genero, director, año)
        print("\nPelicula creada correctamente.")
        pelicula.imprimir_data()

    elif opcion == "2":
        titulo_serie = input("Ingresa el titulo de la serie: ")
        temporadas = input("Ingresa el numero de temporadas: ")
        print("Serie agregada correctamente.")

    elif opcion == "3":
        titulo_doc = input("Ingresa el nombre del documental: ")
        tema = input("Ingresa el tema principal: ")
        print("Documental agregado correctamente.")

    elif opcion == "4":
        titulo = input("Ingresa el titulo que deseas reproducir: ")

    elif opcion == "5":
        genero = input("Ingresa un genero para recomendar: ")

    elif opcion == "6":
        genero = input("Ingresa el genero a buscar: ")

    elif opcion == "7":
        print("Saliendo del sistema...")
        break

    else:
        print("ERROR: ingresa el numero correspondiente.")
