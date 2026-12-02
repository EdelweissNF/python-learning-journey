#bagian input
input1 = input()

#data player 1
nama1 = "Nama: Edelweiss"
level1 = "Level: 47"
exp1  = "EXP: 82,450"
health1 = "HP: 8,750"
att1 = "Attack: 1,240"
deff1 = "Defense: 980"
wins1 = "Win: 126"
matches1 = "Match: 178"

data1 = nama1, level1, exp1, health1, att1, deff1, wins1, matches1

#data player 2
nama2 = "Nama: Senna"
level2 = "Level: 53"
exp2 = "EXP: 104,720"
health2  = "HP: 9,320"
att2 = "Attack: 1,180"
deff2 = "Defense: 1,120"
wins2  = "Win: 154"
matches2 = "Match: 201"

data2 = nama2, level2, exp2, health2, att2, deff2, wins2, matches2

if input1 == "Edelweiss":
   loop1 = data1
   
elif input1 == "XenaNF":
   loop1 = data2

for testing in loop1: 
   print(testing)
