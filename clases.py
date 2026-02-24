# ACTIVIDAD - LIBRO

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
    pass  # atributo libros

# método agregar_libros(libro)
def agregar_libros(libro):
    pass
#método mostrar_libros()
def mostrar_libros():
    pass

# 3. RELACIÓN DE COMPOSICIÓN:
class Estante:
    pass  #atributo libros

# agregar_libro()
def agregar_libro():
    pass
# mostrar_libros()
def mostrar_libros():
    pass

# 4. PROBAR CÓDIGO
"""
1. crear 2 objetos clase Libro
2. 1 objeto en Biblioteca + agregar libros a biblioteca
3. 1 objeto en clase Estante + agregar libros a Estante
4. llamar método mostar_libros( en ambos casos)
"""