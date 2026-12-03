masukan = float(input("Masukan Angka: "))

#-----------0+++++++++5-------
#masukkan lebih dari 0 dan dibawah 5
hasil1 = masukan > 0
hasil2 = masukan < 5

print("Angka lebih dari 0: ", hasil1)
print("Angka dibawah dari 5", hasil2)
hasil = hasil1 and hasil2

print("Angka di antara 0 dan 5 ", hasil)

#-----------8+++++++++11-------
#masukkan lebih dari 8 dan dibawah 5
hasil3 = masukan > 8
hasil4 = masukan < 11

print("Angka lebih dari 8: ", hasil3)
print("Angka dibawah dari 11", hasil4)
hasil_1 = hasil3 or hasil4

print("Angka yang dimasukkan: ", hasil_1)
