from pathlib import Path
import pandas as pd

ruta_csv = Path(__file__).resolve().parent / "Titanic-Dataset.csv"
titanic = pd.read_csv(ruta_csv) 

"""Aplicar funciones en conjunto"""
def doble_tarifa(valor):
    return valor * 2

titanic["Fare_double"] = titanic["Fare"].apply(doble_tarifa)

print(titanic[["Fare", "Fare_double"]].head(10))

#CATEGORIZAR POR EDAD

def clasificar_edad(edad):
    if pd.isna(edad):
        return "Desconocido"
    elif edad < 18:
        return "Niño"
    elif edad < 60:
        return "Adulto"
    else:
        return "Anciano"

titanic["Age_Category"] = titanic["Age"].apply(clasificar_edad)

print(titanic[["Age", "Age_Category"]].head(10))


"""Agrupaciones de datos"""

resultado = titanic.groupby("Pclass")["Fare"].mean()
print(resultado)

#OOOOOOO TAMBIEN

resultadito = titanic.groupby(["Pclass", "Sex"])["Survived"].mean() #O max o min o count etc
print(resultadito)

#Para savcar varios calculos
resultado2 = titanic.groupby("Pclass")["Fare"].agg(["mean", "max", "min"])
print(resultado2)


#Tambien se puede sacar de cada uno con diccionario