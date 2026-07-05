import pandas as pd

df = pd.read_parquet("data/processed/shows_clean.parquet")

print(df['Main Cast'][0][0])