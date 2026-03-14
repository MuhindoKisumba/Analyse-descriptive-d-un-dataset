import pandas as pd

# Charger les données
df = pd.read_csv("data.csv")

# Aperçu des données
print(df.head())

# Informations sur les colonnes
print(df.info())

# Statistiques descriptives
print(df.describe())

# Nombre de valeurs manquantes
print(df.isnull().sum())
