# EV2 - Uso de Pandas y Numpy con archivo CSV
# Autor: [Tu nombre]
# Descripción: Análisis simple de calificaciones de alumnos
import pandas as pd
import numpy as np

# 1. Creamos un DataFrame con datos de ejemplo
data = {
    "Nombre": ["Ana", "Luis", "María", "Pedro", "Sofía", "Carlos", "Elena", "Jorge", "Lucía", "Diego"],
    "Calificación": [85, 90, 78, 95, 88, 72, 91, 84, 89, 76]
}

df = pd.DataFrame(data)

# 2. Guardamos el DataFrame en un archivo CSV
df.to_csv("calificaciones.csv", index=False)

# 3. Leemos el archivo CSV (como si lo hubiéramos recibido)
df = pd.read_csv("calificaciones.csv")

# 4. Mostramos los primeros registros
print("Datos de calificaciones:\n", df, "\n")

# 5. Estadísticas básicas
print("Promedio de calificaciones:", df["Calificación"].mean())
print("Calificación máxima:", df["Calificación"].max())
print("Calificación mínima:", df["Calificación"].min())
print("Desviación estándar:", np.std(df["Calificación"]))
print("Varianza:", np.var(df["Calificación"]), "\n")

# 6. Agregamos una nueva columna con observaciones
df["Resultado"] = np.where(df["Calificación"] >= 80, "Aprobado", "Reprobado")

print("Tabla con resultados finales:\n", df)

# 7. Guardamos el resultado final en otro archivo CSV
df.to_csv("calificaciones_resultado.csv", index=False)