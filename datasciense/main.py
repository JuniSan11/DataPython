import pandas as pd

titanic = pd.read_csv("Titanic-Dataset.csv")

print(titanic.describe(include="object"))

edades = titanic.Age.max()
print(edades)

"""CREACION DE NUEVAS COLUMNAS: """

titanic["Fare_Euros"]= titanic["Fare"] * 1.18

print(titanic[["Fare_Euros", "Fare"]].head())

titanic.to_csv("titanic_euros.csv", index= False) #Hacer nuevos archivos

"""Eliminar columnas o filas"""

eliminacion = titanic.drop("Cabin", axis=1)
print(eliminacion)

eliminacion.to_csv("titanic_drop.csv",index=False)

print(titanic.head())