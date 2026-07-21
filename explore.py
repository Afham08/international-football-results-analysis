import pandas as pd

df = pd.read_csv("all_matches.csv")

df['winner'] = df.apply(
    lambda row: row['home_team'] if row['home_score'] > row['away_score']
    else (row['away_team'] if row['away_score'] > row['home_score'] else 'Draw'),
    axis=1
)

print(df['winner'].value_counts().head(10))