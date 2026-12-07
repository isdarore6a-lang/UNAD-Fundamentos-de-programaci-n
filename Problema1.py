def clasificar_compromiso(duracion, clics):
    """
    Calcula la clasificación de compromiso de una sesión
    a partir de su duración en segundos y número de clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones y muestra en pantalla el ID
    de cada cliente junto con su clasificación final de compromiso.
    """
    print("=== INFORME DE COMPROMISO DE SESIONES ===")
    print(f"{'ID Cliente':<15} | {'Clasificación':<15}")
    print("-" * 33)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {clasificacion:<15}")


def main():
    # Matriz inicial con 6 sesiones (mínimo 5 requeridas)
    # Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones = [
        ["CLI-001", 240, 12],  # Alto: duración > 180 y clics > 8
        ["CLI-002", 45, 5],    # Bajo: duración < 60
        ["CLI-003", 120, 6],   # Medio: caso intermedio
        ["CLI-004", 190, 2],   # Bajo: clics < 3
        ["CLI-005", 180, 8],   # Medio: valores límite exactos
        ["CLI-006", 310, 15]   # Alto: duración > 180 y clics > 8
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()