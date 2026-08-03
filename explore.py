import pandas as pd

df = pd.read_csv("all_matches.csv")


df['winner'] = df.apply(
    lambda row: row['home_team'] if row['home_score'] > row['away_score']
    else (row['away_team'] if row['away_score'] > row['home_score'] else 'Draw'),
    axis=1
)


home_matches = df[df['neutral'] == False]

home_team_wins = (home_matches['winner'] == home_matches['home_team']).sum()

home_win_percent = (home_team_wins / len(home_matches)) * 100


tournament_matches = home_matches[home_matches['tournament'] != 'Friendly']
tournament_home_wins = (tournament_matches['winner'] == tournament_matches['home_team']).sum()
tournament_home_win_percent = (tournament_home_wins / len(tournament_matches)) * 100

friendly_matches = home_matches[home_matches['tournament'] == 'Friendly']
friendly_home_wins = (friendly_matches['winner'] == friendly_matches['home_team']).sum()
friendly_home_win_percent = (friendly_home_wins / len(friendly_matches)) * 100

total_goals = df['home_score'].sum() + df['away_score'].sum()

import matplotlib.pyplot as plt

categories = ['Overall', 'Tournament', 'Friendly']
percentages = [home_win_percent, tournament_home_win_percent, friendly_home_win_percent]



match_counts = df['home_team'].value_counts()
qualified_teams = match_counts[match_counts >= 100].index
filtered = df[df['home_team'].isin(qualified_teams)]


countries_df = pd.read_csv('countries_names.csv')

diffs = countries_df[countries_df['original_name'] != countries_df['current_name']].count()
print(diffs)

name_map = dict(zip(countries_df['original_name'], countries_df['current_name']))
df['home_team'] = df['home_team'].replace(name_map)
df['away_team'] = df['away_team'].replace(name_map)

match_counts = df['home_team'].value_counts()
qualified_teams = match_counts[match_counts >= 50].index
filtered = df[df['home_team'].isin(qualified_teams)]
print(filtered.groupby('home_team')['home_score'].mean().sort_values(ascending=False).head(10))

df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['total_goals'] = df['home_score'] + df['away_score']
df['decade'] = (df['year'] // 10) * 10
print(df.groupby('decade')['total_goals'].mean())
goals_by_decade = df.groupby('decade')['total_goals'].mean()

plt.title('Average Goals per Match by Decade')
plt.xlabel('Decade')
plt.ylabel('Average Total Goals')
plt.savefig('goals_per_decade.png')
plt.show()