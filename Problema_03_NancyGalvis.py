"""
Curso: Fundamentos de Programación (213022) - UNAD
Fase 5 - Evaluación Final POA
Estudiante: Nancy Viviana Galvis Gutierrez
Grupo: 213022B_2204
Problema 3: Control de inventario y cálculo de reabastecimiento
"""


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a solicitar para un artículo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual).
    - Si stock_actual >= stock_minimo: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario, invoca la función de cálculo por cada
    artículo y muestra en consola el reporte consolidado de reabastecimiento.
    """
    print("=" * 68)
    print("       SISTEMA DE CONTROL DE INVENTARIO Y REABASTECIMIENTO")
    print("=" * 68)
    print(f"{'CÓDIGO':<10} {'ARTÍCULO':<24} {'ACTUAL':<8} {'MÍNIMO':<8} {'A PEDIR':<10}")
    print("-" * 68)

    total_unidades_pedir = 0

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir

        estado = f"{cantidad_pedir} und." if cantidad_pedir > 0 else "0 (OK)"
        print(f"{codigo:<10} {nombre:<24} {stock_actual:<8} {stock_minimo:<8} {estado:<10}")

    print("-" * 68)
    print(f"Total de unidades a solicitar en orden de compra: {total_unidades_pedir}")
    print("=" * 68)


def main():
    # Matriz inicial con al menos 5 artículos:
    # Formato por fila: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado Mecánico USB", 8, 15],
        ["ART-02", "Mouse Inalámbrico", 22, 20],
        ["ART-03", "Monitor LED 24 pulgadas", 4, 10],
        ["ART-04", "Cable HDMI 2 metros", 15, 15],
        ["ART-05", "Memoria USB 64 GB", 9, 25],
        ["ART-06", "Diadema con Micrófono", 12, 10]
    ]

    generar_informe_inventario(inventario)


if __name__ == "__main__":
    main()