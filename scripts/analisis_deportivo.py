
import pandas as pd
import matplotlib.pyplot as plt

# Cargar el archivo de datos
# Se usa ruta relativa para garantizar reproducibilidad en cualquier entorno
df = pd.read_csv("datos/partidos.csv")

print("Datos cargados:")
print(df)

# Calcular partidos ganados para cada equipo
# Se recorre cada equipo contando victorias como local y como visitante
equipos = list(set(df["equipo_local"].tolist() + df["equipo_visitante"].tolist()))
ganados = {}

for equipo in equipos:
    # Victorias como local: goles_local mayor a goles_visitante
    g_local = len(df[(df["equipo_local"] == equipo) & (df["goles_local"] > df["goles_visitante"])])
    # Victorias como visitante: goles_visitante mayor a goles_local
    g_visit = len(df[(df["equipo_visitante"] == equipo) & (df["goles_visitante"] > df["goles_local"])])
    ganados[equipo] = g_local + g_visit

# Tabla de posiciones ordenada de mayor a menor
tabla = pd.Series(ganados).sort_values(ascending=False)
print("\nTabla de posiciones:")
print(tabla)

# Promedio de goles por partido
promedio = (df["goles_local"] + df["goles_visitante"]).mean()
print(f"\nPromedio de goles por partido: {promedio:.2f}")

# Grafico comparativo de rendimiento entre equipos
fig, ax = plt.subplots()
ax.bar(tabla.index, tabla.values, color="steelblue")
ax.set_title("Partidos Ganados por Equipo")
ax.set_xlabel("Equipo")
ax.set_ylabel("Partidos Ganados")
plt.tight_layout()
plt.savefig("resultados/grafico_rendimiento.png")
plt.show()
print("Grafico guardado en /resultados/")
