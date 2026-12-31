from pathlib import Path
import pandas as pd

ruta_csv = Path(__file__).resolve().parent / "Titanic-Dataset.csv"
titanic = pd.read_csv(ruta_csv)

"""Ver y eliminar filas con valores nulos"""
nulos = titanic.isna()
print(nulos.sum())

porcentaje_nulos = (titanic.isna().sum() / len(titanic)*100) #

print(f"{round(porcentaje_nulos, 2)}")

print(titanic.isna())

#Eliminar nulos
titanic_sin_nulos= titanic.dropna()
print(f"Filas despues de eliminar: {len(titanic_sin_nulos)}")

#1. Eliminar si tienen nulos en "Age" o "Embarked"
titanic_filtrado = titanic.dropna(subset= ["Age", "Embarked"])
print(f"{len(titanic_filtrado)} filas despues de sacar nulos en Age o Embarked")


#2. Eliminar solo si todas las columnas son nulas
titanic_todos_nulos= titanic.dropna(how= "all")
print(f"{len(titanic_todos_nulos)} filas despues de retirar solo si hay nulos")

#3. Mantener filas con al menos 10 valores no-nulos
titanic_thresh = titanic.dropna(thresh=10)
print(f"{len(titanic_thresh)} filas")

#Comprobar pero es lo mismo que el 3
pd.set_option("display.max_rows", None) #Cambia el comportamiento para mostrar todas las filas

mapa_nulos = titanic[["Embarked", "Cabin", "Age"]].isna()

print("----MAPA COMPLETO----")
print(mapa_nulos)

print("\n ----FILAS CON 3 NULOS ----")
print(mapa_nulos[mapa_nulos.sum(axis=1) == 3])