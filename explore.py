import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("all_matches.csv")

print(df.head())
print(df.columns)
print(df.shape)
print(df.info())
print(df.isnull().sum())

total_goals = df['home_score'].sum() + df['away_score'].sum()
print("Total goals: ", total_goals)

home_wins = (df['home_score'] > df['away_score']).sum()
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
print("Home win % (overall):", home_win_percent)

tournament_matches = home_matches[home_matches['tournament'] != 'Friendly']
tournament_home_wins = (tournament_matches['winner'] == tournament_matches['home_team']).sum()
tournament_home_win_percent = (tournament_home_wins / len(tournament_matches)) * 100
print("Home win % (non-friendly):", tournament_home_win_percent)

friendly_matches = home_matches[home_matches['tournament'] == 'Friendly']
friendly_home_wins = (friendly_matches['winner'] == friendly_matches['home_team']).sum()
friendly_home_win_percent = (friendly_home_wins / len(friendly_matches)) * 100
print("Home win % (friendly):", friendly_home_win_percent)

# --- Chart 1: Home win % by match type ---
categories = ['Non-Friendly', 'Friendly']
percentages = [tournament_home_win_percent, friendly_home_win_percent]

plt.figure(figsize=(6,4))
plt.bar(categories, percentages, color=['#1f77b4', '#ff7f0e'])
plt.ylabel('Home Win %')
plt.title('Home Win Percentage by Match Type')
plt.axhline(50, color='gray', linestyle='--')
plt.ylim(0, 100)
plt.savefig('home_win_percentage.png', dpi=150, bbox_inches='tight')
plt.show()

print(df.groupby('home_team')['home_score'].sum().sort_values(ascending=False))
print(df.groupby('home_team')['home_score'].mean().sort_values(ascending=False).head(10))
print(df[df['home_team'] == 'FS Micronesia'].shape[0])

# --- Chart 2: Goals per decade trend ---
df['year'] = pd.to_datetime(df['date']).dt.year
df['decade'] = (df['year'] // 10) * 10
df['total_goals'] = df['home_score'] + df['away_score']

goals_per_decade = df.groupby('decade')['total_goals'].mean()

plt.figure(figsize=(8,5))
plt.plot(goals_per_decade.index, goals_per_decade.values, marker='o')
plt.xlabel('Decade')
plt.ylabel('Avg Goals per Match')
plt.title('Average Goals per Match by Decade (1872–2026)')
plt.grid(alpha=0.3)
plt.savefig('goals_per_decade.png', dpi=150, bbox_inches='tight')
plt.show()
