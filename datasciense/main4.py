import pandas as pd

titanic = pd.read_csv("Titanic-Dataset.csv")

"""Ver y eliminar filas con valores nulos"""
nulos = titanic.isna()
print(nulos.head())