import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def run_team_player_analysis(matches, deliveries):

    print("=" * 70)
    print("TEAM & PLAYER ANALYTICS")
    print("=" * 70)

    # ==================================
    # TEAM NAME NORMALIZATION
    # ==================================

    matches = matches.copy()

    matches['team1'] = matches['team1'].replace(
        'Royal Challengers Bangalore',
        'Royal Challengers Bengaluru'
    )

    matches['team2'] = matches['team2'].replace(
        'Royal Challengers Bangalore',
        'Royal Challengers Bengaluru'
    )

    matches['winner'] = matches['winner'].replace(
        'Royal Challengers Bangalore',
        'Royal Challengers Bengaluru'
    )

    matches['toss_winner'] = matches['toss_winner'].replace(
        'Royal Challengers Bangalore',
        'Royal Challengers Bengaluru'
    )

    matches['team1'] = matches['team1'].replace(
        'Kings XI Punjab',
        'Punjab Kings'
    )

    matches['team2'] = matches['team2'].replace(
        'Kings XI Punjab',
        'Punjab Kings'
    )

    matches['winner'] = matches['winner'].replace(
        'Kings XI Punjab',
        'Punjab Kings'
    )

    matches['toss_winner'] = matches['toss_winner'].replace(
        'Kings XI Punjab',
        'Punjab Kings'
    )

    # ==================================
    # TOP TEAMS
    # ==================================

    team_wins = matches['winner'].value_counts()

    print("\nTOP 10 TEAMS BY WINS")
    print(team_wins.head(10))

    # ==================================
    # WIN %
    # ==================================

    all_teams = pd.concat([
        matches['team1'],
        matches['team2']
    ])

    matches_played = all_teams.value_counts()

    win_percentage = (
        team_wins / matches_played * 100
    ).round(2)

    print("\nTOP TEAM WIN PERCENTAGE")
    print(
        win_percentage
        .sort_values(ascending=False)
        .head(10)
    )

    # ==================================
    # CSK MI RCB DASHBOARD
    # ==================================

    teams = [
        "Chennai Super Kings",
        "Mumbai Indians",
        "Royal Challengers Bengaluru"
    ]

    results = []

    for team in teams:

        played = len(
            matches[
                (matches['team1'] == team) |
                (matches['team2'] == team)
            ]
        )

        wins = len(
            matches[
                matches['winner'] == team
            ]
        )

        toss_wins = len(
            matches[
                matches['toss_winner'] == team
            ]
        )

        win_pct = round(
            (wins / played) * 100,
            2
        )

        results.append([
            team,
            played,
            wins,
            toss_wins,
            win_pct
        ])

    dashboard = pd.DataFrame(
        results,
        columns=[
            'Team',
            'Matches',
            'Wins',
            'Toss Wins',
            'Win %'
        ]
    )

    print("\nCSK MI RCB DASHBOARD")
    print(dashboard)

    # ==================================
    # GRAPH TEAM WINS
    # ==================================

    plt.figure(figsize=(10, 5))

    plt.bar(
        dashboard['Team'],
        dashboard['Wins']
    )

    plt.title("CSK vs MI vs RCB Wins")

    plt.tight_layout()

    plt.savefig(
        "graphs/team_dashboard_wins.png"
    )

    plt.close()

    # ==================================
    # TOP RUN SCORERS
    # ==================================

    top_runs = (
        deliveries
        .groupby("batter")["batsman_runs"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nTOP 10 RUN SCORERS")
    print(top_runs.head(10))

    # ==================================
    # TOP FOURS
    # ==================================

    top_fours = (
        deliveries[
            deliveries["batsman_runs"] == 4
        ]
        .groupby("batter")
        .size()
        .sort_values(ascending=False)
    )

    print("\nTOP 10 FOUR HITTERS")
    print(top_fours.head(10))

    # ==================================
    # TOP SIXES
    # ==================================

    top_sixes = (
        deliveries[
            deliveries["batsman_runs"] == 6
        ]
        .groupby("batter")
        .size()
        .sort_values(ascending=False)
    )

    print("\nTOP 10 SIX HITTERS")
    print(top_sixes.head(10))

    # ==================================
    # STRIKE RATE
    # ==================================

    balls = deliveries.groupby(
        "batter"
    ).size()

    player_stats = pd.DataFrame({
        "Runs": top_runs,
        "Balls": balls
    })

    player_stats["Strike Rate"] = (
        player_stats["Runs"]
        /
        player_stats["Balls"]
        * 100
    )

    player_stats = player_stats[
        player_stats["Balls"] >= 500
    ]

    player_stats = player_stats.sort_values(
        by="Strike Rate",
        ascending=False
    )

    print("\nTOP STRIKE RATES")
    print(
        player_stats[
            ["Runs", "Balls", "Strike Rate"]
        ].head(10)
    )

    # ==================================
    # VIRAT
    # ==================================

    virat = deliveries[
        deliveries["batter"] == "V Kohli"
    ]

    print("\nVIRAT KOHLI")
    print(
        "Runs :",
        virat["batsman_runs"].sum()
    )

    print(
        "Balls :",
        len(virat)
    )

    # ==================================
    # ROHIT
    # ==================================

    rohit = deliveries[
        deliveries["batter"] == "RG Sharma"
    ]

    print("\nROHIT SHARMA")
    print(
        "Runs :",
        rohit["batsman_runs"].sum()
    )

    print(
        "Balls :",
        len(rohit)
    )

    # ==================================
    # DHONI
    # ==================================

    dhoni = deliveries[
        deliveries["batter"] == "MS Dhoni"
    ]

    print("\nMS DHONI")
    print(
        "Runs :",
        dhoni["batsman_runs"].sum()
    )

    print(
        "Balls :",
        len(dhoni)
    )

    # ==================================
    # GRAPH TOP BATSMEN
    # ==================================

    top10 = top_runs.head(10)

    plt.figure(figsize=(12, 6))

    plt.bar(
        top10.index,
        top10.values
    )

    plt.title(
        "Top 10 Run Scorers"
    )

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "graphs/top_batsmen.png"
    )

    plt.close()

    # ==================================
    # NUMPY
    # ==================================

    print("\nNUMPY STATS")

    print(
        "Average Runs:",
        round(
            np.mean(top_runs.values),
            2
        )
    )

    print(
        "Maximum Runs:",
        np.max(top_runs.values)
    )

    print(
        "Minimum Runs:",
        np.min(top_runs.values)
    )

    print("\nTEAM & PLAYER ANALYSIS COMPLETE")
