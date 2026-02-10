class Pelicula:
    def __init__(self, titulo: str, genero: str, director: str, año_estreno: int):
        self.titulo = titulo
        self.genero = genero
        self.director = director
        self.año_estreno = año_estreno

    def imprimir_data(self):
        """
        Docstring for imprimir_data

        :param self: Description
        """
        print(f"El titulo de la pelicula es: ", self.titulo)
        print(f"El genero de la pelicula es: ", self.genero)
        print(f"El director de la pelicula es: ", self.director)
        print(f"El año de estreno de la pelicula es: ", self.año_estreno)


pelicula1 = Pelicula("Interestellar", "Ciencia ficcion", "Christopher Nolan", 2014)
pelicula1.imprimir_data()
