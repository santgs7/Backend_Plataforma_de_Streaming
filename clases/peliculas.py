class Pelicula:
    def __init__(self, titulo_peli: str, genero: str, director: str, año: int):
        self.titulo_peli = titulo_peli
        self.genero = genero
        self.director = director
        self.año = año

    def imprimir_data(self):
        """
        Docstring for imprimir_data

        :param self: Description
        """
        print(f"El titulo de la pelicula es: ", self.titulo_peli)
        print(f"El genero de la pelicula es: ", self.genero)
        print(f"El director de la pelicula es: ", self.director)
        print(f"El año de estreno de la pelicula es: ", self.año)


pelicula1 = Pelicula("Interestellar", "Ciencia ficcion", "Christopher Nolan", 2014)
pelicula1.imprimir_data()
