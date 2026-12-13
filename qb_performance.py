# NFL Quarterback Performance Calculator
# CMPS360 - Assignment 8 Part 1
# Josh Grenninger

print("======================================")
print("NFL Quarterback Performance Calculator")
print("AFC North vs. AFC South")
print("2026 NFL Regular Season")
print("======================================")

afc_north = ["BAL", "CIN", "CLE", "PIT"]
afc_south = ["HOU", "IND", "JAX", "TEN"]

while True:
    player = input("\nEnter quarterback name: ")
    team = input("Enter team abbreviation: ").upper()

    if team in afc_north:
        division = "AFC North"
    elif team in afc_south:
        division = "AFC South"
    else:
        print("Please enter an AFC North or AFC South team.")
        continue

    try:
        games = int(input("Enter games played: "))
        yards = int(input("Enter passing yards: "))
        touchdowns = int(input("Enter passing touchdowns: "))
        interceptions = int(input("Enter interceptions: "))

        if games <= 0 or yards < 0 or touchdowns < 0 or interceptions < 0:
            print("Invalid statistics. Please try again.")
            continue

        yards_per_game = yards / games
        touchdowns_per_game = touchdowns / games

        if yards_per_game >= 250:
            performance = "High passing production"
        elif yards_per_game >= 200:
            performance = "Moderate passing production"
        else:
            performance = "Low passing production"

        print("\n========== QB PERFORMANCE ==========")
        print(f"Quarterback: {player}")
        print(f"Team: {team}")
        print(f"Division: {division}")
        print(f"Games Played: {games}")
        print(f"Passing Yards: {yards:,}")
        print(f"Touchdowns: {touchdowns}")
        print(f"Interceptions: {interceptions}")
        print(f"Passing Yards Per Game: {yards_per_game:.2f}")
        print(f"Touchdowns Per Game: {touchdowns_per_game:.2f}")

        if interceptions > 0:
            ratio = touchdowns / interceptions
            print(f"TD/INT Ratio: {ratio:.2f}")
        else:
            print("TD/INT Ratio: N/A (Zero interceptions)")

        print(f"Performance: {performance}")
        print("====================================")

    except ValueError:
        print("Invalid input. Please enter whole numbers.")
        continue

    again = input("\nEvaluate another quarterback? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using the QB Performance Calculator!")
        break