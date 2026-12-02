print("======== Finance Checker Senna ========")


#variabel  & memories
nama_barang = input()
uang_tersedia = int(input())
harga_barang = int(input())
jumlah_barang = int(input())
tabungan = int(input())

#arithmetic
jumlah_barang_harga = harga_barang * jumlah_barang
pengeluaran = jumlah_barang_harga
sisa_uang = uang_tersedia - jumlah_barang_harga

print(f"Nama barang: {nama_barang}")
print(f"Harga barang: {harga_barang:,}")
print(f"Jumlah barang: {jumlah_barang}")


#condition
if uang_tersedia > 15000000 and tabungan > 50000000:
   print(f"Cash: {uang_tersedia:,}")
   print(f"Tabungan: {tabungan:,}")
   print(f"Good portofolio, for now safe for buying!")
elif uang_tersedia >= 10000000 and tabungan >= 2500000:
   print(f"Cash: {uang_tersedia:,}")
   print(f"Tabungan: {tabungan:,}")
   print(f"Not Bad, but still safe!")
elif uang_tersedia < 70000000 and tabungan < 20000000:
   print(f"Cash: {uang_tersedia:,}")
   print(f"Tabungan: {tabungan:,}")
   print(f"Careful! your portfolio on bear cycle!")   
   
print("==============================")
print("Neb AI: ")
   
if harga_barang > 20000000:
   print(f"Not Recomended!")
elif harga_barang >= 15000000:
   print(f"Think again sir, that is expansive!")
elif harga_barang < 8000000:
   print(f"Still safe sir!")

if jumlah_barang_harga > 40000000:
   print(f"Not Recomended!")
elif jumlah_barang_harga >= 25000000: 
   print(f"That's not good price!")
elif jumlah_barang_harga < 25000000:
   print(f"Keep safe!")
   
print("==============================")

print(f"Pengeluaran: {pengeluaran:,}")
print(f"Sisa uang: {sisa_uang:,}")
