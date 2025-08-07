
# 📦 Importing Required Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 🧼 Basic Setup
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# 📂 Load Dataset
df = pd.read_csv("/Users/yashitaaggarwal/Downloads/archive/matches.csv")

# 🧹 Clean the data slightly (drop rows without winner or teams)
df = df.dropna(subset=['winner', 'team1', 'team2'])

# 👀 Overview
print("Total Matches:", len(df))
print("Seasons:", df['season'].unique())
print("Unique Cities Played In:", df['city'].nunique())

# Top 10 Most Successful Teams (by wins)
top_teams = df['winner'].value_counts().head(10)
print("\nTop 10 Teams by Match Wins:\n", top_teams)

# Bar Plot: Top 10 Winning Teams
sns.barplot(x=top_teams.values, y=top_teams.index, hue=top_teams.index, palette='viridis', legend=False)
plt.title("Top 10 Teams by Match Wins")
plt.xlabel("Number of Wins")
plt.ylabel("Team")
plt.show()

# Top 10 Players of the Match (MVPs)
top_players = df['player_of_match'].value_counts().head(10)
sns.barplot(x=top_players.values, y=top_players.index, hue=top_players.index, palette='coolwarm', legend=False)
plt.title("Top 10 Most 'Player of the Match' Winners")
plt.xlabel("Awards Won")
plt.ylabel("Player")
plt.show()

# Toss Analysis
toss_win = df['toss_winner'].value_counts().head(5)
sns.barplot(x=toss_win.values, y=toss_win.index, hue=toss_win.index, palette='magma', legend=False)
plt.title("Top 5 Teams Winning Most Tosses")
plt.xlabel("Toss Wins")
plt.ylabel("Team")
plt.show()

# Does Toss Win = Match Win?
df['toss_match_win'] = np.where(df['toss_winner'] == df['winner'], 'Yes', 'No')
sns.countplot(data=df, x='toss_match_win', hue='toss_match_win', palette='Set2', legend=False)
plt.title("Does Toss Winner Also Win the Match?")
plt.xlabel("Toss Winner == Match Winner")
plt.ylabel("Match Count")
plt.show()

# Matches Played Per City (Top 10)
city_counts = df['city'].value_counts().head(10)
sns.barplot(x=city_counts.values, y=city_counts.index, hue=city_counts.index, palette='cubehelix', legend=False)
plt.title("Top 10 Cities by Matches Hosted")
plt.xlabel("Number of Matches")
plt.ylabel("City")
plt.show()

# Matches Per Season
season_matches = df['season'].value_counts().sort_index()
sns.lineplot(x=season_matches.index, y=season_matches.values, marker="o")
plt.title("IPL Matches Played Each Season")
plt.xlabel("Season")
plt.ylabel("Number of Matches")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# Match Results Breakdown
sns.countplot(data=df, x='result', hue='result', palette='Accent', legend=False)
plt.title("Match Results Summary (Normal / Tie / No Result)")
plt.xlabel("Result Type")
plt.ylabel("Match Count")
plt.show()

# Win Margin (Runs) – Top 10 Highest
by_runs = df[df['result'] == 'runs'].sort_values(by='result_margin', ascending=False).head(10)
print("\nTop 10 Biggest Wins by Runs:\n", by_runs[['winner', 'result_margin', 'venue']])

# Plotting those biggest wins
sns.barplot(data=by_runs, x='result_margin', y='winner', hue='winner', palette='rocket', legend=False)
plt.title("Top 10 Biggest Wins by Runs")
plt.xlabel("Win Margin (Runs)")
plt.ylabel("Team")
plt.show()
