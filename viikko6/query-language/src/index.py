from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, PlaysIn, All, Not, HasFewerThan


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    print("Not(HasAtLeast(2, goals)) ja NYR:")
    for player in stats.matches(And(Not(HasAtLeast(2, "goals")), PlaysIn("NYR"))):
        print(player)

    print()
    print("HasFewerThan(2, goals) ja NYR:")
    for player in stats.matches(And(HasFewerThan(2, "goals"), PlaysIn("NYR"))):
        print(player)

    print()
    print("All:", len(stats.matches(All())))


if __name__ == "__main__":
    main()
