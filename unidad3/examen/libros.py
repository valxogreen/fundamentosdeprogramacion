class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

class Lector:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tiene_libro = False

    def pedir_prestado(self, libro):
        if self.tiene_libro:
            print(f"{self.nombre} ya tiene un libro prestado")
        elif not libro.disponible:
            print(f"{libro.titulo} no está disponible")
        else:
            libro.disponible = False
            self.tiene_libro = True
            print(f"{self.nombre} se lleva {libro.titulo}")

    def devolver(self, libro):
        libro.disponible = True
        self.tiene_libro = False
        print(f"{self.nombre} devuelve {libro.titulo}")


libro1 = Libro("Pedro Páramo", "Juan Rulfo")
libro2 = Libro("El llano en llamas", "Juan Rulfo")
ana = Lector("Ana")
luis = Lector("Luis")
ana.pedir_prestado(libro1)
luis.pedir_prestado(libro1)
ana.pedir_prestado(libro2)
ana.devolver(libro1)
luis.pedir_prestado(libro1)

libro1 = Libro("Pedro Páramo", "Juan Rulfo")
libro2 = Libro("El llano en llamas", "Juan Rulfo")
ana = Lector("Ana")
luis = Lector("Luis")
ana.pedir_prestado(libro1)
luis.pedir_prestado(libro1)
ana.pedir_prestado(libro2)
ana.devolver(libro1)
luis.pedir_prestado(libro1)
