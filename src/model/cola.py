from src.model.nodo_cola import NodoCola

class Cola:
    """Implementación manual de una cola (FIFO) usando nodos enlazados."""
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def esta_vacia(self):
        """Devuelve True si la cola no tiene elementos."""
        return self.frente is None

    def encolar(self, dato):
        """Agrega un elemento al final de la cola."""
        nuevo_nodo = NodoCola(dato)
        if self.esta_vacia():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            self.final = nuevo_nodo
        self.tamano += 1

    def desencolar(self):
        """Elimina y devuelve el primer elemento de la cola."""
        if self.esta_vacia():
            raise Exception("La cola está vacía")
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato