class NodoPila:
    """Representa un nodo en la pila. Contiene un dato y una referencia al siguiente nodo."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None