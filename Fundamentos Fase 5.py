# 1. Definición de la matriz (4 recursos x 6 columnas: Nombre + 5 días)
matriz_horas = [
    ["Ana García", 8, 8, 8, 8, 8],       # Total: 40 (Horario estándar)
    ["Carlos Ruiz", 9, 9, 8, 9, 8],      # Total: 43 (Sobretiempo)
    ["Elena Gómez", 7, 8, 7, 8, 7],      # Total: 37 (Horario estándar)
    ["Luis Torres", 10, 8, 9, 8, 10]     # Total: 45 (Sobretiempo)
]

# 2. Módulo (función) para calcular horas y clasificar la jornada
def procesar_jornada(matriz):
    resultados = []
    
    for fila in matriz:
        nombre = fila[0]
        # Sumamos desde el índice 1 hasta el final (Lunes a Viernes)
        total_horas = sum(fila[1:])
        
        # Lógica de negocio
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"
            
        resultados.append((nombre, total_horas, clasificacion))
        
    return resultados

# 3. Ejecución y salida de datos
reporte_semanal = procesar_jornada(matriz_horas)

print(f"{'Recurso':<15} | {'Total Horas':<12} | {'Clasificación'}")
print("-" * 48)

for nombre, horas, estado in reporte_semanal:
    print(f"{nombre:<15} | {horas:<12} | {estado}")
