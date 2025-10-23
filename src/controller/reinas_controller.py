from src.model.reinas_modelo import ReinasModelo
from src.view.console_view import ConsoleView

class ReinasController:
    """Controlador que coordina el flujo entre vista y modelo."""
    
    def __init__(self):
        self.modelo_reinas = ReinasModelo()
        self.vista_consola = ConsoleView()

    def ejecutar_aplicacion(self):
        """Ejecuta todo el flujo del programa."""
        fila_inicial, columna_inicial = self.vista_consola.solicitar_posicion_inicial()
        cola_resultados = self.modelo_reinas.buscar_soluciones_con_posicion_inicial(
            fila_inicial, columna_inicial
        )

        if cola_resultados.esta_vacia():
            print("\n No se encontraron soluciones con esa posición.")
        else:
            print(f"\n Se encontraron {cola_resultados.tamano} solución(es):")
            numero_solucion = 1
            while not cola_resultados.esta_vacia():
                print(f"\n- Solución #{numero_solucion} -")
                pila_solucion = cola_resultados.desencolar()
                self.vista_consola.mostrar_tablero_de_solucion(pila_solucion)
                numero_solucion += 1