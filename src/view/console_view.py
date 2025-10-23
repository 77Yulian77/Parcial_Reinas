class ConsoleView:
    """Vista por consola: maneja entrada y salida del usuario."""
    
    def solicitar_posicion_inicial(self):
        """Pide al usuario una fila y columna válidas (0 a 7)."""
        while True:
            try:
                fila_usuario = int(input("Ingrese la fila inicial (0-7): "))
                columna_usuario = int(input("Ingrese la columna inicial (0-7): "))
                if 0 <= fila_usuario <= 7 and 0 <= columna_usuario <= 7:
                    return fila_usuario, columna_usuario
            except ValueError:
                pass
            print("Error: por favor ingrese números enteros entre 0 y 7.")

    def mostrar_tablero_de_solucion(self, pila_solucion):
        """Muestra el tablero usando la pila de una solución."""
        # Extraer los 8 valores (fila 0 a 7)
        columna_fila_0 = pila_solucion.desapilar()
        columna_fila_1 = pila_solucion.desapilar()
        columna_fila_2 = pila_solucion.desapilar()
        columna_fila_3 = pila_solucion.desapilar()
        columna_fila_4 = pila_solucion.desapilar()
        columna_fila_5 = pila_solucion.desapilar()
        columna_fila_6 = pila_solucion.desapilar()
        columna_fila_7 = pila_solucion.desapilar()

        # Restaurar la pila
        pila_solucion.apilar(columna_fila_7)
        pila_solucion.apilar(columna_fila_6)
        pila_solucion.apilar(columna_fila_5)
        pila_solucion.apilar(columna_fila_4)
        pila_solucion.apilar(columna_fila_3)
        pila_solucion.apilar(columna_fila_2)
        pila_solucion.apilar(columna_fila_1)
        pila_solucion.apilar(columna_fila_0)

        lista_columnas = [
            columna_fila_0, columna_fila_1, columna_fila_2, columna_fila_3,
            columna_fila_4, columna_fila_5, columna_fila_6, columna_fila_7
        ]

        print("\n+---+---+---+---+---+---+---+---+")
        for indice_fila in range(8):
            linea = "|"
            for indice_columna in range(8):
                if lista_columnas[indice_fila] == indice_columna:
                    linea += " ♕ |"
                else:
                    linea += "   |"
            print(linea)
            print("+---+---+---+---+---+---+---+---+")