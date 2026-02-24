# ACTIVIDAD - LIBRO
print("-" * 10, "BIBLIOTECA PERSONAL", "-" * 10)
# 1. CREAR CLASE PRINCIPAL
class Libro:

# constructor init + atrubitos
    def __init__(self, título, autor, páginas):
        self.__título = título
        self.__autor = autor
        self.__páginas = páginas

# métodos accesadores y mutadores
    def get_título(self):
        return self.__título
    def get_autor(self):
        return self.__autor
    def get_páginas(self):
        return self.__páginas
    
    def set_título(self, título_nuevo):
        self.__título = título_nuevo
    def set_autor(self, autor_nuevo):
        self.__autor = autor_nuevo
    def set_páginas(self, páginas_nuevo):
        self.__páginas = páginas_nuevo


# 2. RELACIÓN DE COLABORACIÓN:

class Biblioteca:
    def __init__(self):
        self.libros = [] # atributo libros, como lista para poder agregar elementos

# método agregar_libros(libro)
    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"\nSe ha agregado {libro.get_título()} a la Biblioteca")
#método mostrar_libros()
    def mostrar_libros(self):
        print("\n===== BIBLIOTECA=====")
        for libro in self.libros:
            print(f"Nombre: {libro.get_título()} | Autor: {libro.get_autor()} | N° páginas: {libro.get_páginas()}")

# 3. RELACIÓN DE COMPOSICIÓN:
class Estante:
    def __init__(self):
        self.libros = [] #atributo libros

# agregar_libro()
    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"\n{libro.get_título()} agregado a Estante")
# mostrar_libros()
    def mostrar_libros(self):
        print("\n--- E S T A N T E ---")
        for libro in self.libros:
            print(f"Nombre: {libro.get_título()} | Autor: {libro.get_autor()} | N° páginas: {libro.get_páginas()}")

# 4. PROBAR CÓDIGO

# 1. crear 2 objetos clase Libro
libro1 = Libro("El Retrato de Dorian Gray", "Oscar Wilde", 300)
libro2 = Libro("World War Z", "Max Brooks", 342)

# 2. 1 objeto en Biblioteca + agregar libros a biblioteca
library = Biblioteca()
library.agregar_libro(libro1)
library.agregar_libro(libro2)

library.mostrar_libros()
# 3. 1 objeto en clase Estante + agregar libros a Estante
shelf = Estante()
shelf.agregar_libro(libro1)
shelf.agregar_libro(libro2)

shelf.mostrar_libros()
# 4. llamar método mostar_libros( en ambos casos)