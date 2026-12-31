import pandas as pd

titanic = pd.read_csv("Titanic-Dataset.csv")

"""Comparaciones"""
mayores= titanic[titanic["Age"]>60.]
print(f"Pasajeros mayores de 60: {len(mayores)}")
print(mayores[["Name", "Age", "Survived"]].head(10))

#Pasajeros en la primera o segunda clase
primera_segunda = titanic[titanic["Pclass"].isin([1,2])]
print(f"Pasajeros de 1° o 2° clase: {len(primera_segunda)}")
print(primera_segunda["Pclass"].value_counts())

"""Comparadores logicos""" #Tambien se puede hacer varias condiciones con los & |
#Mujeres que además sobrevivieron
mujeres_sobrevivieron = titanic[(titanic["Sex"] == "female") & (titanic["Survived"] == 1)]
print(f"Mujeres que sobrevivieron: {len(mujeres_sobrevivieron)}")
print(mujeres_sobrevivieron[["Name","Sex", "Survived"]].head())

#Jovenes o ancianos

jovenes_o_ancianos = titanic[(titanic["Age"] < 18) | (titanic["Age"] > 60)]
print(f"Jovenes o ancianos: {len(jovenes_o_ancianos)}")
print(jovenes_o_ancianos[["Name","Age", "Survived"]].head(10))
