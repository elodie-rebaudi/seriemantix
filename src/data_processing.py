import pandas as pd 

df = pd.read_csv("data/raw/my_shows.csv")

df_clean = df.copy()

columns_to_change = ['Genres', 'Creators', 'Main Cast', 'Directors/Execs']

for column in columns_to_change : 
    df_clean[column] = df_clean[column].fillna("").str.split(r'\s*,\s*')

df_clean.to_parquet("data/processed/shows_clean.parquet")