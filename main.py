import pandas as pd

from team_player_analysis import run_team_player_analysis
from bowling_venue_analysis import run_bowling_venue_analysis


print("=" * 70)
print("IPL Analytics & Performance Intelligence System")
print("Dataset: IPL 2008-2024")
print("=" * 70)

# Load datasets

matches = pd.read_csv("data/matches.csv")
deliveries = pd.read_csv("data/deliveries.csv")

print("\nDatasets Loaded Successfully")

print("Matches Shape :", matches.shape)
print("Deliveries Shape :", deliveries.shape)

print("\nStarting Analysis...\n")

# Module 1

run_team_player_analysis(
    matches,
    deliveries
)

# Module 2

run_bowling_venue_analysis(
    matches,
    deliveries
)

print("\n")
print("=" * 70)
print("ALL ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 70)
