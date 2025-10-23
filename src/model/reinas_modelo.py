from src.model.pila import Pila
from src.model.cola import Cola

class ReinasModelo:
    """Modelo del problema de las 8 reinas. Usando soluciones predefinidas válidas."""
    
    def __init__(self):
        # Cada sublista representa una solución: índice = fila, valor = columna
        self.lista_de_soluciones_validas = [
            [0, 4, 7, 5, 2, 6, 1, 3],
            [1, 3, 5, 7, 2, 0, 6, 4],
            [2, 0, 6, 4, 7, 1, 3, 5],
            [3, 0, 4, 7, 1, 6, 2, 5],
            [4, 1, 3, 6, 2, 7, 5, 0],
            [5, 2, 6, 1, 7, 4, 0, 3],
            [6, 3, 0, 2, 5, 1, 4, 7],
            [7, 1, 3, 0, 6, 4, 2, 5]
        ]

    def convertir_lista_a_pila(self, solucion_lista):
        """Convierte una lista de columnas en una pila (fila 0 en la cima)."""
        pila_resultante = Pila()
        pila_resultante.apilar(solucion_lista[7])
        pila_resultante.apilar(solucion_lista[6])
        pila_resultante.apilar(solucion_lista[5])
        pila_resultante.apilar(solucion_lista[4])
        pila_resultante.apilar(solucion_lista[3])
        pila_resultante.apilar(solucion_lista[2])
        pila_resultante.apilar(solucion_lista[1])
        pila_resultante.apilar(solucion_lista[0])
        return pila_resultante

    def buscar_soluciones_con_posicion_inicial(self, fila_inicial, columna_inicial):
        """Devuelve una cola con todas las soluciones que incluyen la posición dada."""
        cola_de_soluciones = Cola()
        for solucion in self.lista_de_soluciones_validas:
            if solucion[fila_inicial] == columna_inicial:
                pila_solucion = self.convertir_lista_a_pila(solucion)
                cola_de_soluciones.encolar(pila_solucion)
        return cola_de_soluciones