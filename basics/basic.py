cs1 = input("Name:  ")
cs2 = int(input("Age:  "))
cs3 = float(input("Weight:  "))
cs4 = float(input("Height:   "))
matches = int(input("Matches:   "))
wins = int(input("Wins:   "))
kills = int(input("Kills"))
estimated_birth = 2026 - cs2

losses = matches / wins
rate_kills_permatch = kills / matches
winrate = (matches / wins) * 100
