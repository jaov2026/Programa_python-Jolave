# MÓDULO DE LÓGICA DE NEGOCIO (REQ-02)

def calcular_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso de una sesión a partir de su duración y clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# BLOQUE PRINCIPAL (REQ-01 y REQ-03)

def main():
    # Matriz inicial con al menos 5 sesiones: [ID del Cliente, Duración (s), Clics]
    sesiones = [
        ["CLI-101", 210, 12],  # Cumple Alto (> 180 y > 8)
        ["CLI-102", 45, 5],    # Cumple Bajo (< 60)
        ["CLI-103", 120, 6],   # Cumple Medio
        ["CLI-104", 300, 2],   # Cumple Bajo (< 3 clics)
        ["CLI-105", 180, 8],   # Cumple Medio (valores límite)
        ["CLI-106", 250, 15]   # Cumple Alto (> 180 y > 8)
    ]

    # Generación del informe de salida
    print("=" * 42)
    print(f"{'ID DEL CLIENTE':<20} | {'COMPROMISO':<15}")
    print("=" * 42)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        # Invocación al módulo de evaluación
        nivel = calcular_compromiso(duracion,clics)
        print(f"{id_cliente:<20} | {nivel:<15}")

    print("=" * 42)

# Ejecución del programa
if __name__ == "__main__":
    main()
