import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def run_bowling_venue_analysis(matches, deliveries):

    print("=" * 70)
    print("BOWLING, TOSS, VENUE & SEASON ANALYTICS")
    print("=" * 70)

    # ==================================
    # TEAM NAME NORMALIZATION
    # ==================================

    matches = matches.copy()

    replacements = {
        "Royal Challengers Bangalore":
        "Royal Challengers Bengaluru",

        "Kings XI Punjab":
        "Punjab Kings"
    }

    for column in [
        "team1",
        "team2",
        "winner",
        "toss_winner"
    ]:

        matches[column] = (
            matches[column]
            .replace(replacements)
        )

    # ==================================
    # PURPLE CAP ANALYTICS
    # ==================================

    wickets = deliveries[
        (deliveries["is_wicket"] == 1)
        &
        (~deliveries["dismissal_kind"].isin([
            "run out",
            "retired hurt",
            "retired out",
            "obstructing the field"
        ]))
    ]

    top_wickets = (
        wickets.groupby("bowler")
        .size()
        .sort_values(ascending=False)
    )

    print("\nTOP 10 WICKET TAKERS")
    print(top_wickets.head(10))

    runs_conceded = (
        deliveries.groupby("bowler")
        ["total_runs"]
        .sum()
    )

    balls_bowled = (
        deliveries.groupby("bowler")
        .size()
    )

    bowler_stats = pd.DataFrame({
        "Wickets": top_wickets,
        "Runs": runs_conceded,
        "Balls": balls_bowled
    }).fillna(0)

    bowler_stats["Overs"] = (
        bowler_stats["Balls"] / 6
    )

    bowler_stats["Economy"] = (
        bowler_stats["Runs"]
        /
        bowler_stats["Overs"]
    )

    bowler_stats["Strike Rate"] = (
        bowler_stats["Balls"]
        /
        bowler_stats["Wickets"]
    )

    bowler_stats = bowler_stats.replace(
        [np.inf, -np.inf],
        np.nan
    ).dropna()

    economy_table = (
        bowler_stats[
            bowler_stats["Balls"] >= 300
        ]
        .sort_values(
            by="Economy"
        )
    )

    print("\nBEST ECONOMY BOWLERS")
    print(
        economy_table[
            ["Wickets", "Economy"]
        ].head(10)
    )

    # ==================================
    # BUMRAH / CHAHAL / ASHWIN
    # ==================================

    for bowler in [
        "JJ Bumrah",
        "YS Chahal",
        "R Ashwin"
    ]:

        if bowler in bowler_stats.index:

            print("\n", bowler)
            print(
                bowler_stats.loc[bowler]
            )

    # ==================================
    # GRAPH TOP BOWLERS
    # ==================================

    top10 = top_wickets.head(10)

    plt.figure(figsize=(12, 6))

    plt.bar(
        top10.index,
        top10.values
    )

    plt.title(
        "Top 10 Wicket Takers"
    )

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "graphs/top_bowlers.png"
    )

    plt.close()

    # ==================================
    # TOSS IMPACT
    # ==================================

    total_matches = len(matches)

    toss_match_win = matches[
        matches["toss_winner"]
        ==
        matches["winner"]
    ]

    toss_success = round(
        (
            len(toss_match_win)
            /
            total_matches
        ) * 100,
        2
    )

    print("\nTOSS SUCCESS %")
    print(toss_success)

    toss_winners = (
        matches["toss_winner"]
        .value_counts()
    )

    print("\nTOP TOSS WINNERS")
    print(toss_winners.head(10))

    plt.figure(figsize=(12, 6))

    toss_top = toss_winners.head(10)

    plt.bar(
        toss_top.index,
        toss_top.values
    )

    plt.title(
        "Top Teams Winning Tosses"
    )

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "graphs/toss_winners.png"
    )

    plt.close()

    # ==================================
    # VENUE ANALYSIS
    # ==================================

    venue_matches = (
        matches["venue"]
        .value_counts()
    )

    print("\nTOP VENUES")
    print(
        venue_matches.head(10)
    )

    venue_runs = (
        deliveries.groupby("match_id")
        ["total_runs"]
        .sum()
    )

    venue_score = pd.DataFrame({
        "match_id":
        venue_runs.index,

        "total_runs":
        venue_runs.values
    })

    venue_map = matches[
        ["id", "venue"]
    ]

    merged = pd.merge(
        venue_score,
        venue_map,
        left_on="match_id",
        right_on="id"
    )

    avg_score = (
        merged.groupby("venue")
        ["total_runs"]
        .mean()
        .sort_values(
            ascending=False
        )
    )

    print("\nHIGH SCORING VENUES")
    print(
        avg_score.head(10)
    )

    plt.figure(figsize=(12, 6))

    top_venues = avg_score.head(10)

    plt.barh(
        top_venues.index,
        top_venues.values
    )

    plt.title(
        "Highest Scoring IPL Venues"
    )

    plt.tight_layout()

    plt.savefig(
        "graphs/top_venues.png"
    )

    plt.close()

    # ==================================
    # SEASON ANALYSIS
    # ==================================

    season_matches = (
        matches.groupby("season")
        .size()
    )

    print("\nMATCHES PER SEASON")
    print(season_matches)

    plt.figure(figsize=(12, 6))

    plt.plot(
        season_matches.index,
        season_matches.values,
        marker="o"
    )

    plt.title(
        "IPL Matches Per Season"
    )

    plt.xlabel("Season")
    plt.ylabel("Matches")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        "graphs/season_trend.png"
    )

    plt.close()

    # ==================================
    # NUMPY ANALYSIS
    # ==================================

    print("\nNUMPY STATS")

    print(
        "Average Wickets:",
        round(
            np.mean(
                top_wickets.values
            ),
            2
        )
    )

    print(
        "Maximum Wickets:",
        np.max(
            top_wickets.values
        )
    )

    print(
        "Minimum Wickets:",
        np.min(
            top_wickets.values
        )
    )

    print("\nBOWLING & VENUE ANALYSIS COMPLETE")
