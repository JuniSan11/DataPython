import pandas as pd
"""Nuevo Orden de las columnas"""
titanic = pd.read_csv("titanic_euros.csv")
print(titanic.head())
nuevo_orden = ["Name", "Survived","Pclass","Cabin","Fare_Euros"]

titanic_nuevo = titanic[nuevo_orden]
print(titanic_nuevo.head())
print(titanic_nuevo.shape)

"""Buscar datos especificos"""
print(titanic.loc[0, "Name"])
print(titanic.loc[0:4, ["Name", "Survived"]]) #Buscar del 0 al 4 con las columnas de Name y survived

pasajero = titanic.loc[titanic["Name"] == "Cumings, Mrs. John Bradley (Florence Briggs Thayer)"] #Buscar coincidencias en este caso el nombre
pasajero = pasajero[["Name", "Survived", "Pclass"]]
print(pasajero)

"""Buscar varias filas con coincidencias """

supervivientes = titanic.loc[titanic["Survived"] == 1, ["Name", "Sex", "Age"]]
print(f"Superviventes: {len(supervivientes)}")
print(supervivientes.head(10))

"""Modificar valores de las filas"""
print(f"Edad fila 5 antes: {titanic.loc[5,"Age"]}")

titanic.loc[5, "Age"] = 30.0

print(f"Edad fila 5 despues: {titanic.loc[5,"Age"]}")

print(titanic.loc[0:6, "Age"])