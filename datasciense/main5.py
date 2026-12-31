from pathlib import Path
import pandas as pd


ruta_csv = Path(__file__).resolve().parent / "Titanic-Dataset.csv" #[cite: 10]
titanic = pd.read_csv(ruta_csv) #[cite: 10]

"""TRATAR NULOS"""
print("\nANTES\n")
print(f"Embarked - nulos: {titanic["Embarked"].isna().sum()}")
print(titanic["Embarked"].value_counts())

#Rellenar nulos de Embarked con "S"(Southhampton - el más comun)}
titanic["Embarked"] = titanic["Embarked"].fillna("S") #Rellena los nulos al valor que se le asigna("S")

print("\nDESPUES\n")
print(f"Embarked - nulos: {titanic["Embarked"].isna().sum()}")
print(titanic["Embarked"].value_counts())

""""""