cs1 = input("Name:  ")
cs2 = int(input("Kill Fame:  "))
cs3 = int(input("Mob Fame:  "))
cs4 = int(input("Arena Match:  "))
cs5 = int(input("Wins:  "))
cs6 = int(input("Kill Arena:  "))
cs7 = int(input("Season ends:  "))

total_fame = (cs2 + cs3)
losses = (cs4 - cs5) 
winrate = (cs5 / cs4) *100
rate_kill = (cs6 / cs4) *100
ended_season = (cs7 - 25)

print()
print("====== Player Statistics ======")
print("Name:  ", cs1)
print("Kill Fame:  ", cs2, "K")
print ("Mob Fame:  ", cs3, "K")
print("Total Fame:  ", total_fame, "K")
print("Arena match:  ", cs4)
print("Wins:  ", cs5)
print("Lose: ", losses)
print("Kill Arena:  ", cs6)
print("Winrate: ", round(winrate, 2), "%")
print("Rate kill: ", round(rate_kill, 2), "%")
print("Season End:  ", ended_season, " day")

print ("============================")

kill = 273 * 27
kil = 13
kurang = 200
print(kill / kil - kurang)

