
import pandas as pd

"""SERIES"""
edades = pd.Series([25, 30, 22, 35], index=["Yazid", "Junior", "Alonso", "Kevin"])
print(edades)

"""DATAFRAME"""
data ={
    "Nombre" : ["Yazid", "Junior", "Alonso", "Kevin"],
    "Edades" : [25, 30, 22, 35],
    "Ciudad" : ["Villa Maria", "Cercado", "Washington", "La Victoria"]
    }
print(pd.DataFrame(data))

"""INDEX EN DATAFRAME"""

df_edades = pd.DataFrame({
    "Nombre": ["Junior", "Fiorella", "Lucero","Viviana"],
    "Trabajos": ["Analista de datos", "Comunicadora","Arquitecta", "Bailarina"],
    "Edades": [18, 22, 25, 9]
    },index = [" ","TWO","TREE","FOR"])
print(df_edades)


"""LECTURA CSV"""

titanic = pd.read_csv("Titanic-Dataset.csv")
print(type(titanic)) #TIPO
print(titanic.info()) #INFO DE LAS COLUMNAS
print(titanic.isnull().sum()) #ver nulos en la tabla


"""SACAR MEDIA"""

sobrevivieron = titanic["Survived"]
tasa = round(sobrevivieron.mean()* 100,2)
print(f"{tasa}%")

print(titanic.head(3))