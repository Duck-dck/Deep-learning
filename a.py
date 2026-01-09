import pandas as pd
import numpy as np

df = pd.read_csv('dulieuxettuyendaihoc.csv', index_col= "STT")
df.head(10)

df['DT'],fillna(0, implace=True)