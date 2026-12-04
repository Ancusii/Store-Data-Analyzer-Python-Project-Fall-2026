import pandas as pd

df = pd.read_csv('results.csv')

df.sample(1000, random_state=42).to_csv('results_small.csv', index=False)