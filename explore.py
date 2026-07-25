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

import matplotlib.pyplot as plt

categories = ['Overall', 'Tournament', 'Friendly']
percentages = [home_win_percent, tournament_home_win_percent, friendly_home_win_percent]

plt.bar(categories, percentages)
plt.ylabel('Home Win %')
plt.title('Home Win Percentage by Match Type')
plt.axhline(50, color='gray', linestyle='--')  # reference line at 50%
plt.savefig('home_win_percentage.png')
plt.show()
