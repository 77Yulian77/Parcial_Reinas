class NodoCola:
    """Representa un nodo en la cola. Contiene un dato y una referencia al siguiente nodo."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None