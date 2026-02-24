# ACTIVIDAD - LIBRO

# 1. CREAR CLASE PRINCIPAL
class Libro:   
    título = ""  # atributos de clase
    autor = ""
    páginas = "" 

# constructor init
    def __init__(self, título, autor, páginas):
        self.título = título
        self.autor = autor
        self.páginas = páginas

# métodos accesadores
    def get_título():
        pass
    def get_autor():
        pass
    def get_páginas():
        pass
    def set_título():
        pass
    def set_autor():
        pass
    def set_páginas():
        pass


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