import pandas as pd

df = pd.read_csv("all_matches.csv") # df = dataframe

print(df.head())         # displays 5 rows
print(df.columns)        # displays columns
print(df.shape)          # rows, columns
print(df.info())         # data types + missing values
print(df.isnull().sum()) # missing values per column

# the sum() function is mainly used to perform addition operations, it adds the data 
total_goals = df['home_score'].sum() + df['away_score'].sum()
print("Total goals: ", total_goals)

# the sum() function used in the following is used with comparison operators where the values are compared in boolean format and if its true the value of it is 1 and if it is false the value of the comparison is 0. So it compares the whole data of the dataset and gives the output
home_wins =  (df['home_score'] > df['away_score']).sum()
away_wins = (df['home_score'] < df['away_score']).sum()
draw = (df['home_score'] == df['away_score']).sum()

print(home_wins)
print(away_wins)
print(draw)



df['winner'] = df.apply(
    lambda row: row['home_team'] if row['home_score'] > row['away_score']
    else (row['away_team'] if row['away_score'] > row['home_score'] else 'Draw'),
    axis=1
)

print(df['winner'].value_counts().head(10))