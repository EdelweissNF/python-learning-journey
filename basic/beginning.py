Code 1 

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

print()
print("— — — — — — Statistik — — — — — — ")
print("Name: ", cs1)
print("Age: ", cs2)
print("Weight: ", cs3)
print("Height: ", cs4)
print("Matches:", matches)
print("Wins:", wins)
print("Kills: ", kills)
print("Estimated Birth: ", estimated_birth)
print("Lose: ", losses)
print("Rate Kills: ", rate_kills_permatch)
print("Winrate: ", winrate)

print("=================================")
harga1 = 156*82
harga2 = 13
harga4 = 90
print(harga1 / harga2 - harga4)
