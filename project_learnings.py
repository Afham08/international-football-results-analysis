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

home_matches = df[df['neutral'] == False]

home_team_wins = (home_matches['winner'] == home_matches['home_team']).sum()

home_win_percent = (home_team_wins / len(home_matches)) * 100


tournament_matches = home_matches[home_matches['tournament'] != 'Friendly']
tournament_home_wins = (tournament_matches['winner'] == tournament_matches['home_team']).sum()
tournament_home_win_percent = (tournament_home_wins / len(tournament_matches)) * 100
print("Home win % (non-friendly):", tournament_home_win_percent)

friendly_matches = home_matches[home_matches['tournament'] == 'Friendly']
friendly_home_wins = (friendly_matches['winner'] == friendly_matches['home_team']).sum()
friendly_home_win_percent = (friendly_home_wins / len(friendly_matches)) * 100
print("Home win % (friendly):", friendly_home_win_percent)

plt.bar(categories, percentages)
plt.ylabel('Home Win %')
plt.title('Home Win Percentage by Match Type')
plt.axhline(50, color='gray', linestyle='--')  # reference line at 50%
plt.savefig('home_win_percentage.png')
plt.show()

print(df.groupby('home_team')['home_score'].sum().sort_values(ascending=False))
print(df.groupby('home_team')['home_score'].mean().sort_values(ascending=False).head(10))

print(df[df['home_team'] == 'FS Micronesia'].shape[0])

print(filtered.groupby('home_team')['home_score'].mean().sort_values(ascending=False).head(10))