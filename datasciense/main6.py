from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ruta_csv = Path(__file__).resolve().parent / "2019.csv"
df = pd.read_csv(ruta_csv)

"""ORDENAR VALORES EN EL DATAFRAME"""
df = df.sort_values("Country or region", ascending=False) #

print(df.head(10))

df = df.sort_values(["Score", "Generosity"])
print(df[["Score", "Country or region", "Generosity"]])

"""CONVERSION DE TIPOS"""
titanic=pd.read_csv("Titanic-Dataset.csv")

titanic = titanic.astype({ #CAMBIAR MUCHOS A LA VEZ
    "Pclass": str,
    "Fare": str,
    "Survived": str
})
titanic["Age"] = titanic["Age"].astype(int)#CAMBIAR POR COLUMNA