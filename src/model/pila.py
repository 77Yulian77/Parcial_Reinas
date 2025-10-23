from src.model.nodo_pila import NodoPila

class Pila:
    """Implementación manual de una pila (LIFO) usando nodos enlazados."""
    def __init__(self):
        self.cima = None
        self.tamano = 0

    def esta_vacia(self):
        """Devuelve True si la pila no tiene elementos."""
        return self.cima is None

    def apilar(self, dato):
        """Agrega un nuevo elemento en la cima de la pila."""
        nuevo_nodo = NodoPila(dato)
        nuevo_nodo.siguiente = self.cima
        self.cima = nuevo_nodo
        self.tamano += 1

    def desapilar(self):
        """Elimina y devuelve el elemento en la cima de la pila."""
        if self.esta_vacia():
            raise Exception("La pila está vacía")
        dato = self.cima.dato
        self.cima = self.cima.siguiente
        self.tamano -= 1
        return dato