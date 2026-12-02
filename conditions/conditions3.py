#login
email_login = input()
password = input()

#statistik akun game
name = "EdelweissNF"
level = 99
rank = "Grand Master"
kill_player = 2728293
kill_mob_fame = 84516155
kill_mob_2 = round(kill_mob_fame / 1_000_000_0, 2)
kill_player_fame = 1613134397
kill_player_2 = round(kill_player_fame / 1_000_000_000, 2)
raid_dungeon_match = 2735898
raid_dungeon_2  = round(raid_dungeon_match / 1_000_000, 2)
success_dungeon_raid = 2384937
success_dungeon_2 = round(success_dungeon_raid / 1_000_000, 2)
win_h2h_player = 3839233
win_h2h_2 = round(win_h2h_player / 1_000_000, 2)
total_fame = kill_mob_fame + kill_player_fame 
total_fame_2 = round(total_fame / 1_000_000_000, 2)
success_rate_raid = round(success_dungeon_raid / raid_dungeon_match * 100, 2)
losses_raid_dungeon = raid_dungeon_match - success_dungeon_raid 
losses_raid_dungeon_2 = round (losses_raid_dungeon / 1_000_00, 2)
losses_h2h_player = win_h2h_player - kill_player 
rate_perkill_h2h = round(win_h2h_player / kill_player * 100, 2)

#condition & output
if email_login == "testing@gmail.com" and password == "123456789":
   print("Name: ", name)
   print(f"Level: {level}Extended")
   print("Rank: ", rank)
   print(f"Kill players: {kill_player}")
   print(f"Total Fame: {total_fame_2}B")
   print(f"Killings mobs fame: {kill_mob_2}M")
   print(f"Killings players fame: {kill_player_2}M")
   print(f"Raid dungeon match: {raid_dungeon_2}K")
   print(f"Succes raid dungeon: {success_dungeon_2}K")
   print(f"Losses raid dungeon: {losses_raid_dungeon_2}M")
   print(f"Success rate raid dungeon: {success_rate_raid}%")
   print(f"Win H2H: {win_h2h_2}M")
   print(f"Rate perkill H2H: {rate_perkill_h2h} Kills")
   
   
   
#logical  operational
print ("==============================")
print ("Extended  Player?")
extended_level = level > 95 
print(extended_level)
