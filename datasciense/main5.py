from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ruta_csv = Path(__file__).resolve().parent / "Titanic-Dataset.csv"
titanic = pd.read_csv(ruta_csv) 

"""TRATAR NULOS"""
print("\nANTES\n")
print(f"Embarked - nulos: {titanic["Embarked"].isna().sum()}")
print(titanic["Embarked"].value_counts()) #CUENTA LA CANTIDAD DE CADA VALOR 

#Rellenar nulos de Embarked con "S"(Southhampton - el más comun)}
titanic["Embarked"] = titanic["Embarked"].fillna("S") #Rellena los nulos al valor que se le asigna("S")

print("\nDESPUES\n")
print(f"Embarked - nulos: {titanic["Embarked"].isna().sum()}")
print(titanic["Embarked"].value_counts())

"""CAMBIAR NOMBRES DE LAS COLUMNAS"""
print("Columnas: ", titanic.columns.tolist()) #NOS MUESTRA LOS NOMBRES DE LAS COLUMNAS ORIGINALES

titanic_renovado = titanic.rename(columns={
    "PassengerId" : "Id_pasajero",
    "Survived" : "Sobrevivio",
    "Pclass" : "Clase",
    "Name": "Nombre",
    "Sex" : "Sexo",
    "Age" : "Edad",
    "Fare" : "Tarifa"   
})
print("Columnas:", titanic_renovado.columns.tolist())
print(titanic_renovado[["Nombre", "Sexo"]])