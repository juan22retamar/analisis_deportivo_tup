
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("datos/partidos.csv")


print("Datos cargados:")
print(df)


ganados_local = df[df["goles_local"] > df["goles_visitante"]]["equipo_local"].value_counts()


ganados_visitante = df[df["goles_visitante"] > df["goles_local"]]["equipo_visitante"].value_counts()


total_ganados = ganados_local.add(ganados_visitante, fill_value=0)
total_ganados = total_ganados.sort_values(ascending=False)

print("\nPartidos ganados por equipo:")
print(total_ganados)


promedio = (df["goles_local"] + df["goles_visitante"]).mean()
print(f"\nPromedio de goles por partido: {promedio:.2f}")


total_ganados.plot(kind="bar", color="steelblue")
plt.title("Partidos Ganados por Equipo")
plt.xlabel("Equipo")
plt.ylabel("Partidos Ganados")
plt.tight_layout()
plt.savefig("resultados/grafico_rendimiento.png")
plt.show()
print("Grafico guardado en /resultados/")
