"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Actividad: Fase 5 - Evaluación Final POA
Estudiante: David Santiago León Clavijo
Problema 3: Control de Inventario y Reabastecimiento
"""


def calcular_cantidad_pedido(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta de unidades a solicitar para un artículo.

    Parámetros:
        stock_actual (int): Existencias disponibles actualmente en inventario.
        stock_minimo (int): Existencias mínimas requeridas para operar.

    Retorna:
        int: Cantidad exacta a pedir (0 si el stock es suficiente).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario e imprime en consola el informe
    con el nombre de cada artículo y la cantidad exacta a solicitar.
    """
    print("=" * 64)
    print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 64)
    print(f"{'CÓDIGO':<10} | {'NOMBRE DEL ARTÍCULO':<30} | {'A PEDIR':>15}")
    print("-" * 64)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)
        print(f"{codigo:<10} | {nombre:<30} | {cantidad_pedir:>10} und.")

    print("=" * 64)


def main():
    # Matriz inicial con 6 artículos (superando el mínimo de 5 exigido)
    # Formato por fila: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Óptico Inalámbrico", 35, 25],
        ["ART-003", "Monitor LED 24 Pulgadas", 8, 15],
        ["ART-004", "Cable HDMI 2.0 (2m)", 50, 50],
        ["ART-005", "Memoria RAM DDR4 16GB", 6, 18],
        ["ART-006", "Disco Sólido SSD 512GB", 22, 15],
    ]

    generar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()