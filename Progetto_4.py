
# Progetto finale – Analisi di Vendite in una Catena di Negozi

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Parte 1 – Dataset di base
# Creare un file CSV chiamato vendite.csv con almeno 30 righe che contenga le seguenti colonne:
# Data (formato YYYY-MM-DD)
# Negozio (stringa: es. Milano, Roma, Napoli…)
# Prodotto (stringa: es. Smartphone, Laptop, TV…)
# Quantità (intero)
# Prezzo_unitario (float)

data = [
    ["2026-01-02","Torino","Smartphone",8,599.99],
    ["2026-01-02","Firenze","Laptop",5,899.99],
    ["2026-01-02","Bologna","TV",3,1299.00],
    ["2026-01-03","Bari","Tablet",6,399.99],
    ["2026-01-03","Palermo","Smartphone",10,549.99],
    ["2026-01-03","Torino","Cuffie",15,79.99],
    ["2026-01-04","Firenze","Laptop",4,999.99],
    ["2026-01-04","Bologna","TV",2,1399.00],
    ["2026-01-04","Bari","Smartwatch",7,199.99],
    ["2026-01-05","Palermo","Console",3,499.99],
    ["2026-01-05","Torino","Tablet",5,379.99],
    ["2026-01-05","Firenze","Smartphone",6,579.99],
    ["2026-01-06","Bologna","Cuffie",12,89.99],
    ["2026-01-06","Bari","Laptop",3,1099.99],
    ["2026-01-06","Palermo","TV",4,1199.00],
    ["2026-01-07","Torino","Smartwatch",6,219.99],
    ["2026-01-07","Firenze","Console",4,499.99],
    ["2026-01-07","Bologna","Tablet",7,359.99],
    ["2026-01-08","Bari","TV",2,1499.00],
    ["2026-01-08","Palermo","Cuffie",14,69.99],
    ["2026-01-08","Torino","Laptop",3,949.99],
    ["2026-01-09","Firenze","Smartphone",9,589.99],
    ["2026-01-09","Bologna","Smartwatch",5,209.99],
    ["2026-01-09","Bari","Console",2,479.99],
    ["2026-01-10","Palermo","Tablet",8,389.99],
    ["2026-01-10","Torino","TV",3,1349.00],
    ["2026-01-10","Firenze","Cuffie",18,59.99],
    ["2026-01-11","Bologna","Laptop",5,1049.99],
    ["2026-01-11","Bari","Smartphone",7,569.99],
    ["2026-01-11","Palermo","Smartwatch",6,189.99],
    ["2026-01-12","Torino","Console",4,489.99],
    ["2026-01-12","Firenze","Tablet",6,369.99],
]

# Parte 2 – Importazione con Pandas
# Importare il file CSV in un DataFrame Pandas e stampare:
# le prime 5 righe (head())
# il numero di righe e colonne (shape)
# le informazioni generali (info())

dati = pd.DataFrame(data, columns=[
    "Data", "Negozio", "Prodotto", "Quantità", "Prezzo_unitario"
])

dati.to_csv("vendite.csv", index=False)

df = pd.read_csv("vendite.csv")

print("\nPRIME 5 RIGHE")
print(df.head())

print("\nSHAPE")
print(df.shape)

print("\nINFO")
print(df.info())

# Parte 3 – Elaborazioni con Pandas
# Aggiungere una colonna Incasso calcolata come Quantità * Prezzo_unitario.
# Calcolare con Pandas:
# l’incasso totale di tutta la catena
# l’incasso medio per negozio
# i 3 prodotti più venduti (in termini di quantità totale)
# Raggruppare i dati per Negozio e Prodotto e mostrare l’incasso medio.

df["Incasso"] = df["Quantità"] * df["Prezzo_unitario"]

print("\nINCASSO TOTALE CATENA")
print(df["Incasso"].sum())

print("\nINCASSO MEDIO PER NEGOZIO")
print(df.groupby("Negozio")["Incasso"].mean())

print("\nTOP 3 PRODOTTI PIÙ VENDUTI (QUANTITÀ)")
print(
    df.groupby("Prodotto")["Quantità"]
    .sum()
    .sort_values(ascending=False)
    .head(3)
)

print("\nINCASSO MEDIO PER NEGOZIO E PRODOTTO")
print(df.groupby(["Negozio", "Prodotto"])["Incasso"].mean())

# Parte 4 – Uso di NumPy
# Estrarre la colonna Quantità come array NumPy e calcolare:
# media, minimo, massimo e deviazione standard
# percentuale di vendite sopra la media

q = df["Quantità"].to_numpy()

print("\nSTATISTICHE QUANTITÀ (NUMPY)")
print("Media:", np.mean(q))
print("Min:", np.min(q))
print("Max:", np.max(q))
print("Deviazione standard:", np.std(q))

percentuale_sopra_media = np.sum(q > np.mean(q)) / len(q) * 100
print("Percentuale sopra la media:", percentuale_sopra_media, "%")

arr = df[["Quantità", "Prezzo_unitario"]].to_numpy()
incassi_np = arr[:, 0] * arr[:, 1]

print("Verifica incassi NumPy =", np.allclose(incassi_np, df["Incasso"]))

# Parte 5 – Visualizzazioni con Matplotlib
# Creare i seguenti grafici:
# Grafico a barre: incasso totale per ogni negozio.
# Grafico a torta: percentuale di incassi per ciascun prodotto.
# Grafico a linee: andamento giornaliero degli incassi totali della catena.

df.groupby("Negozio")["Incasso"].sum().plot(
    kind="bar",
    title="Incasso totale per negozio"
)
plt.ylabel("Euro")
plt.show()

df.groupby("Prodotto")["Incasso"].sum().plot(
    kind="pie",
    autopct="%1.1f%%",
    title="Percentuale incasso per prodotto"
)
plt.ylabel("")
plt.show()

df["Data"] = pd.to_datetime(df["Data"])
df.groupby("Data")["Incasso"].sum().plot(
    title="Andamento giornaliero incassi"
)
plt.ylabel("Euro")
plt.show()

# Parte 6 – Analisi Avanzata
# Creare una nuova colonna Categoria che raggruppi i prodotti in grandi famiglie (es. Smartphone e Laptop → Informatica, TV → Elettrodomestici).
# Calcolare per ogni categoria:
# incasso totale
# quantità media venduta
# Salvare il DataFrame aggiornato con le nuove colonne in un nuovo file vendite_analizzate.csv

macrocategoria = {
    "Smartphone": "Informatica",
    "Laptop": "Informatica",
    "Tablet": "Informatica",
    "TV": "Elettrodomestici",
    "Frigorifero": "Elettrodomestici",
    "Lavatrice": "Elettrodomestici",
    "Cuffie": "Accessori",
    "Smartwatch": "Accessori"
}

df["Categoria"] = df["Prodotto"].map(macrocategoria)

print("\nINCASSO TOTALE PER CATEGORIA")
print(df.groupby("Categoria")["Incasso"].sum())

print("\nQUANTITÀ MEDIA PER CATEGORIA")
print(df.groupby("Categoria")["Quantità"].mean())

df.to_csv("vendite_analizzate.csv", index=False)
