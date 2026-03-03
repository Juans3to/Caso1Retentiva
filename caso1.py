import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Estilo visual más limpio
sns.set(style="whitegrid", palette="muted", font_scale=1.2)

# --- Cargar dataset ---
df = pd.read_csv("Caso1Retentiva/DatosDepurados2.csv")

# --- Convertir Screen Time (horas decimales) a minutos ---
df["Screen Time After School (min)"] = df["Screen time after school"] * 60

# --- Convertir Bed/Wake time a minutos desde medianoche ---
def time_to_minutes(t):
    try:
        h, m, s = map(int, t.split(":"))
        return h*60 + m
    except:
        return None

df["Bed time (min)"] = df["Bed time"].apply(time_to_minutes)
df["Wake time (min)"] = df["Wake time"].apply(time_to_minutes)

# --- Estadísticas básicas ---
print("\nResumen de variables:")
print(df[["Memory time", "Screen Time After School (min)", "Bed time (min)", "Wake time (min)"]].describe())

# --- Correlaciones ---
print("\nCorrelaciones con Memory time:")
print(df[["Memory time", "Screen Time After School (min)", "Bed time (min)", "Wake time (min)"]].corr(method="pearson"))

# --- Gráficos de dispersión ---
plt.figure(figsize=(7,5))
sns.scatterplot(x="Screen Time After School (min)", y="Memory time", data=df, color="skyblue")
sns.regplot(x="Screen Time After School (min)", y="Memory time", data=df, scatter=False, color="darkblue")
plt.title("Relación entre tiempo en pantalla y memoria")
plt.xlabel("Tiempo en pantalla (minutos)")
plt.ylabel("Tiempo en juego de memoria")
plt.show()

plt.figure(figsize=(7,5))
sns.scatterplot(x="Bed time (min)", y="Memory time", data=df, color="lightgreen")
sns.regplot(x="Bed time (min)", y="Memory time", data=df, scatter=False, color="darkgreen")
plt.title("Relación entre hora de dormir y memoria")
plt.xlabel("Hora de dormir (minutos desde medianoche)")
plt.ylabel("Tiempo en juego de memoria")
plt.show()

plt.figure(figsize=(7,5))
sns.scatterplot(x="Wake time (min)", y="Memory time", data=df, color="salmon")
sns.regplot(x="Wake time (min)", y="Memory time", data=df, scatter=False, color="red")
plt.title("Relación entre hora de despertar y memoria")
plt.xlabel("Hora de despertar (minutos desde medianoche)")
plt.ylabel("Tiempo en juego de memoria")
plt.show()


